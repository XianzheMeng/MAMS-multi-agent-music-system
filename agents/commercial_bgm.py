"""Commercial BGM Agent - 生成商用背景音乐"""

from typing import Any, Dict, Optional
from pathlib import Path

from agents.base_agent import BaseAgent
from clients.mubert_client import MubertClient


class CommercialBGMAgent(BaseAgent):
    def __init__(self):
        super().__init__("CommercialBGM")
        self.client = MubertClient()

    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        genre = input_data.get("genre", "electronic")
        mood = input_data.get("mood", "uplifting")
        duration = input_data.get("duration", 60)
        use_case = input_data.get("use_case", "general")

        self.log(f"Generating background music: genre={genre}, mood={mood}, duration={duration}s")

        audio_path = await self.client.generate_stream(
            genre=genre,
            mood=mood,
            duration=duration
            # 注意：不传递 lyrics
        )

        if audio_path is None:
            self.log("Failed to generate music, returning None")
            return {"audio_path": None, "metadata": {}}

        result = {
            "audio_path": audio_path,
            "metadata": {
                "genre": genre,
                "mood": mood,
                "duration": duration,
                "use_case": use_case,
                "model": "minimax-music-2.5+",
                "royalty_free": True,
            }
        }
        self.log(f"Background music generated: {audio_path}")
        return result