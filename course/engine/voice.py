"""Kokoro text-to-speech with an on-disk cache.

tts(text) -> (wav_path, seconds). Same text + voice + speed always reuses the cached file,
so re-rendering a video after a visual tweak does not regenerate audio.
"""
import hashlib
import json
from pathlib import Path

import numpy as np
import soundfile as sf

CACHE = Path(__file__).resolve().parent.parent / "media" / "voice_cache"
CACHE.mkdir(parents=True, exist_ok=True)

VOICE = "af_heart"   # warm US-English female; alternatives: am_michael, bm_george, af_bella
SPEED = 1.0
SR = 24000

_pipeline = None


def _get_pipeline():
    global _pipeline
    if _pipeline is None:
        from kokoro import KPipeline
        _pipeline = KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M")
    return _pipeline


def tts(text, voice=None, speed=None):
    voice = voice or VOICE
    speed = speed or SPEED
    key = hashlib.sha1(json.dumps([text, voice, speed]).encode()).hexdigest()[:16]
    path = CACHE / f"{key}.wav"
    if not path.exists():
        chunks = [np.asarray(audio) for _, _, audio in _get_pipeline()(text, voice=voice, speed=speed)]
        audio = np.concatenate(chunks) if chunks else np.zeros(SR // 4)
        sf.write(path, audio, SR)
    info = sf.info(path)
    return str(path), info.frames / info.samplerate
