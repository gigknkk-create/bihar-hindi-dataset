#!/usr/bin/env python3
"""Generate Standard Hindi pronunciation & accent-training samples using ResembleAI Chatterbox."""
import os
import subprocess
import urllib.request
from pathlib import Path

import torch
import torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

OUT_DIR = Path("audio/chatterbox")
OUT_DIR.mkdir(parents=True, exist_ok=True)
REF_DIR = Path("/tmp/cb_refs")
REF_DIR.mkdir(parents=True, exist_ok=True)

# Official Chatterbox Hindi female prompt
HI_F_PROMPT = REF_DIR / "hi_f1.flac"
if not HI_F_PROMPT.exists():
    urllib.request.urlretrieve(
        "https://storage.googleapis.com/chatterbox-demo-samples/mtl_prompts/hi_f1.flac",
        HI_F_PROMPT,
    )

# Clean native Hindi male prompt via edge-tts for male speaker voice cloning
HI_M_MP3 = REF_DIR / "hi_m1.mp3"
HI_M_WAV = REF_DIR / "hi_m1.wav"
if not HI_M_WAV.exists():
    subprocess.run(
        [
            "edge-tts",
            "--voice", "hi-IN-MadhurNeural",
            "--text", "नमस्ते, मेरा नाम राहुल है और आज हम शुद्ध हिंदी उच्चारण का अभ्यास करेंगे।",
            "--write-media", str(HI_M_MP3),
        ],
        check=True,
    )
    subprocess.run(
        ["ffmpeg", "-y", "-i", str(HI_M_MP3), "-ar", "24000", "-ac", "1", str(HI_M_WAV)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

SAMPLES = [
    (
        "cb_hi_f_sh_sa",
        str(HI_F_PROMPT),
        "श्याम ने शाम को शहर की शानदार दुकान से सफ़ेद शर्ट खरीदी।",
    ),
    (
        "cb_hi_f_nukta_diphthong",
        str(HI_F_PROMPT),
        "बाज़ार में रोज़ ताज़ा सब्ज़ी मिलती है और इसका स्वाद बहुत अच्छा है।",
    ),
    (
        "cb_hi_f_grammar_schwa",
        str(HI_F_PROMPT),
        "मेरी बहन तीन दिन बाद परीक्षा देने शहर जा रही है।",
    ),
    (
        "cb_hi_m_greeting",
        str(HI_M_WAV),
        "नमस्ते, आप कैसे हैं? मैं ठीक हूँ, आज सुबह बाज़ार से सामान लाना है।",
    ),
    (
        "cb_hi_m_dialogue_1",
        str(HI_M_WAV),
        "भैया, यह टमाटर कितने का है? इतना महँगा क्यों, मुझे दो किलो दे दो।",
    ),
    (
        "cb_hi_f_dialogue_2",
        str(HI_F_PROMPT),
        "चाय के साथ गरम समोसा मिलेगा क्या? हाँ, आज सुबह से बहुत ठंड है।",
    ),
]

device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"Loading ChatterboxMultilingualTTS on {device}...")
model = ChatterboxMultilingualTTS.from_pretrained(device=device)

for name, prompt_path, text in SAMPLES:
    wav_path = OUT_DIR / f"{name}.wav"
    mp3_path = OUT_DIR / f"{name}.mp3"
    print(f"Generating {name}: {text}")
    wav = model.generate(
        text,
        language_id="hi",
        audio_prompt_path=prompt_path,
        exaggeration=0.45,
        cfg_weight=0.5,
    )
    ta.save(str(wav_path), wav, model.sr)
    subprocess.run(
        ["ffmpeg", "-y", "-i", str(wav_path), "-codec:a", "libmp3lame", "-b:a", "128k", str(mp3_path)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    wav_path.unlink(missing_ok=True)
    print(f"Saved {mp3_path} ({mp3_path.stat().st_size} bytes)")
