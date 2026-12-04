---
name: speech-to-text
description: "Use when transcribing speech — Whisper / faster-whisper / whisper.cpp or hosted STT APIs, ffmpeg audio preprocessing, VAD and chunking long audio, language detection, word-level timestamps, speaker diarisation (pyannote), SRT/VTT subtitle output, streaming recognition, and accuracy evaluation (WER)."
license: MIT
---

# Speech to Text

## When to Use This Skill
- Transcribing meetings, podcasts, interviews, or videos
- Generating captions/subtitles
- Voice input for an app

## Preprocess audio
```bash
ffmpeg -i input.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le audio.wav
```
Mono 16 kHz is what most models expect. Normalise loudness for quiet recordings; trim long silences.

## faster-whisper
```python
from faster_whisper import WhisperModel

model = WhisperModel("large-v3", device="cuda", compute_type="float16")
# CPU: device="cpu", compute_type="int8"; smaller models: "small", "medium", "distil-large-v3"
segments, info = model.transcribe(
    "audio.wav",
    vad_filter=True,               # skip silence, reduces hallucinations
    word_timestamps=True,
    beam_size=5,
    initial_prompt="Kubernetes, PostgreSQL, OpenCode",   # vocabulary hints
)
print(info.language, info.language_probability)
for s in segments:                 # generator — transcription happens as you iterate
    print(f"[{s.start:.2f} → {s.end:.2f}] {s.text}")
```
whisper.cpp runs well on CPUs and Apple Silicon; hosted APIs avoid GPU ops.

## Subtitles
```python
def ts(t):
    h, rem = divmod(t, 3600); m, s = divmod(rem, 60)
    return f"{int(h):02}:{int(m):02}:{s:06.3f}".replace(".", ",")

with open("out.srt", "w") as f:
    for i, s in enumerate(segments, 1):
        f.write(f"{i}\n{ts(s.start)} --> {ts(s.end)}\n{s.text.strip()}\n\n")
```
Keep lines ≤ 42 characters and ≤ 2 lines; split long segments using word timestamps.

## Diarisation
Run a diariser (e.g., pyannote) to get speaker turns, then assign each
transcribed word to the overlapping speaker turn. WhisperX packages
alignment + diarisation.

## Streaming
- Use a streaming-capable API or model with VAD-based chunking.
- Emit partial (interim) results, then finalise on silence.
- Budget for latency: chunk size trades accuracy against delay.

## Accuracy
- Measure Word Error Rate on a labelled sample of your own audio.
- Common failure: hallucinated repeated text on silence/music — use VAD and `condition_on_previous_text=False` if it loops.
- Provide domain vocabulary via prompts/hints.
- Specify `language` when known instead of auto-detect.

## Rules
- Get consent and handle recordings as sensitive data.
- Store timestamps with the text; they're needed for search and editing.
