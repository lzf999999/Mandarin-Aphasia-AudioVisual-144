# Datasheet for Mandarin-Aphasia-AudioVisual-144 (MAAV-144)

*Following the standardized framework of Gebru et al. (2021), "Datasheets for Datasets", Communications of the ACM 64(12): 86–92.*

---

## 1. Motivation

### For what purpose was the dataset created?
**Mandarin-Aphasia-AudioVisual-144 (MAAV-144)** was created to provide a standardized, clinically balanced, offline-ready Mandarin Chinese audio-visual stimulus benchmark for biomedical engineering and speech-language pathology (SLP) research—supporting auditory word-to-picture matching, confrontation naming, speech repetition, and computational error-pattern analysis in adult aphasia rehabilitation.

Existing open Mandarin picture–word banks frequently suffer from five practical limitations:
1. Skewed animacy distributions (living vs. non-living ratios far from 1:1);
2. Unaligned visual modalities (real photographs and line drawings cover disjoint vocabularies, preventing controlled cross-modality studies);
3. Lack of everyday action verbs for noun–verb dissociation evaluation;
4. Absence of structured psycholinguistic annotations and slow-rate Mandarin speech tracks;
5. Lack of orthogonal quantitative norms distinguishing lexical-semantic similarity from pure visual-form similarity.

**MAAV-144** resolves all five limitations in a single verifiable, lightweight (~57 MB) release.

### Who created the dataset and who funded it?
Created by DrawFree Lee (GitHub: `@lzf999999`) in 2026 as part of a biomedical engineering graduation thesis project (companion desktop rehabilitation system: 「听语」/ Tingyu). This is non-commercial academic research with no external commercial sponsorship.

---

## 2. Composition

### What do the instances represent?
Each of the **144 core lexical instances** (`metadata/words.csv`) represents a concrete, culturally familiar Mandarin Chinese concept:
- **120 Concrete Nouns**: Strictly balanced **60 living** (Animals 26, Fruits 17, Vegetables 17) and **60 non-living** (Daily Objects 18, Home/Furniture 12, Transport 10, Culture/Sports 10, Clothing 10).
- **24 Daily Action Verbs**: Covering Personal Care (8), Household Chores (8), and Everyday Activities (8).

### How many files are included in total?
- **264 visual stimulus images**: 120 noun photographs + 120 1:1-aligned noun illustrations + 24 verb illustrations.
- **432 audio stimulus files**: 144 words × 3 Mandarin voice profiles (`female_standard`, `male_standard`, `female_slow` at `-22%` speaking rate), all encoded as `24 kHz, 16-bit, Mono PCM WAV`.
- **4 precomputed similarity matrices** (`matrices/similarity_matrix.json`): 1 semantic upper-triangular matrix (`144 × 143 / 2 = 10,296` pairs) and 3 per-bank visual upper-triangular matrices (`7,140 + 7,140 + 276 = 14,556` pairs).
- **Total SHA-256 verified media files**: **696 files** (~56.8 MB total).

### What psycholinguistic annotations are provided?
Every word carries 6 structured clinical dimensions (adapted from Moreno-Martínez & Montoro, 2012):
- `animacy` (`living` / `nonliving`)
- `word_class` (`noun` / `verb`)
- `frequency_tier` (`high`: 71 nouns + 15 verbs; `medium`: 32 nouns + 9 verbs; `low`: 17 nouns)
- `syllable_count` (`1`: 16 nouns; `2`: 82 nouns + 20 verbs; `3+`: 22 nouns + 4 verbs)
- `visual_complexity` (`low`: 54 nouns + 6 verbs; `medium`: 47 nouns + 12 verbs; `high`: 19 nouns + 6 verbs)
- `pinyin`, `initial_consonant`, `semantic_tags` (pipe-separated), and concise clinician-oriented `clinical_note` (intended strictly for post-test clinician analysis, never displayed to patients during testing).

### Does the dataset contain confidential, offensive, or personally identifiable information?
**No.** The dataset contains exclusively everyday objects, animals, produce, and generic flat-illustrated daily actions. No human patient data, real personal photographs, personally identifiable information (PII), or medical records are included.

---

## 3. Collection Process

