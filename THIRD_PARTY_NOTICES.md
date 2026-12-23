# Third-Party Notices and Asset Provenance

Mandarin-Aphasia-AudioVisual-144 (MAAV-144) combines original psycholinguistic annotations, verification tooling, and standardized stimuli with carefully attributed open research resources. Full per-file SHA-256 checksums, authors, and source URLs are listed in `metadata/provenance.csv`.

1. **Standardized Object Photographs — PLOS ONE Subset (63 images in `media/images/photos/`)**
   - **Source**: Moreno-Martínez, F. J., & Montoro, P. R. (2012). *An ecological alternative to Snodgrass & Vanderwart: 360 high quality colour images with norms for seven psycholinguistic variables*. PLOS ONE, 7(5), e37527.
   - **License**: Creative Commons Attribution (CC BY 4.0).

2. **Standardized Object Photographs — UCSD Brady Lab Subset (28 images in `media/images/photos/`)**
   - **Source**: Brady, T. F., Konkle, T., Alvarez, G. A., & Oliva, A. (2008). *Visual long-term memory has a massive storage capacity for object details*. Proceedings of the National Academy of Sciences (PNAS), 105(38), 14325–14329. https://bradylab.ucsd.edu/stimuli.html
   - **License**: Open academic / non-commercial research use with source attribution (per UCSD Vision & Memory Lab terms).

3. **Standardized Object Photographs — Wikimedia Commons Curated Real Photography (29 images in `media/images/photos/`)**
   - **Source**: Individually curated real-world photographs from Wikimedia Commons / Wikipedia (per-file titles, authors, and source permalinks recorded in `metadata/provenance.csv`), standardized to centered `640×640` pure-white studio canvases via foreground segmentation (`briaai/RMBG-1.4`).
   - **License**: CC0 / Public Domain / CC BY / CC BY-SA (exact per-file license listed in `metadata/provenance.csv`).

4. **Pictographic Illustrations (98 images in `media/images/illustrations/`)**
   - **Source**: ARASAAC — Aragonese Center of Augmentative and Alternative Communication (Government of Aragon, https://arasaac.org). Author: Sergio Palao.
   - **License**: Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0).
   - **Note**: Because this subset is licensed under CC BY-NC-SA 4.0 (and the Brady Lab subset is academic/non-commercial), the combined Mandarin-Aphasia-AudioVisual-144 dataset compilation is distributed strictly for **non-commercial research and educational use** under **CC BY-NC-SA 4.0**.

5. **Gap-Filling Flat Illustrations & Daily Action Verbs (22 noun illustrations + 24 verb illustrations)**
   - **Method**: Generated specifically for this benchmark using the open-weight model `Qwen/Qwen-Image-2.1-Turbo` (Apache-2.0, Qwen Team, https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo), followed by manual clinical QA inspection. *(Note: As of v1.1.0, `media/images/photos/` contains **zero** AI-generated images — all 120 noun photographs are 100% authentic real-world photographs.)*

6. **Three-Voice Mandarin Audio Stimuli (432 PCM WAV files in `media/audio/`)**
   - **Source**: Synthesized offline via Microsoft Azure / Edge Neural Text-to-Speech (`zh-CN-XiaoxiaoNeural`, `zh-CN-YunxiNeural`, and `zh-CN-XiaoxiaoNeural` slow rate) for non-commercial academic research. In v1.1.0, all 432 WAV files underwent full ASR (`faster-whisper large-v3-turbo`), acoustic $F_0$ pitch-contour, and multimodal listening audits, with 27 tonal/polyphone/interjection defects re-synthesized via semantic carrier phrases and millisecond `WordBoundary` alignment.

7. **Orthogonal Similarity Matrix Encoders (`matrices/`)**
   - **Semantic Encoder**: `BAAI/bge-m3` (MIT License, Beijing Academy of Artificial Intelligence).
   - **Visual Encoder**: `facebook/dinov2-large` (Apache-2.0 License, Meta AI Research).
