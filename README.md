# 🎵 Agentic Harmony: Multi-Agent AI Music Generation System

> **From text to a complete song — fully automatic, multi‑agent, and ready to compose.**

**Agentic Harmony** is an end‑to‑end AI music generation system that turns your words into a finished track. You describe the music (genre, mood, duration), and our swarm of intelligent agents handles the rest: lyrics, vocal melody, instrumental accompaniment, atmospheric layers, stem separation, and professional‑grade mixing.

No musical expertise. No manual editing. Just your idea – and a complete song.

---

## ✨ Features

- 🧠 **Multi‑Agent Orchestration** – 8 specialized agents collaborate using LangGraph.
- 🎤 **Smart Lyrics Generation** – Powered by Zhipu AI GLM (or OpenAI) – creates meaningful, structured lyrics.
- 🎶 **Vocal Melody Synthesis** – Udio API generates authentic human‑like vocals.
- 🎸 **Instrumental Accompaniment** – MiniMax Music (or Stable Audio) creates rich, genre‑matched backing tracks.
- 🌊 **Atmosphere & Sound Effects** – Optional ambient layers for depth.
- 🔪 **Stem Separation** – Split vocals, drums, bass, and other instruments using Spleeter.
- 🎛️ **Intelligent Mixing** – Automatic alignment, gain staging, LUFS normalization, fades, and format conversion.
- 🛡️ **Graceful Degradation** – If any API fails, the system falls back to silent audio – your workflow never crashes.
- 💰 **Cost Monitoring** – Tracks every API call and estimates total generation cost.

---

## 🎯 How It Works
<img width="1584" height="672" alt="nanobanana-edited-2026-04-03T05-39-01-595Z" src="https://github.com/user-attachments/assets/045fa59f-443d-45d1-a51a-04bce2f47e8e" />


---

## 🚀 Quick Start

### 1. Clone & Install

```bash
git clone https://github.com/XianzheMeng/MAMS-multi-agent-music-system.git
cd agentic-harmony
pip install -r requirements.txt
```

