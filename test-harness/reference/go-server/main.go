// Command osi-reference-server is an illustrative, read-only OSI TCP/TLS peer.
package main

import (
	"bytes"
	"crypto/rand"
	"crypto/tls"
	"crypto/x509"
	"encoding/binary"
	"encoding/hex"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"log"
	"net"
	"os"
	"regexp"
	"strings"
	"time"
	"unicode/utf8"
)

const maxRecordBody = 65536
const hardMaxRecordBody = 1048576

var endpointPattern = regexp.MustCompile(`^[a-z0-9][a-z0-9._-]{0,63}/[a-z0-9][a-z0-9._-]{0,63}/[a-z0-9][a-z0-9._-]{0,63}$`)
var extensionPattern = regexp.MustCompile(`^[a-z0-9][a-z0-9._-]{0,63}/[a-z0-9][a-z0-9._-]{0,63}$`)
var profilePattern = regexp.MustCompile(`^OSI-[A-Z0-9-]+-[1-9][0-9]*$`)
var revisionPattern = regexp.MustCompile(`^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$`)

type profileRevision struct {
	ID       string `json:"id"`
	Revision string `json:"revision"`
}

var supportedProfiles = []profileRevision{
	{ID: "OSI-SW-1", Revision: "0.10.0"},
	{ID: "OSI-ID-1", Revision: "0.10.0"},
	{ID: "OSI-DATA-1", Revision: "0.10.0"},
	{ID: "OSI-TIME-1", Revision: "0.10.0"},
	{ID: "OSI-SEC-1", Revision: "0.10.0"},
}

var dependencies = map[string][]string{
	"OSI-SW-1":  {"OSI-ID-1", "OSI-DATA-1", "OSI-TIME-1", "OSI-SEC-1"},
	"OSI-SEC-1": {"OSI-ID-1", "OSI-TIME-1"},
}

func parseValue(decoder *json.Decoder) (any, error) {
	token, err := decoder.Token()
	if err != nil {
		return nil, err
	}
	switch token {
	case json.Delim('{'):
		object := make(map[string]any)
		for decoder.More() {
			keyToken, err := decoder.Token()
			if err != nil {
				return nil, err
			}
			key, ok := keyToken.(string)
			if !ok {
				return nil, errors.New("JSON object key is not a string")
			}
			if _, duplicate := object[key]; duplicate {
				return nil, fmt.Errorf("duplicate JSON member %q", key)
			}
			value, err := parseValue(decoder)
			if err != nil {
				return nil, err
			}
			object[key] = value
		}
		if _, err := decoder.Token(); err != nil {
			return nil, err
		}
		return object, nil
	case json.Delim('['):
		var array []any
		for decoder.More() {
			value, err := parseValue(decoder)
			if err != nil {
				return nil, err
			}
			array = append(array, value)
		}
		if _, err := decoder.Token(); err != nil {
			return nil, err
		}
		return array, nil
	default:
		return token, nil
	}
}

func decodeObject(body []byte) (map[string]any, error) {
	decoder := json.NewDecoder(bytes.NewReader(body))
	decoder.UseNumber()
	value, err := parseValue(decoder)
	if err != nil {
		return nil, err
	}
	if _, err := decoder.Token(); err != io.EOF {
		if err == nil {
			return nil, errors.New("trailing JSON data")
		}
		return nil, err
	}
	object, ok := value.(map[string]any)
	if !ok {
		return nil, errors.New("record must contain one JSON object")
	}
	return object, nil
}

func readRecord(connection net.Conn, limit int) (map[string]any, error) {
	if limit < 1 || limit > hardMaxRecordBody {
		return nil, errors.New("invalid configured record limit")
	}
	var prefix [4]byte
	if _, err := io.ReadFull(connection, prefix[:]); err != nil {
		return nil, err
	}
	bodyLength := binary.BigEndian.Uint32(prefix[:])
	if bodyLength == 0 || bodyLength > uint32(limit) {
		return nil, fmt.Errorf("record body length %d exceeds limit %d", bodyLength, limit)
	}
	body := make([]byte, bodyLength)
	if _, err := io.ReadFull(connection, body); err != nil {
		return nil, err
	}
	if !utf8.Valid(body) {
		return nil, errors.New("record is not valid UTF-8")
	}
	return decodeObject(body)
}

