# -*- coding: utf-8 -*-
"""Minimal Python example showing how to load Mandarin-Aphasia-AudioVisual-144 (MAAV-144)
metadata and query orthogonal BGE-M3 semantic & DINOv2-Large visual similarities in O(1) time."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def lookup_upper(matrix_block: dict, id_a: str, id_b: str) -> float:
    if id_a == id_b:
        return 1.0
    ids = matrix_block["ids"]
    idx = {wid: i for i, wid in enumerate(ids)}
    i, j = sorted((idx[id_a], idx[id_b]))
    n = len(ids)
    flat = i * n - (i * (i + 1)) // 2 + (j - i - 1)
    return matrix_block["upper"][flat] / 1000.0


def main() -> None:
    with (ROOT / "metadata" / "words.csv").open("r", encoding="utf-8-sig") as f:
        words = {r["id"]: r for r in csv.DictReader(f)}
    mat = json.loads((ROOT / "matrices" / "similarity_matrix.json").read_text(encoding="utf-8"))

    examples = [
        ("lemon", "orange", "builtin-photo", "同类别高语义+高视觉"),
        ("mirror", "spoon", "builtin-illustration", "跨类别高视觉形态接近"),
        ("v-mop", "v-sweep", "builtin-verbs", "动词高语义近邻"),
        ("panda", "ambulance", "builtin-photo", "跨类别低干扰对照"),
    ]
    print(f"Loaded {len(words)} words from Mandarin-Aphasia-AudioVisual-144 (MAAV-144).\n")
    for a, b, bank, note in examples:
        sem = lookup_upper(mat["semantic"], a, b)
        vis = lookup_upper(mat["visual"][bank], a, b)
        print(f"{words[a]['text']} ({a}) <-> {words[b]['text']} ({b}) [{bank}] | semantic={sem:.3f}, visual={vis:.3f}  # {note}")


if __name__ == "__main__":
    main()
