package main

import (
	"encoding/binary"
	"encoding/json"
	"net"
	"testing"
)

func TestDecodeObjectRejectsDuplicateAndTrailingMembers(t *testing.T) {
	for _, input := range []string{
		`{"type":"HELLO","type":"COMMAND"}`,
		`{"type":"HELLO"} {}`,
		`[]`,
	} {
		if _, err := decodeObject([]byte(input)); err == nil {
			t.Errorf("decodeObject(%q) unexpectedly succeeded", input)
		}
	}
}

func TestReadRecordRejectsInvalidLengthsBeforeBodyRead(t *testing.T) {
	for _, length := range []uint32{0, maxRecordBody + 1} {
		reader, writer := net.Pipe()
		go func() {
			var prefix [4]byte
			binary.BigEndian.PutUint32(prefix[:], length)
			_, _ = writer.Write(prefix[:])
			_ = writer.Close()
		}()
		_, err := readRecord(reader, maxRecordBody)
		_ = reader.Close()
		if err == nil {
			t.Errorf("record length %d unexpectedly succeeded", length)
		}
	}
}

func TestReadRecordRejectsInvalidUTF8AndMalformedJSON(t *testing.T) {
	for _, body := range [][]byte{
		{0xff, 0xfe},
		[]byte(`{"broken"`),
	} {
		reader, writer := net.Pipe()
		go func() {
			var prefix [4]byte
			binary.BigEndian.PutUint32(prefix[:], uint32(len(body)))
			_, _ = writer.Write(append(prefix[:], body...))
			_ = writer.Close()
		}()
		_, err := readRecord(reader, maxRecordBody)
		_ = reader.Close()
		if err == nil {
			t.Errorf("record body %q unexpectedly succeeded", body)
		}
	}
}

func TestReadRecordAcceptsMaximumBodyAndFragmentedHeader(t *testing.T) {
	body := []byte(`{"value":1}`)
	for len(body) < maxRecordBody {
		body = append(body, ' ')
	}
	frame := make([]byte, 4+len(body))
	binary.BigEndian.PutUint32(frame[:4], uint32(len(body)))
	copy(frame[4:], body)

	reader, writer := net.Pipe()
	go func() {
		for _, chunk := range [][]byte{frame[:1], frame[1:3], frame[3:17], frame[17:]} {
			_, _ = writer.Write(chunk)
		}
		_ = writer.Close()
	}()
	message, err := readRecord(reader, maxRecordBody)
	_ = reader.Close()
	if err != nil {
		t.Fatal(err)
	}
	if value, ok := message["value"].(json.Number); !ok || value != "1" {
		t.Fatalf("unexpected decoded message: %#v", message)
	}
}

func TestReadRecordPreservesCoalescedRecords(t *testing.T) {
	reader, writer := net.Pipe()
	go func() {
		for _, value := range []string{`{"sequence":1}`, `{"sequence":2}`} {
			body := []byte(value)
			var prefix [4]byte
			binary.BigEndian.PutUint32(prefix[:], uint32(len(body)))
			_, _ = writer.Write(append(prefix[:], body...))
		}
		_ = writer.Close()
	}()
	first, err := readRecord(reader, maxRecordBody)
	if err != nil {
		t.Fatal(err)
	}
	second, err := readRecord(reader, maxRecordBody)
	_ = reader.Close()
	if err != nil {
		t.Fatal(err)
	}
	if first["sequence"] != json.Number("1") || second["sequence"] != json.Number("2") {
		t.Fatalf("unexpected records: %#v %#v", first, second)
	}
}

func TestWriteRecordHonorsNegotiatedLimit(t *testing.T) {
	reader, writer := net.Pipe()
	defer reader.Close()
	defer writer.Close()
	if err := writeRecord(writer, map[string]any{"payload": "too large"}, 1); err == nil {
		t.Fatal("response exceeding negotiated limit was accepted")
	}
}

func TestValidateEnvelopeRejectsOutOfOrderSequence(t *testing.T) {
	message := map[string]any{
		"osi_version": "0.10.0",
		"profile":     "OSI-SW-1",
		"message_id":  "test",
		"timestamp":   "2026-12-13T10:00:00Z",
		"source":      "example/client-01/service",
		"destination": "example/target-01/service",
		"type":        "STATE_REQUEST",
		"sequence":    json.Number("1"),
		"session_id":  "session",
		"payload":     map[string]any{},
	}
	if _, err := validateEnvelope(
		message, "STATE_REQUEST", "example/client-01/service",
		"example/target-01/service", "session", 2,
	); err == nil {
		t.Fatal("out-of-order sequence was accepted")
	}
}

func TestValidateEnvelopeExtensionDisposition(t *testing.T) {
	message := map[string]any{
		"osi_version": "0.10.0",
		"profile":     "OSI-SW-1",
		"message_id":  "test",
		"timestamp":   "2026-12-13T10:00:00Z",
		"source":      "example/client-01/service",
		"destination": "example/target-01/service",
		"type":        "STATE_REQUEST",
		"sequence":    json.Number("2"),
		"session_id":  "session",
		"payload":     map[string]any{},
		"extensions": map[string]any{
			"example/noncritical": map[string]any{
				"critical": false,
				"value":    "ignored",
			},
		},
	}
	if _, err := validateEnvelope(
		message, "STATE_REQUEST", "example/client-01/service",
		"example/target-01/service", "session", 2,
	); err != nil {
		t.Fatalf("unknown non-critical extension was rejected: %v", err)
	}
	message["extensions"] = map[string]any{
		"example/critical": map[string]any{
			"critical": true,
			"value":    "unsupported",
		},
	}
	if _, err := validateEnvelope(
		message, "STATE_REQUEST", "example/client-01/service",
		"example/target-01/service", "session", 2,
	); err == nil {
		t.Fatal("unknown critical extension was accepted")
	}
}

func TestValidateHelloPayloadBindsIdentityAndUniqueProfiles(t *testing.T) {
	payload := map[string]any{
		"authority_id": "example",
		"vehicle_id":   "client-01",
		"endpoint_id":  "service",
		"profiles": []any{
			map[string]any{"id": "OSI-SW-1", "revision": "0.10.0"},
			map[string]any{"id": "OSI-ID-1", "revision": "0.10.0"},
		},
	}
	if _, err := validateHelloPayload(payload, "example/client-01/service"); err != nil {
		t.Fatal(err)
	}
	if _, err := validateHelloPayload(payload, "example/other-client/service"); err == nil {
		t.Fatal("HELLO identity mismatch was accepted")
	}
	payload["profiles"] = []any{
		map[string]any{"id": "OSI-SW-1", "revision": "0.10.0"},
		map[string]any{"id": "OSI-SW-1", "revision": "0.9.0"},
	}
	if _, err := validateHelloPayload(payload, "example/client-01/service"); err == nil {
		t.Fatal("duplicate profile advertisement was accepted")
	}
}

func TestNegotiatedProfilesRequireExactRevision(t *testing.T) {
	proposed := []profileRevision{
		{ID: "OSI-SW-1", Revision: "0.9.0"},
		{ID: "OSI-ID-1", Revision: "0.10.0"},
		{ID: "OSI-DATA-1", Revision: "0.10.0"},
		{ID: "OSI-TIME-1", Revision: "0.10.0"},
		{ID: "OSI-SEC-1", Revision: "0.10.0"},
	}
	if containsProfile(negotiatedProfiles(proposed), "OSI-SW-1") {
		t.Fatal("profile with a non-matching revision was selected")
	}
}