func writeRecord(connection net.Conn, message map[string]any, limit int) error {
	if limit < 1 || limit > hardMaxRecordBody {
		return errors.New("invalid configured record limit")
	}
	body, err := json.Marshal(message)
	if err != nil {
		return err
	}
	if len(body) == 0 || len(body) > limit {
		return fmt.Errorf("response body length %d exceeds limit %d", len(body), limit)
	}
	var prefix [4]byte
	binary.BigEndian.PutUint32(prefix[:], uint32(len(body)))
	if err := writeAll(connection, prefix[:]); err != nil {
		return err
	}
	return writeAll(connection, body)
}

func writeAll(connection net.Conn, value []byte) error {
	for len(value) > 0 {
		written, err := connection.Write(value)
		if err != nil {
			return err
		}
		if written == 0 {
			return io.ErrShortWrite
		}
		value = value[written:]
	}
	return nil
}

func stringField(message map[string]any, key string) (string, error) {
	value, ok := message[key].(string)
	if !ok || value == "" {
		return "", fmt.Errorf("missing or invalid string field %q", key)
	}
	return value, nil
}

func validateEnvelope(message map[string]any, kind, source, destination, session string, sequence int) (map[string]any, error) {
	allowed := map[string]bool{
		"osi_version": true, "profile": true, "message_id": true,
		"timestamp": true, "source": true, "destination": true,
		"type": true, "sequence": true, "session_id": true,
		"payload": true, "extensions": true,
	}
	for key := range message {
		if !allowed[key] {
			return nil, fmt.Errorf("unknown envelope field %q", key)
		}
	}
	for key, expected := range map[string]string{
		"osi_version": "0.10.0", "profile": "OSI-SW-1", "type": kind,
		"source": source, "destination": destination, "session_id": session,
	} {
		if actual, ok := message[key].(string); !ok || actual != expected {
			return nil, fmt.Errorf("invalid %s in %s", key, kind)
		}
	}
	messageID, err := stringField(message, "message_id")
	if err != nil || len(messageID) > 128 {
		return nil, errors.New("invalid message_id")
	}
	timestamp, err := stringField(message, "timestamp")
	if err != nil {
		return nil, err
	}
	if _, err := time.Parse(time.RFC3339, timestamp); err != nil {
		return nil, errors.New("timestamp is not RFC 3339")
	}
	sequenceValue, ok := message["sequence"].(json.Number)
	if !ok {
		return nil, errors.New("sequence is not an integer")
	}
	actualSequence, err := sequenceValue.Int64()
	if err != nil || actualSequence != int64(sequence) {
		return nil, fmt.Errorf("unexpected sequence number; expected %d", sequence)
	}
	if rawExtensions, present := message["extensions"]; present {
		extensions, ok := rawExtensions.(map[string]any)
		if !ok {
			return nil, errors.New("extensions is not an object")
		}
		for identifier, rawExtension := range extensions {
			if !extensionPattern.MatchString(identifier) {
				return nil, errors.New("extension identifier is not authority-scoped")
			}
			extension, ok := rawExtension.(map[string]any)
			if !ok || len(extension) != 2 {
				return nil, errors.New("extension entry has an invalid shape")
			}
			critical, hasCritical := extension["critical"].(bool)
			_, hasValue := extension["value"]
			if !hasCritical || !hasValue {
				return nil, errors.New("extension entry requires critical and value")
			}
			if critical {
				return nil, fmt.Errorf("unknown critical extension %q", identifier)
			}
		}
	}
	payload, ok := message["payload"].(map[string]any)
	if !ok {
		return nil, errors.New("payload is not an object")
	}
	return payload, nil
}

func endpointURI(endpoint string) string {
	return "urn:osi:endpoint:" + endpoint
}

func peerMatches(connection *tls.Conn, endpoint string) bool {
	state := connection.ConnectionState()
	if len(state.PeerCertificates) == 0 {
		return false
	}
	expected := endpointURI(endpoint)
	for _, uri := range state.PeerCertificates[0].URIs {
		if uri.String() == expected {
			return true
		}
	}
	return false
}

