#!/usr/bin/env python3
"""Generate Top 50 Standard Hindi pronunciation drills using ResembleAI Chatterbox (#6 voice)."""
import argparse
import csv
import subprocess
import urllib.request
from pathlib import Path

import torch
import torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--shard", type=int, default=0)
    parser.add_argument("--num-shards", type=int, default=1)
    args = parser.parse_args()

    out_dir = Path("audio/drills")
    out_dir.mkdir(parents=True, exist_ok=True)
    ref_dir = Path("/tmp/cb_refs")
    ref_dir.mkdir(parents=True, exist_ok=True)

    hi_prompt = ref_dir / "hi_f1.flac"
    if not hi_prompt.exists():
        urllib.request.urlretrieve(
            "https://storage.googleapis.com/chatterbox-demo-samples/mtl_prompts/hi_f1.flac",
            hi_prompt,
        )

    with open("drills_top50.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    shard_rows = [r for i, r in enumerate(rows) if i % args.num_shards == args.shard]
    print(f"Shard {args.shard}/{args.num_shards}: generating {len(shard_rows)} drills")

    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = ChatterboxMultilingualTTS.from_pretrained(device=device)
    # Cache reference voice conditionals once (Voice #6 official hi_f1.flac)
    model.prepare_conditionals(str(hi_prompt), exaggeration=0.45)

    for r in shard_rows:
        mp3_path = out_dir / r["file"]
        wav_path = out_dir / (r["file"].replace(".mp3", ".wav"))
        print(f"[{r['id']}] {r['standard']}")
        wav = model.generate(
            r["standard"],
            language_id="hi",
            audio_prompt_path=None,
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
        print(f"  -> {mp3_path} ({mp3_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
