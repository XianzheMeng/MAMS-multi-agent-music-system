"""Atmosphere & SFX Agent - Generates ambient sounds and sound effects."""

import time
from typing import Any, Dict, Optional
from pathlib import Path

from pydub import AudioSegment
from agents.base_agent import BaseAgent
from clients.stable_audio_client import StableAudioClient
from config import config


class AtmosphereAgent(BaseAgent):
    """Atmosphere & Sound Effects Agent."""

    def __init__(self):
        super().__init__("Atmosphere")
        self.stable_audio_client = StableAudioClient()

    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate atmospheric audio."""
        prompt = input_data.get("prompt", "")
        duration = input_data.get("duration", 30)
        is_sfx = input_data.get("is_sfx", False)
        reference_audio = input_data.get("reference_audio")

        self.log(f"Generating atmosphere: {prompt[:50]}...")

        result = {}
        audio_path = None

        if not is_sfx:
            audio_path = await self.stable_audio_client.generate(
                prompt=prompt,
                duration=min(duration, 30),
                loop_to_duration=duration
            )
            result["audio_path"] = audio_path

        if reference_audio:
            self.log(f"Transforming reference audio: {reference_audio}")
            transformed_path = await self.stable_audio_client.audio_to_audio(
                input_audio_path=reference_audio,
                prompt=prompt,
                strength=0.6 if is_sfx else 0.8
            )
            result["transformed_audio"] = transformed_path
            if not audio_path:
                audio_path = transformed_path
                result["audio_path"] = audio_path

        # 修复：当 is_sfx=True 且无 reference_audio 时，生成静音占位符
        if audio_path is None:
            self.log("No audio generated. Creating silent placeholder to avoid crashes.")
            silent_path = Path(config.paths.temp_dir) / f"silent_{int(time.time())}.wav"
            silent_path.parent.mkdir(parents=True, exist_ok=True)
            silent = AudioSegment.silent(duration=duration * 1000)
            silent.export(str(silent_path), format="wav")
            audio_path = silent_path
            result["audio_path"] = audio_path
            result["is_placeholder"] = True

        result["metadata"] = {
            "prompt": prompt,
            "duration": duration,
            "is_sfx": is_sfx,
            "model": "stable-audio-2",
            "looped": duration > 30
        }

        self.log(f"Atmosphere generation complete. Output: {result.get('audio_path')}")
        return result