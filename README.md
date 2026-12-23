# Mandarin-Aphasia-AudioVisual-144 (MAAV-144)

**普通话失语症标准化视听双模态刺激数据集（v1.1.0）**

[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-166b62.svg)](LICENSE)
[![Concepts](https://img.shields.io/badge/Concepts-144%20(120%20Nouns%20%2B%2024%20Verbs)-2b6cb0.svg)](metadata/words.csv)
[![Media](https://img.shields.io/badge/AudioVisual-264%20Images%20%2B%20432%20WAVs-c47c44.svg)](metadata/provenance.csv)
[![Matrices](https://img.shields.io/badge/Similarity-BGE--M3%20%2B%20DINOv2--Large-5c7168.svg)](matrices/similarity_matrix.json)

**Mandarin-Aphasia-AudioVisual-144 (MAAV-144)** is an open, non-commercial, clinically balanced audio-visual stimulus dataset designed for Mandarin Chinese aphasia auditory comprehension assessment, confrontation naming / speech repetition training, and computational psycholinguistics research.

![Mandarin-Aphasia-AudioVisual-144 Showcase](figures/sample_grid_preview.jpg)

---

## 核心特性 / Key Features

1. **严格均衡的 120 名词 + 24 动词词表 / Balanced 120-Noun + 24-Verb Lexicon**
   - **120 个具体名词**：严格 **1:1 生命性配比（60 生物 / 60 非生物）**，横跨 8 大日常语义类别（每类均 ≥ 10 词：动物 26、日用品 18、水果 17、蔬菜 17、家居 12、交通 10、文体 10、衣物 10），覆盖高频（71）/ 中频（32）/ 低频（17）与单音节（16）/ 双音节（82）/ 多音节（22）梯度。
   - **24 个生活动作动词**：覆盖生活自理（8）、居家家务（8）、日常活动（8），支持失语症临床经典的**名词–动词分离（Noun–Verb Dissociation）**评估。
2. **1:1 同词对齐的「100% 实拍白底实物照 × 扁平插画」双视觉模态 / 1:1 Aligned Dual Visual Modalities (100% Authentic Photos)**
   - 全部 120 个名词同时配备**100% 真实摄影白底标准实物照片**（零 AI 生图：PLOS ONE 63 张 + UCSD Brady Lab 28 张 + Wikimedia Commons 开源实拍 29 张，统一 `640×640` 纯白底居中）与**清晰轮廓扁平插画**，逐张人工视觉质检，支持严格受控的跨视觉模态对照实验。
3. **6 维结构化心理语言学临床标注 / 6-Dimensional Psycholinguistic Annotations**
   - 每词配备结构化标注：`animacy`（生命性）、`word_class`（词类）、`frequency_tier`（词频层级）、`syllable_count`（音节词长）、`visual_complexity`（视觉复杂度）、`pinyin` / `initial_consonant`（拼音与声母）、`semantic_tags`（语义/形态特征标签）与简明临床备注（`clinical_note`）。
4. **三声线全离线 24 kHz PCM 音频 / 3-Voice Audited Offline PCM Audio (432 WAVs)**
   - 全部 144 词提供 **标准女声（晓晓）**、**温和男声（云希）** 与 **自然慢读女声** 三套 `24 kHz, 16-bit, Mono PCM WAV`；v1.1.0 经 `faster-whisper large-v3-turbo` 全量听写、基频 $F_0$ 声调曲线测量与逐条复听，修复全部 27 条单字声调/叹词误读/轻声偏重异常，并修正 `backpack` 拼音标注（`bēi bāo`），通过非静音峰值与 SHA-256 校验。
5. **正交解耦的「语义 + 视觉」双模态相似度矩阵 / Orthogonal Semantic & Visual Similarity Matrices**
   - 离线预计算 **`BAAI/bge-m3`**（144 词中文语义，10,296 词对）与无文本监督的纯自监督视觉编码器 **`facebook/dinov2-large`**（264 图视觉形态）上三角余弦相似度矩阵（仅 98 KB），支持连续难度干扰项抽样与「语义混淆 vs 视觉形态混淆」定量归因。

![Dataset Overview](figures/dataset_overview.png)

---

## 数据规模与来源构成 / Composition & Provenance

| Subset / Modality | Count | Specification | Sources & Provenance |
|---|---:|---|---|
| **Noun Photos** (`media/images/photos/`) | 120 | **100% Real Photos**, `640×640` white-bg | 63 Moreno-Martínez & Montoro (2012, PLOS ONE, CC-BY) + 28 UCSD Brady Lab (2008, PNAS) + 29 Wikimedia Commons (CC0/PD/CC-BY/CC-BY-SA) |
| **Noun Illustrations** (`media/images/illustrations/`) | 120 | 1:1 aligned with Noun Photos | 98 ARASAAC (CC BY-NC-SA 4.0) + 22 Qwen-Image-2.1-Turbo (QA-verified) |
| **Action Verb Illustrations** (`media/images/verbs/`) | 24 | Clean flat clinical action scenes | 24 Qwen-Image-2.1-Turbo (QA-verified) |
| **Female Standard Audio** (`media/audio/female_standard/`) | 144 | 24 kHz 16-bit Mono PCM WAV | Microsoft Neural TTS (`zh-CN-XiaoxiaoNeural`) |
| **Male Standard Audio** (`media/audio/male_standard/`) | 144 | 24 kHz 16-bit Mono PCM WAV | Microsoft Neural TTS (`zh-CN-YunxiNeural`) |
| **Female Slow Audio (-22%)** (`media/audio/female_slow/`) | 144 | 24 kHz 16-bit Mono PCM WAV | Microsoft Neural TTS (`zh-CN-XiaoxiaoNeural`, `-22%`) |
| **Similarity Matrices** (`matrices/`) | 4 matrices | Quantized cosine (`0..1000`) | `BAAI/bge-m3` (semantic) + `facebook/dinov2-large` (visual) |

![Multimodal Similarity](figures/multimodal_similarity.png)

---

## 目录结构 / Repository Structure

```text
Mandarin-Aphasia-AudioVisual-144/
├── README.md                          # 中英双语数据集说明文档
├── DATASHEET.md                       # 完整 Datasheets for Datasets (Gebru et al., 2021) 规范档案
├── CITATION.cff                       # GitHub 标准学术引用元数据
├── LICENSE                            # CC BY-NC-SA 4.0 开源研究许可
├── THIRD_PARTY_NOTICES.md             # 第三方数据与开源模型完整版权归属声明
├── metadata/
│   ├── words.csv                      # 144 词心理语言学标注与文件路径表（UTF-8-BOM）
│   ├── words.json                     # JSON 格式词表
│   └── provenance.csv                 # 全部 696 个媒体文件的逐文件作者、许可与 SHA-256 校验台账
├── media/
│   ├── images/{photos,illustrations,verbs}/
│   └── audio/{female_standard,male_standard,female_slow}/
├── matrices/
│   ├── similarity_matrix.json         # 紧凑上三角语义/视觉双模态矩阵（98 KB）
│   ├── similarity_summary.json        # 统计摘要与高相似词对列表
│   ├── top_semantic_pairs.csv         # BGE-M3 语义最接近词对
│   ├── top_visual_pairs_photo.csv     # DINOv2 照片最接近图像对
│   ├── top_visual_pairs_illustration.csv
│   └── cross_category_visual_traps.csv # 跨类高视觉混淆词对清单
├── figures/                           # 300 DPI 学术配图（PNG + PDF）与样本拼图
└── scripts/
    ├── verify_dataset.py              # 零依赖完整性验证脚本（校验全部 696 文件 SHA-256 与 WAV 头）
    └── load_example.py                # Python 快速加载与 O(1) 相似度查询示例
```

---

## 快速复验与加载 / Quick Verification & Loading

使用标准 Python 3（零外部依赖）即可复验全部 696 个媒体文件的 SHA-256、24 kHz PCM 音频头与相似度矩阵维度：

```bash
python scripts/verify_dataset.py
python scripts/load_example.py
```

---

## 许可与伦理声明 / License & Ethics

- 本数据集面向**非商业学术研究、失语症康复辅助软件开发与临床教学基准评测**发布，整体采用 **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)** 协议（遵循 ARASAAC 原始非商业与相同方式共享条款）；`scripts/` 中的 Python 脚本代码采用 **MIT** 许可。
- 逐文件来源、原始作者与许可清单详见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) 与 [metadata/provenance.csv](metadata/provenance.csv)。
- 本数据集不含任何真实患者隐私数据或人脸信息；基于本刺激集产生的测验结果仅用于康复训练与科研记录，不构成临床医学诊断依据。

---

## 引用方式 / Citation

请使用 GitHub 右侧 **Cite this repository**（基于 [CITATION.cff](CITATION.cff)）或下方 BibTeX：

```bibtex
@dataset{lee2026maav144,
  title     = {Mandarin-Aphasia-AudioVisual-144 (MAAV-144): A Standardized Audio-Visual Stimulus Dataset for Mandarin Chinese Aphasia Rehabilitation},
  author    = {Lee, DrawFree},
  year      = {2026},
  version   = {1.1.0},
  publisher = {GitHub},
  url       = {https://github.com/lzf999999/Mandarin-Aphasia-AudioVisual-144},
  note      = {120 balanced nouns (60 living / 60 non-living, 1:1 photo and illustration aligned), 24 daily action verbs, 6-dimensional psycholinguistic annotations, 432 three-voice 24kHz PCM WAVs, and orthogonal BGE-M3 + DINOv2-Large similarity matrices}
}
```
