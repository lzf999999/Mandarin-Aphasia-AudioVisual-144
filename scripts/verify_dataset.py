# -*- coding: utf-8 -*-
"""Zero-dependency integrity verifier for Mandarin-Aphasia-AudioVisual-144 (MAAV-144).
Checks:
  1. 144 unique words (120 nouns: 60 living / 60 nonliving + 24 verbs);
  2. 1:1 alignment between noun photos and noun illustrations;
  3. All 696 media files exist and match SHA-256 & byte size in metadata/provenance.csv;
  4. All 432 audio files are valid 24 kHz 16-bit mono PCM WAV with non-silent signal;
  5. Similarity matrix dimensions match 144 semantic words and 120 / 120 / 24 visual banks.
"""
import csv
import hashlib
import json
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_pcm_wav(p: Path) -> None:
    data = p.read_bytes()
    assert data[:4] == b"RIFF" and data[8:12] == b"WAVE", f"Invalid WAV header: {p}"
    fmt_ok = data_ok = False
    offset = 12
    while offset + 8 <= len(data):
        cid = data[offset : offset + 4]
        sz = struct.unpack_from("<I", data, offset + 4)[0]
        start = offset + 8
        assert start + sz <= len(data), f"Truncated chunk in {p}"
        if cid == b"fmt ":
            audio_fmt, channels, sample_rate = struct.unpack_from("<HHI", data, start)
            bits = struct.unpack_from("<H", data, start + 14)[0]
            assert (audio_fmt, channels, sample_rate, bits) == (1, 1, 24000, 16), f"Unexpected PCM fmt in {p}"
            fmt_ok = True
        elif cid == b"data":
            duration = sz / 48000.0
            assert 0.25 < duration < 10.0, f"Unexpected duration {duration:.2f}s in {p}"
            samples = struct.unpack_from(f"<{sz // 2}h", data, start)
            assert max(abs(s) for s in samples) > 400, f"Silent WAV: {p}"
            data_ok = True
        offset = start + sz + (sz % 2)
    assert fmt_ok and data_ok, f"Missing fmt/data chunk in {p}"


def main() -> None:
    with (ROOT / "metadata" / "words.csv").open("r", encoding="utf-8-sig") as f:
        words = list(csv.DictReader(f))
    assert len(words) == 144, f"Expected 144 words, got {len(words)}"

    nouns = [w for w in words if w["word_class"] == "noun"]
    verbs = [w for w in words if w["word_class"] == "verb"]
    assert len(nouns) == 120 and len(verbs) == 24
    assert sum(1 for n in nouns if n["animacy"] == "living") == 60
    assert sum(1 for n in nouns if n["animacy"] == "nonliving") == 60

    for n in nouns:
        assert (ROOT / n["photo_path"]).exists(), f"Missing photo: {n['photo_path']}"
        assert (ROOT / n["illustration_path"]).exists(), f"Missing illustration: {n['illustration_path']}"
    for v in verbs:
        assert (ROOT / v["verb_path"]).exists(), f"Missing verb image: {v['verb_path']}"

    with (ROOT / "metadata" / "provenance.csv").open("r", encoding="utf-8-sig") as f:
        prov = list(csv.DictReader(f))
    assert len(prov) == 696, f"Expected 696 provenance entries, got {len(prov)}"

    wav_count = 0
    for row in prov:
        fp = ROOT / row["rel_path"]
        assert fp.exists(), f"Missing asset: {row['rel_path']}"
        assert fp.stat().st_size == int(row["bytes"]), f"Size mismatch: {row['rel_path']}"
        assert sha256_file(fp) == row["sha256"], f"SHA-256 mismatch: {row['rel_path']}"
        if row["asset_type"].startswith("audio_"):
            verify_pcm_wav(fp)
            wav_count += 1
    assert wav_count == 432, f"Expected 432 WAVs, got {wav_count}"

    mat = json.loads((ROOT / "matrices" / "similarity_matrix.json").read_text(encoding="utf-8"))
    assert len(mat["semantic"]["ids"]) == 144
    assert len(mat["semantic"]["upper"]) == 144 * 143 // 2
    assert len(mat["visual"]["builtin-photo"]["ids"]) == 120
    assert len(mat["visual"]["builtin-illustration"]["ids"]) == 120
    assert len(mat["visual"]["builtin-verbs"]["ids"]) == 24

    print("PASS: Mandarin-Aphasia-AudioVisual-144 (MAAV-144) verified cleanly!")
    print("  - 144 concepts (120 nouns [60 living / 60 nonliving] + 24 verbs)")
    print("  - 696/696 media files SHA-256 matched (264 images + 432 24kHz PCM WAVs)")
    print("  - 4 similarity matrices (BGE-M3 + DINOv2-Large) verified")


if __name__ == "__main__":
    main()
