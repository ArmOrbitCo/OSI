#!/usr/bin/env python3
"""Render a deterministic OSI simulation report as a standalone HTML timeline."""

import argparse
import html
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[1]


def render(report: dict) -> str:
    rows = []
    for event in report["events"]:
        states = ", ".join(
            f"{name}={state}" for name, state in sorted(event["states"].items())
        )
        details = json.dumps(event["details"], indent=2, sort_keys=True)
        telemetry = (
            json.dumps(event["telemetry"], sort_keys=True)
            if "telemetry" in event
            else ""
        )
        rows.append(
            "<tr>"
            f"<td>{event['sequence']}</td>"
            f"<td>{event['sim_time_ms']} ms</td>"
            f"<td>{html.escape(event['label'] or event['action'])}</td>"
            f"<td><span class=\"status\">{html.escape(event['status'])}</span></td>"
            f"<td>{html.escape(states)}</td>"
            f"<td><details><summary>Details</summary><pre>{html.escape(details)}</pre>"
            f"{'<pre>' + html.escape(telemetry) + '</pre>' if telemetry else ''}</details></td>"
            "</tr>"
        )
    checks = "".join(
        "<li class=\""
        + ("pass" if check["passed"] else "fail")
        + "\">"
        + html.escape(
            f"{check['name']}: expected {check['expected']}, got {check['actual']}"
        )
        + "</li>"
        for check in report["final_checks"]
    )
    result = "PASS" if report["passed"] else "FAIL"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>OSI Demo: {html.escape(report['scenario_id'])}</title>
<style>
body{{font:16px/1.5 system-ui,sans-serif;max-width:1200px;margin:2rem auto;padding:0 1rem;color:#17212b}}
h1{{margin-bottom:.2rem}} .badge{{font-weight:700;color:{'#137333' if report['passed'] else '#b3261e'}}}
.notice{{padding:1rem;border-left:4px solid #b7791f;background:#fff8e6}}
table{{border-collapse:collapse;width:100%;margin:1rem 0}} th,td{{border:1px solid #ccd3da;padding:.6rem;text-align:left;vertical-align:top}}
th{{background:#eef2f6}} pre{{white-space:pre-wrap;overflow-wrap:anywhere;background:#f5f7f9;padding:.6rem}}
.pass{{color:#137333}} .fail{{color:#b3261e}} .status{{font-weight:700}}
</style>
</head>
<body>
<h1>OSI Demo Simulation</h1>
<p><strong>Scenario:</strong> {html.escape(report['scenario_id'])}
&nbsp; <strong>Result:</strong> <span class="badge">{result}</span></p>
<p class="notice">{html.escape(report['scope'])}</p>
<h2>Final checks</h2><ul>{checks}</ul>
<h2>Event timeline</h2>
<table><thead><tr><th>#</th><th>Virtual time</th><th>Event</th><th>Result</th><th>States</th><th>Details</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table>
<h2>Final state</h2>
<pre>{html.escape(json.dumps(report['final_states'], indent=2, sort_keys=True))}</pre>
</body>
</html>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        report = json.loads(args.report.read_text(encoding="utf-8"))
        schema = json.loads(
            (ROOT / "schemas/osi-simulation-report.schema.json").read_text(
                encoding="utf-8"
            )
        )
        Draft202012Validator.check_schema(schema)
        errors = list(Draft202012Validator(schema).iter_errors(report))
        if errors:
            raise ValueError(f"invalid report: {errors[0].message}")
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(render(report), encoding="utf-8")
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"render error: {error}", file=sys.stderr)
        return 2
    print(f"Rendered: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