### How were the visual stimuli acquired or generated?
1. **50 Standardized Noun Photos**: Curated from the open CC-BY research supplement of Moreno-Martínez & Montoro (2012), *PLOS ONE*.
2. **98 Noun Illustrations**: Curated from the ARASAAC pictographic repository (Government of Aragon, CC BY-NC-SA 4.0).
3. **70 Gap-Filling Noun Photos + 22 New Balanced Noun Illustrations + 24 Action Verb Illustrations**: Generated using the open-weight diffusion model `Qwen/Qwen-Image-2.1-Turbo` (Apache-2.0) under standardized prompting (seamless pure white background, centered single subject, studio product lighting / clean dark-outline flat clinical illustration, zero text or watermarks).

### How were the audio stimuli produced?
Synthesized offline via Microsoft Neural Text-to-Speech (`zh-CN-XiaoxiaoNeural` standard, `zh-CN-YunxiNeural` standard, and `zh-CN-XiaoxiaoNeural` at `-22%` speaking rate), decoded via `ffmpeg` to uniform `24,000 Hz, 16-bit signed PCM, Mono WAV`, and programmatically validated for duration (`0.25–10.0 s`) and non-silent peak amplitude (`> 400`).

### How were the similarity matrices computed?
- **Semantic space**: `BAAI/bge-m3` embeddings over enriched Chinese concept descriptions (`<word>（<category>，<semantic_tags>）`), L2-normalized pairwise cosine similarity quantized to integers `0..1000`.
- **Visual space**: `facebook/dinov2-large` (concatenated CLS + mean patch tokens, L2-normalized) extracted over RGB white-composited images. Selecting a purely self-supervised vision transformer (zero text supervision) mathematically decouples visual morphology similarity from lexical-semantic similarity.

---

## 4. Preprocessing, Cleaning, and Quality Assurance

### Visual Quality Assurance Audit
All 116 newly generated images were compiled into contact sheets and manually inspected item-by-item against clinical usability criteria (unambiguous concept identity, pure white background, adequate figure-ground contrast for elderly viewers, zero text artifacts):
- **First-pass pass rate**: 106 / 116 (91.4%).
- **10 items rejected and regenerated** under targeted corrective prompts, then re-inspected to 10/10 pass:
  1. `book` (photo): initially misrendered due to single-character Chinese ambiguity; regenerated as clear navy hardcover book.
  2. `ambulance` (photo): regenerated with unmistakable red medical cross, red side stripe, and blue roof beacon.
  3. `lion` (photo): regenerated as adult male lion with prominent mane (replacing lioness).
  4. `toothbrush`, `soap`, `dress`, `fan` (photos): initially low white-on-white contrast; regenerated in vivid high-contrast colors against white background.
  5. `peanut` (illustration): regenerated with unmistakable cross-hatch peanut shell texture.
  6. `v-comb-hair`, `v-watch-tv` (verbs): regenerated with clearer focal action pose and visible TV screen.

### Automated Verification
Every release passes `python scripts/verify_dataset.py`, verifying 100% file presence, exact 60:60 animacy balance, 1:1 photo–illustration ID alignment, SHA-256 checksums across all 696 files, valid 24 kHz PCM headers across all 432 WAVs, and similarity matrix dimensionality consistency.

---

## 5. Uses

### Recommended Uses
- Developing and evaluating Mandarin Chinese aphasia auditory comprehension (`spoken word → picture`) and confrontation naming / repetition rehabilitation systems;
- Psycholinguistic experiments comparing photo vs. illustration visual load, living vs. non-living semantic category effects, word frequency/length effects, and noun vs. verb dissociations;
- Benchmarking similarity-guided adaptive distractor sampling and quantitative semantic vs. visual error attribution methods.

### Out-of-Scope / Prohibited Uses
- **Commercial redistribution or commercial SaaS deployment** (prohibited by the CC BY-NC-SA 4.0 terms inherited from the ARASAAC subset);
- **Automated clinical diagnosis** of aphasia subtypes, lesion localization, or severity grading without licensed speech-language pathologist (SLP) evaluation;
- Claiming synthetic TTS recordings as human-recorded normative phonetic corpora.

---

## 6. Distribution

- Distributed publicly via GitHub (`Mandarin-Aphasia-AudioVisual-144`, tagged `v1.0.0`) and archivable via Zenodo for persistent DOI assignment.
- Compiled dataset license: **CC BY-NC-SA 4.0**; helper Python scripts (`scripts/`): **MIT**.
- Full per-file provenance and third-party notices are bundled in `metadata/provenance.csv` and `THIRD_PARTY_NOTICES.md`.

---

## 7. Maintenance

- Maintained via GitHub Issues and versioned releases (`v1.x.0`).
- Future image refinements, regional lexical variants, or clinician-validated subjective familiarity/imageability ratings will follow semantic versioning without breaking existing `word_id` keys.
