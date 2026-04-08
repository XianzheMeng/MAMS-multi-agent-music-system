"""Melody Agent - 根据歌词生成主旋律/人声"""

from typing import Any, Dict, Optional
from pathlib import Path

from agents.base_agent import BaseAgent
from clients.udio_client import UdioClient  # 也可用 MiniMax


class MelodyAgent(BaseAgent):
    def __init__(self):
        super().__init__("MelodyAgent")
        self.client = UdioClient()  # 或使用其他音乐生成客户端

    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        lyrics = input_data.get("lyrics", "")
        genre = input_data.get("genre", "pop")
        mood = input_data.get("mood", "neutral")
        duration = input_data.get("duration", 60)
        prompt = input_data.get("prompt", "")

        self.log(f"Generating melody with lyrics of length {len(lyrics)}...")
        # 将歌词和风格组合成 prompt（具体根据 API 要求调整）
        full_prompt = f"{genre}, {mood} music. Lyrics: {lyrics[:200]}"
        audio_path = await self.client.generate(
            prompt=full_prompt,
            style=genre,
            duration=duration
        )
        return {
            "main_audio": audio_path,
            "lyrics": lyrics,
            "genre": genre,
            "mood": mood
        }