func negotiatedProfiles(proposed []profileRevision) []profileRevision {
	proposedRevisions := make(map[string]string)
	for _, profile := range proposed {
		proposedRevisions[profile.ID] = profile.Revision
	}
	selected := make(map[string]bool)
	for _, profile := range supportedProfiles {
		selected[profile.ID] = proposedRevisions[profile.ID] == profile.Revision
	}
	for changed := true; changed; {
		changed = false
		for profile, required := range dependencies {
			if selected[profile] {
				for _, dependency := range required {
					if !selected[dependency] {
						selected[profile] = false
						changed = true
						break
					}
				}
			}
		}
	}
	var result []profileRevision
	for _, profile := range supportedProfiles {
		if selected[profile.ID] {
			result = append(result, profile)
		}
	}
	return result
}

func validateHelloPayload(payload map[string]any, source string) ([]profileRevision, error) {
	allowed := map[string]bool{
		"authority_id": true, "vehicle_id": true, "endpoint_id": true,
		"profiles": true, "implementation_id": true,
		"maximum_record_body": true, "capabilities": true,
	}
	for key := range payload {
		if !allowed[key] {
			return nil, fmt.Errorf("unknown HELLO payload field %q", key)
		}
	}
	authority, err := stringField(payload, "authority_id")
	if err != nil {
		return nil, err
	}
	vehicle, err := stringField(payload, "vehicle_id")
	if err != nil {
		return nil, err
	}
	endpoint, err := stringField(payload, "endpoint_id")
	if err != nil {
		return nil, err
	}
	if strings.Join([]string{authority, vehicle, endpoint}, "/") != source {
		return nil, errors.New("HELLO identity fields do not match source endpoint")
	}
	if implementation, present := payload["implementation_id"]; present {
		if text, ok := implementation.(string); !ok || text == "" {
			return nil, errors.New("implementation_id is invalid")
		}
	}
	if capabilities, present := payload["capabilities"]; present {
		if _, ok := capabilities.(map[string]any); !ok {
			return nil, errors.New("capabilities is not an object")
		}
	}
	entries, ok := payload["profiles"].([]any)
	if !ok || len(entries) == 0 {
		return nil, errors.New("HELLO profiles are not a non-empty array")
	}
	profiles := make([]profileRevision, 0, len(entries))
	seen := make(map[string]bool)
	for _, entry := range entries {
		fields, ok := entry.(map[string]any)
		if !ok || len(fields) != 2 {
			return nil, errors.New("HELLO profile entry is not an id/revision object")
		}
		id, idOK := fields["id"].(string)
		revision, revisionOK := fields["revision"].(string)
		if !idOK || !profilePattern.MatchString(id) ||
			!revisionOK || !revisionPattern.MatchString(revision) || seen[id] {
			return nil, errors.New("HELLO contains an invalid or duplicate profile entry")
		}
		seen[id] = true
		profiles = append(profiles, profileRevision{ID: id, Revision: revision})
	}
	return profiles, nil
}

func newSessionID() (string, error) {
	var value [16]byte
	if _, err := rand.Read(value[:]); err != nil {
		return "", err
	}
	return "go-" + hex.EncodeToString(value[:]), nil
}

func message(kind, source, destination, session string, sequence int, payload map[string]any) map[string]any {
	return map[string]any{
		"osi_version": "0.10.0",
		"profile":     "OSI-SW-1",
		"message_id":  fmt.Sprintf("go-%s-%d", strings.ToLower(kind), sequence),
		"timestamp":   time.Now().UTC().Format(time.RFC3339),
		"source":      source,
		"destination": destination,
		"type":        kind,
		"sequence":    sequence,
		"session_id":  session,
		"payload":     payload,
	}
}

