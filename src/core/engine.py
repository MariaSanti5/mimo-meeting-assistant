"""
Meeting Assistant Engine — extracts notes, actions, and decisions from transcripts.
"""
import os
import json
import asyncio
import aiohttp
from typing import Optional

MIMO_API_URL = "https://api.xiaomi.com/v1/chat/completions"
MIMO_MODEL = "MiMo-V2.5"


class MeetingAssistantEngine:
    """AI-powered meeting notes engine."""

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("MIMO_API_KEY", "")

    async def _call_mimo(self, prompt: str) -> str:
        headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
        payload = {
            "model": MIMO_MODEL,
            "messages": [
                {"role": "system", "content": "You are a meeting assistant. Extract structured information from meeting transcripts."},
                {"role": "user", "content": prompt},
            ],
            "temperature": 0.3,
            "max_tokens": 3000,
        }
        async with aiohttp.ClientSession() as session:
            async with session.post(MIMO_API_URL, json=payload, headers=headers) as resp:
                data = await resp.json()
                return data["choices"][0]["message"]["content"]

    async def analyze_transcript(self, transcript: str) -> dict:
        prompt = (
            f"Analyze this meeting transcript:\n\n{transcript}\n\n"
            f"Extract:\n1. Meeting summary (2-3 paragraphs)\n"
            f"2. Key action items (task, owner, deadline)\n"
            f"3. Decisions made (decision, rationale)\n"
            f"4. Follow-up items\n5. Participants mentioned\n6. Key topics discussed\n\n"
            f"Format as JSON with keys: summary, action_items (array of {task, owner, deadline}), "
            f"decisions (array of {decision, rationale}), follow_ups, participants, topics"
        )
        result = await self._call_mimo(prompt)
        try:
            return json.loads(result)
        except json.JSONDecodeError:
            return {"summary": result[:500], "action_items": [], "decisions": []}

    async def extract_actions(self, transcript: str) -> list:
        prompt = (
            f"Extract all action items from this transcript:\n\n{transcript}\n\n"
            f"Format as JSON array with: task, owner, deadline, priority (high/medium/low)"
        )
        result = await self._call_mimo(prompt)
        try:
            return json.loads(result)
        except json.JSONDecodeError:
            return [{"task": "Review transcript", "owner": "TBD", "deadline": "TBD"}]

    async def generate_summary(self, transcript: str) -> str:
        prompt = (
            f"Create an executive summary of this meeting:\n\n{transcript}\n\n"
            f"Keep it concise: key points, decisions, and next steps."
        )
        return await self._call_mimo(prompt)

    async def process(self, data: dict) -> dict:
        mode = data.get("mode", "analyze")
        transcript = data.get("transcript", "")
        if mode == "analyze":
            r = await self.analyze_transcript(transcript)
            return {**r, "status": "success"}
        elif mode == "actions":
            r = await self.extract_actions(transcript)
            return {"action_items": r, "status": "success"}
        elif mode == "summary":
            r = await self.generate_summary(transcript)
            return {"summary": r, "status": "success"}
        return {"error": "Invalid mode", "status": "error"}
