#!/usr/bin/env python3
"""Run deterministic OSI state-machine scenarios from the controlled registry."""

import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "registry" / "state-machines.json"


class StateMachine:
    def __init__(self, definition: dict):
        self.state = definition["initial"]
        self.states = set(definition["states"])
        self.transitions = {
            (transition["from"], transition["event"]): transition["to"]
            for transition in definition["transitions"]
        }
        self.trace = [{"state": self.state, "event": "INITIAL"}]

    def apply(self, event: str) -> str:
        key = (self.state, event)
        if key not in self.transitions:
            raise ValueError(f"event {event!r} is not valid from {self.state!r}")
        next_state = self.transitions[key]
        if next_state not in self.states:
            raise ValueError(f"transition targets unknown state {next_state!r}")
        self.state = next_state
        self.trace.append({"state": self.state, "event": event})
        return self.state


SCENARIOS = {
    "discovery-to-safe": (
        "software_interface",
        [
            "BEGIN_DISCOVERY",
            "PROFILES_AGREED",
            "PRECONDITIONS_VALID",
            "MISSION_SAFE_REQUEST",
        ],
    ),
    "grapple-service-release": (
        "grapple",
        [
            "CONTACT_DETECTED",
            "CAPTURE_CONFIRMED",
            "LOCK_CONFIRMED",
            "LOAD_TRANSFER_AUTHORIZED",
            "SERVICE_COMPLETE",
            "RELEASE_AUTHORIZED",
            "RELEASE_CONFIRMED",
            "SEPARATION_CONFIRMED",
        ],
    ),
    "power-enable-fault": (
        "electrical_power",
        [
            "MATE_INDICATED",
            "MATE_VALID",
            "ISOLATION_VALID",
            "AUTHORIZED_ENABLE",
            "PROTECTION_TRIP",
            "SAFE_DISABLE_CONFIRMED",
        ],
    ),
}


def run_scenario(name: str) -> dict:
    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    machine_name, events = SCENARIOS[name]
    machine = StateMachine(registry["machines"][machine_name])
    for event in events:
        machine.apply(event)
    return {"scenario": name, "final_state": machine.state, "trace": machine.trace}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenario", choices=sorted(SCENARIOS))
    args = parser.parse_args()
    print(json.dumps(run_scenario(args.scenario), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
