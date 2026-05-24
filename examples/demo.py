"""Demo for mimo-meeting-assistant."""
import asyncio, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from core.engine import MeetingAssistantEngine

async def main():
    engine = MeetingAssistantEngine()
    transcript = """Alice: Let's start with the Q3 review. Revenue is up 15%.
Bob: That's great. I think we should focus on customer retention next.
Alice: Agreed. Bob, can you create a retention strategy by Friday?
Bob: Sure, I'll have it ready by Thursday.
Alice: Perfect. Let's also schedule a follow-up meeting next Tuesday."""
    print("📋 Meeting Assistant Demo\n")
    result = await engine.analyze_transcript(transcript)
    print("Summary:", result.get("summary", "N/A"))
    print("\nAction Items:", result.get("action_items", []))
    print("\nDecisions:", result.get("decisions", []))

if __name__ == "__main__":
    asyncio.run(main())