> **System dependency:** [ffmpeg](https://ffmpeg.org/) is required for audio processing.  
> Ubuntu: `sudo apt install ffmpeg` | macOS: `brew install ffmpeg` | Windows: download from ffmpeg.org

### 2. Configure API Keys

Create a `.env` file in the project root:

```env
SUNO_API_URL=
SUNO_API_KEY=
MUREKA_API_URL=
MUREKA_API_KEY=
UDIO_API_URL=
UDIO_API_KEY=
UDIO_AUTH_TOKEN=
STABILITY_API_KEY=
MUBERT_API_KEY=
MUBERT_API_URL=
REPLICATE_API_TOKEN=
GOOGLE_APPLICATION_CREDENTIALS=
VERTEX_AI_PROJECT_ID=
VERTEX_AI_LOCATION=
OPENAI_API_KEY=
ALIYUN_ACCESS_KEY=
ALIYUN_ACCESS_SECRET=
ALIYUN_REGION=
TENCENT_SECRET_ID=
TENCENT_SECRET_KEY=
TENCENT_REGION=
TENCENT_MUSIC_API_ENDPOINT=
MINIMAX_API_KEY=
ZHIPUAI_API_KEY=
```

### 3. Run the System

```bash
python main.py
```

Then follow the interactive prompts:

```
Describe the music you want to generate: 
> A peaceful piano melody with soft strings, like a morning sunrise

Optional settings:
Genre (pop/electronic/rock/jazz/ambient): ambient
Mood (uplifting/melancholic/energetic/relaxing): relaxing
Duration in seconds (1-600, default 60): 45
Commercial use? (y/n): n
```

Sit back – the agents will generate lyrics, melody, accompaniment, and a final mixed track in seconds.

---

## 🧠 Architecture Overview

### Agents

| Agent | Responsibility | Backend |
|-------|----------------|---------|
| **CreativeDirectorAgent** | Parses user prompt, infers genre/mood/structure | Rule‑based + optional LLM |
| **LyricsAgent** | Generates structured lyrics (verses, chorus, bridge) | Zhipu AI GLM / OpenAI |
| **MelodyAgent** | Creates vocal melody (with lyrics) | Udio API |
| **AccompanimentAgent** | Produces instrumental backing track | MiniMax Music / Stable Audio |
| **AtmosphereAgent** | Adds ambient soundscapes or SFX | Stable Audio |
| **CommercialBGMAgent** | Royalty‑free background music (fallback) | Mubert / MiniMax |
| **StemSeparationAgent** | Splits audio into vocals, drums, bass, other | Spleeter |
| **MixFinalNode** | Aligns, mixes, normalizes, and converts audio | pydub + pyloudnorm |

### Workflow Orchestration

The entire pipeline is defined as a LangGraph state machine. Each node runs asynchronously, with timeouts and retries. The state (`WorkflowState`) holds all intermediate artifacts (lyrics, audio paths, stems, cost data) and propagates through the graph.

Key features:
- **Conditional routing** – e.g., stem separation only if vocals are present and enabled.
- **Checkpointing** – Workflows can be paused/resumed (memory checkpoint).
- **Concurrency control** – Max 5 concurrent workflows (semaphore).

---

## 🔧 Technical Deep Dive

### Audio Processing (`AudioMixer`)

- **`_align_tracks`**: Resamples all tracks to the highest sample rate, converts to stereo if needed, and pads shorter tracks with silence.
- **`overlay_audio`**: Overlays one audio file onto another at a specified position (ms) with optional volume adjustment (dB).
- **`mix_stems`**: Mixes multiple stems with per‑stem gain (e.g., vocals +3 dB, drums -3 dB, bass -2 dB, other -12 dB).
- **`normalize_loudness`**: LUFS normalization to -14 LUFS (using `pyloudnorm`); falls back to peak normalization.
- **`apply_fade`**: Adds fade‑in and fade‑out (configurable ms).
- **`save_as_format`**: Converts to WAV or MP3 with specified bitrate; default output directory is `./output`.

### Error Handling & Fallbacks

- Each client checks for API keys on initialization; if missing, it sets `available = False` and all methods return `None`.
- Every network call is wrapped in `asyncio.to_thread` with timeout (60‑300 seconds) and retries (exponential backoff).
- If a node fails (timeout or exception), the supervisor sets `state.error` and routes to `handle_error_node`.
- The error node attempts a fallback (pure instrumental via CommercialBGMAgent). If that fails, it generates a silent WAV file – your workflow always produces an output.

### Cost Monitoring

`CostMonitor` is thread‑safe and accumulates costs per service. It supports:
- `add_cost(service, amount, success, force_charge)`
- `get_total_cost()`
- `get_cost_report()`

Costs are printed at the end of each run.

---

## 📦 Example Output

After running the system, you'll get:

- **Final audio** saved in `output/final_<timestamp>.wav` (or `.mp3`)
- **Creative brief** printed to console: genre, mood, duration, has_vocals
- **Total cost** estimate (e.g., `$0.02` for a full generation)

Example creative brief:
```
Creative Brief:
  - Genre: pop
  - Mood: uplifting
  - Duration: 30s
  - Has Vocals: True
```

---

## 🛠️ Customization

### Change Output Format

Edit `.env` or `config.py`:
```python
output_format = "mp3"   # "wav" or "mp3"
output_bitrate = "320k"
```

### Adjust Stem Gains

In `config.py`:
```python
vocal_gain: float = 3.0     # boost vocals
drum_gain: float = -3.0
bass_gain: float = -2.0
other_gain: float = -12.0   # reduce accompaniment
```

### Enable/Disable Stem Separation

Pass `enable_stem_separation=False` in the user input (or modify `WorkflowState` default).

---

## 🧪 Testing Individual Components

The system includes standalone test scripts for each client:

```bash
python test_udio.py          # test Udio API
python test_mubert.py        # test MiniMax Music (via MubertClient)
python test_stable_audio.py  # test Stability AI
python test_lyrics.py        # test lyric generation (Zhipu AI)
```

---

## 📊 Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| langgraph | 0.2.0 | Workflow orchestration |
| pydub | 0.25.1 | Audio processing |
| spleeter | 2.4.0 | Stem separation |
| numpy | 1.24.3 | Numerical operations |
| aiohttp | latest | Async HTTP client |
| requests | 2.31.0 | Sync HTTP (for clients) |
| python-dotenv | 1.0.0 | Environment config |
| pyloudnorm | 0.1.1 | LUFS normalization |

---

## 🤝 Contributing

We welcome contributions! Please:
1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Open a pull request.

Areas that need help:
- Adding more music generation backends (Mureka, ACE-Step, etc.).
- Improving lyric generation quality (fine‑tuning prompts).
- Real‑time streaming output.
- Web interface (Gradio / Streamlit).


---

## 🙏 Acknowledgements

- [LangGraph](https://github.com/langchain-ai/langgraph) for the graph‑based orchestration.
- [Udio](https://udio.com) for vocal synthesis.
- [MiniMax](https://www.minimaxi.com) for music generation.
- [Zhipu AI](https://open.bigmodel.cn) for lyric generation.
- [Spleeter](https://github.com/deezer/spleeter) for stem separation.
- [pydub](https://github.com/jiaaro/pydub) for audio manipulation.

---

## 📬 Contact

For questions or collaborations, please open an issue or reach out to U202410203@hust.edu.cn.
