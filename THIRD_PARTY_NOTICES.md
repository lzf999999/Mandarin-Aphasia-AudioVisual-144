# Third-Party Notices and Asset Provenance

Mandarin-Aphasia-AudioVisual-144 (MAAV-144) combines original psycholinguistic annotations, verification tooling, and standardized stimuli with carefully attributed open research resources. Full per-file SHA-256 checksums, authors, and source URLs are listed in `metadata/provenance.csv`.

1. **Standardized Object Photographs (50 images in `media/images/photos/`)**
   - **Source**: Moreno-Martínez, F. J., & Montoro, P. R. (2012). *An ecological alternative to Snodgrass & Vanderwart: 360 high quality colour images with norms for seven psycholinguistic variables*. PLOS ONE, 7(5), e37527.
   - **License**: Creative Commons Attribution (CC BY 4.0).

2. **Pictographic Illustrations (98 images in `media/images/illustrations/`)**
   - **Source**: ARASAAC — Aragonese Center of Augmentative and Alternative Communication (Government of Aragon, https://arasaac.org). Author: Sergio Palao.
   - **License**: Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0).
   - **Note**: Because this subset is licensed under CC BY-NC-SA 4.0, the combined Mandarin-Aphasia-AudioVisual-144 dataset compilation is distributed under **CC BY-NC-SA 4.0** for strictly non-commercial research and educational use.

3. **Standardized Gap-Filling & Verb Stimuli (70 photos + 22 noun illustrations + 24 verb illustrations)**
   - **Method**: Generated specifically for this benchmark using the open-weight model `Qwen/Qwen-Image-2.1-Turbo` (Apache-2.0, Qwen Team, https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo), followed by manual clinical QA inspection and targeted regeneration of 10 outliers.

4. **Three-Voice Mandarin Audio Stimuli (432 PCM WAV files in `media/audio/`)**
   - **Source**: Synthesized offline via Microsoft Azure / Edge Neural Text-to-Speech (`zh-CN-XiaoxiaoNeural`, `zh-CN-YunxiNeural`, and `zh-CN-XiaoxiaoNeural` at `-22%` speaking rate) for non-commercial academic research.

5. **Orthogonal Similarity Matrix Encoders (`matrices/`)**
   - **Semantic Encoder**: `BAAI/bge-m3` (MIT License, Beijing Academy of Artificial Intelligence).
   - **Visual Encoder**: `facebook/dinov2-large` (Apache-2.0 License, Meta AI Research).
