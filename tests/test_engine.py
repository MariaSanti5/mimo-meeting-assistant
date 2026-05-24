"""Tests for Meeting Assistant Engine."""
import pytest, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from utils.helpers import validate_meeting_data, extract_participants, format_action_items, export_to_markdown
from core.engine import MeetingAssistantEngine

class TestHelpers:
    def test_validate_valid(self):
        ok, _ = validate_meeting_data({"transcript": "Alice: Hello\nBob: Hi there, let's discuss the project"})
        assert ok
    def test_validate_no_transcript(self):
        ok, err = validate_meeting_data({})
        assert ok is False
    def test_validate_short(self):
        ok, err = validate_meeting_data({"transcript": "short"})
        assert ok is False
    def test_extract_participants(self):
        p = extract_participants("Alice: Hello\nBob: Hi\nAlice: Great")
        assert "Alice" in p
        assert "Bob" in p
    def test_format_actions(self):
        result = format_action_items([{"task": "Do thing", "owner": "Bob", "priority": "high", "deadline": "Friday"}])
        assert "Do thing" in result
    def test_export_markdown(self):
        md = export_to_markdown({"summary": "Test summary", "action_items": [], "decisions": [], "follow_ups": []})
        assert "# Meeting Notes" in md

class TestEngine:
    def test_engine_init(self):
        e = MeetingAssistantEngine(api_key="test")
        assert e.api_key == "test"

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