func handle(connection *tls.Conn, serverEndpoint string) error {
	if err := connection.Handshake(); err != nil {
		return fmt.Errorf("TLS handshake: %w", err)
	}
	_ = connection.SetDeadline(time.Now().Add(10 * time.Second))
	hello, err := readRecord(connection, maxRecordBody)
	if err != nil {
		return err
	}
	source, err := stringField(hello, "source")
	if err != nil {
		return err
	}
	destination, err := stringField(hello, "destination")
	if err != nil {
		return err
	}
	if !peerMatches(connection, source) {
		return errors.New("source endpoint does not match client certificate identity")
	}
	payload, err := validateEnvelope(hello, "HELLO", source, serverEndpoint, "NONE", 1)
	if err != nil {
		return err
	}
	if destination != serverEndpoint || !endpointPattern.MatchString(source) {
		return errors.New("invalid source or destination endpoint")
	}
	profiles, err := validateHelloPayload(payload, source)
	if err != nil {
		return err
	}
	recordLimit := maxRecordBody
	if advertised, present := payload["maximum_record_body"]; present {
		advertisedNumber, ok := advertised.(json.Number)
		if !ok {
			return errors.New("maximum_record_body is not an integer")
		}
		parsedLimit, err := advertisedNumber.Int64()
		if err != nil || parsedLimit < 1 || parsedLimit > hardMaxRecordBody {
			return errors.New("maximum_record_body is outside the binding limit")
		}
		if int(parsedLimit) < recordLimit {
			recordLimit = int(parsedLimit)
		}
	}
	selected := negotiatedProfiles(profiles)
	if !containsProfile(selected, "OSI-SW-1") {
		return writeRecord(connection, message(
			"HELLO_ACK", serverEndpoint, source, "NONE", 1, map[string]any{
				"accepted":          false,
				"selected_profiles": []profileRevision{},
				"rejection_reason":  "No compatible mandatory software profile",
			},
		), maxRecordBody)
	}
	sessionID, err := newSessionID()
	if err != nil {
		return err
	}
	if err := writeRecord(connection, message("HELLO_ACK", serverEndpoint, source, sessionID, 1, map[string]any{
		"accepted": true, "selected_profiles": selected, "maximum_record_body": recordLimit,
	}), maxRecordBody); err != nil {
		return err
	}

	request, err := readRecord(connection, recordLimit)
	if err != nil {
		return err
	}
	requestPayload, err := validateEnvelope(request, "STATE_REQUEST", source, serverEndpoint, sessionID, 2)
	if err != nil {
		return err
	}
	for key := range requestPayload {
		if key != "requested_fields" {
			return fmt.Errorf("unknown STATE_REQUEST payload field %q", key)
		}
	}
	if fields, present := requestPayload["requested_fields"]; present {
		requested, ok := fields.([]any)
		if !ok {
			return errors.New("requested_fields is not an array")
		}
		seen := make(map[string]bool)
		for _, field := range requested {
			text, ok := field.(string)
			if !ok || seen[text] {
				return errors.New("requested_fields contains a non-string or duplicate value")
			}
			seen[text] = true
		}
	}
	return writeRecord(connection, message("STATE_REPORT", serverEndpoint, source, sessionID, 2, map[string]any{
		"interface_state":  "IDENTIFIED",
		"health":           "NOMINAL",
		"ready":            false,
		"active_faults":    []string{},
		"configuration_id": "go-reference-demo-0.10.0",
	}), recordLimit)
}

func containsProfile(values []profileRevision, target string) bool {
	for _, value := range values {
		if value.ID == target {
			return true
		}
	}
	return false
}

func main() {
	listenAddress := flag.String("listen", "127.0.0.1:0", "TCP listener address")
	certPath := flag.String("cert", "", "server certificate PEM")
	keyPath := flag.String("key", "", "server private key PEM")
	clientCAPath := flag.String("client-ca", "", "trusted client CA PEM")
	serverEndpoint := flag.String("endpoint", "example/target-01/service", "OSI server endpoint identity")
	flag.Parse()
	if *certPath == "" || *keyPath == "" || *clientCAPath == "" {
		log.Fatal("--cert, --key, and --client-ca are required")
	}
	certificate, err := tls.LoadX509KeyPair(*certPath, *keyPath)
	if err != nil {
		log.Fatal(err)
	}
	caPEM, err := os.ReadFile(*clientCAPath)
	if err != nil {
		log.Fatal(err)
	}
	clientCAs := x509.NewCertPool()
	if !clientCAs.AppendCertsFromPEM(caPEM) {
		log.Fatal("client CA file contains no certificates")
	}
	listener, err := net.Listen("tcp", *listenAddress)
	if err != nil {
		log.Fatal(err)
	}
	defer listener.Close()
	fmt.Printf("READY %s\n", listener.Addr().String())

	connection, err := listener.Accept()
	if err != nil {
		log.Fatal(err)
	}
	defer connection.Close()
	tlsConnection := tls.Server(connection, &tls.Config{
		Certificates: []tls.Certificate{certificate},
		ClientAuth:   tls.RequireAndVerifyClientCert,
		ClientCAs:    clientCAs,
		MinVersion:   tls.VersionTLS13,
		MaxVersion:   tls.VersionTLS13,
	})
	if err := handle(tlsConnection, *serverEndpoint); err != nil {
		log.Fatal(err)
	}
}
