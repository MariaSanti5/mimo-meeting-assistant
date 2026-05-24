"""
Helper functions for Meeting Assistant.
"""
import json
from datetime import datetime


def format_action_items(actions: list) -> str:
    lines = []
    for i, a in enumerate(actions, 1):
        lines.append(f"{i}. [{a.get('priority', 'medium').upper()}] {a.get('task', 'N/A')} — Owner: {a.get('owner', 'TBD')} | Due: {a.get('deadline', 'TBD')}")
    return "\n".join(lines)


def format_decisions(decisions: list) -> str:
    lines = []
    for i, d in enumerate(decisions, 1):
        lines.append(f"{i}. {d.get('decision', 'N/A')} — {d.get('rationale', '')}")
    return "\n".join(lines)


def export_to_markdown(data: dict) -> str:
    md = f"# Meeting Notes — {datetime.now().strftime('%Y-%m-%d')}\n\n"
    md += f"## Summary\n{data.get('summary', 'N/A')}\n\n"
    md += f"## Action Items\n{format_action_items(data.get('action_items', []))}\n\n"
    md += f"## Decisions\n{format_decisions(data.get('decisions', []))}\n\n"
    md += f"## Follow-ups\n"
    for f in data.get("follow_ups", []):
        md += f"- {f}\n"
    return md


def validate_meeting_data(data: dict) -> tuple:
    if not data.get("transcript"):
        return False, "Transcript is required"
    if len(data["transcript"]) < 20:
        return False, "Transcript too short (min 20 chars)"
    return True, ""


def extract_participants(transcript: str) -> list:
    import re
    speakers = set()
    for match in re.finditer(r'^([A-Z][a-z]+):', transcript, re.MULTILINE):
        speakers.add(match.group(1))
    return list(speakers)
