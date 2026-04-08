"""Accompaniment Agent - 生成纯音乐伴奏"""

from typing import Any, Dict
from agents.base_agent import BaseAgent
from clients.mubert_client import MubertClient


class AccompanimentAgent(BaseAgent):
    def __init__(self):
        super().__init__("AccompanimentAgent")
        self.client = MubertClient()

    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        genre = input_data.get("genre", "pop")
        mood = input_data.get("mood", "neutral")
        duration = input_data.get("duration", 60)
        # lyrics 参数虽被接收但不使用，因为 MubertClient 已忽略多余参数
        lyrics = input_data.get("lyrics", "")

        self.log(f"Generating accompaniment for {genre} {mood}...")
        audio_path = await self.client.generate_stream(
            genre=genre,
            mood=mood,
            duration=duration
            # 注意：不传递 lyrics，因为 MubertClient 已通过 **kwargs 吸收
        )
        return {"accompaniment_audio": audio_path}