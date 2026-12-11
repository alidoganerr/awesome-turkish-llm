# awesome-turkish-llm

Models, datasets, benchmarks and tools for working with language models in Turkish. Each project shows its license and the month of its last update.

The license and date columns aren't typed by hand. `update.py` reads them from the Hugging Face, GitHub and arXiv APIs and rewrites the tables, so they can be refreshed in one run. "Updated" is the last change on Hugging Face or the last push on GitHub; it says nothing about quality. A `-` in the license column means the page doesn't state one.

For a longer list of Turkish models and papers, see [awesome-turkish-language-models](https://github.com/kesimeg/awesome-turkish-language-models). This one is shorter and also covers speech, MCP servers and writing skills.

<!-- list:start -->
## Models

| Name | What it is | License | Updated |
|---|---|---|---|
| [ytu-ce-cosmos/Turkish-Gemma-9b-T1](https://huggingface.co/ytu-ce-cosmos/Turkish-Gemma-9b-T1) | 9B, built on Gemma 2 | gemma | 2026-04 |
| [ytu-ce-cosmos/Turkish-Gemma-4b-T1-Scout](https://huggingface.co/ytu-ce-cosmos/Turkish-Gemma-4b-T1-Scout) | 4B, built on Gemma 3 | gemma | 2026-03 |
| [ytu-ce-cosmos/Turkish-Llama-8b-DPO-v0.1](https://huggingface.co/ytu-ce-cosmos/Turkish-Llama-8b-DPO-v0.1) | 8B Llama 3 model with DPO tuning | llama3 | 2024-12 |
| [Trendyol/Trendyol-LLM-8B-T1](https://huggingface.co/Trendyol/Trendyol-LLM-8B-T1) | 8B, built on Qwen3 | apache-2.0 | 2025-07 |
| [Trendyol/Trendyol-LLM-Asure-12B](https://huggingface.co/Trendyol/Trendyol-LLM-Asure-12B) | 12B image and text model, built on Gemma 3 | gemma | 2026-02 |
| [Trendyol/Trendyol-Vision-Master](https://huggingface.co/Trendyol/Trendyol-Vision-Master) | Image and text model from Trendyol, built on Qwen3.5 | cc-by-4.0 | 2026-08 |
| [vngrs-ai/Kumru-2B](https://huggingface.co/vngrs-ai/Kumru-2B) | 2B model from VNGRS | apache-2.0 | 2025-09 |
| [newmindai/Mecellem-Qwen3-1.7B-TR](https://huggingface.co/newmindai/Mecellem-Qwen3-1.7B-TR) | 1.7B legal-domain model, built on Qwen3 | apache-2.0 | 2026-01 |
| [AlicanKiraz0/Mizan-27B-Turkish-Legal-LLM-Q4_K_M-GGUF](https://huggingface.co/AlicanKiraz0/Mizan-27B-Turkish-Legal-LLM-Q4_K_M-GGUF) | 27B legal-domain model in GGUF, built on Qwen3.6 | cc-by-nc-4.0 | 2026-08 |
| [WiroAI/OpenR1-Qwen-7B-Turkish](https://huggingface.co/WiroAI/OpenR1-Qwen-7B-Turkish) | 7B reasoning model, built on Qwen2.5 | apache-2.0 | 2025-03 |
| [TURKCELL/Turkcell-LLM-7b-v1](https://huggingface.co/TURKCELL/Turkcell-LLM-7b-v1) | 7B chat model from Turkcell | apache-2.0 | 2024-04 |
| [KOCDIGITAL/Kocdigital-LLM-8b-v0.1](https://huggingface.co/KOCDIGITAL/Kocdigital-LLM-8b-v0.1) | 8B model from Koç Digital | llama3 | 2024-05 |
| [asafaya/kanarya-2b](https://huggingface.co/asafaya/kanarya-2b) | 2B GPT-J model pretrained on Turkish | apache-2.0 | 2024-03 |
| [boun-tabi-LMG/TURNA](https://huggingface.co/boun-tabi-LMG/TURNA) | Language model from Boğaziçi University | other | 2024-05 |

## Embeddings and rerankers

| Name | What it is | License | Updated |
|---|---|---|---|
| [ytu-ce-cosmos/modernbert-tr-embed](https://huggingface.co/ytu-ce-cosmos/modernbert-tr-embed) | Sentence embeddings on a Turkish ModernBERT | apache-2.0 | 2026-07 |
| [ytu-ce-cosmos/modernbert-tr-reranker](https://huggingface.co/ytu-ce-cosmos/modernbert-tr-reranker) | Reranker on the same ModernBERT | apache-2.0 | 2026-07 |
| [ytu-ce-cosmos/modernbert-tr-base](https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base) | Base Turkish ModernBERT; the embed and reranker models above are built on it | apache-2.0 | 2026-07 |
| [ytu-ce-cosmos/turkish-e5-large](https://huggingface.co/ytu-ce-cosmos/turkish-e5-large) | Retrieval embeddings, built on multilingual E5 | mit | 2025-12 |
| [ytu-ce-cosmos/turkish-colbert](https://huggingface.co/ytu-ce-cosmos/turkish-colbert) | ColBERT-style late-interaction retrieval | mit | 2026-08 |
| [newmindai/Mursit-Large-TR-Retrieval](https://huggingface.co/newmindai/Mursit-Large-TR-Retrieval) | Retrieval embeddings from newmindai | apache-2.0 | 2026-01 |
| [Trendyol/TY-ecomm-embed-multilingual-base-v1.2.0](https://huggingface.co/Trendyol/TY-ecomm-embed-multilingual-base-v1.2.0) | E-commerce embeddings, built on gte-multilingual | apache-2.0 | 2025-05 |
| [boun-tabilab/TabiBERT](https://huggingface.co/boun-tabilab/TabiBERT) | Encoder model from Boğaziçi University | apache-2.0 | 2026-01 |
| [dbmdz/bert-base-turkish-cased](https://huggingface.co/dbmdz/bert-base-turkish-cased) | Turkish BERT | mit | 2025-06 |
| [BAAI/bge-m3](https://huggingface.co/BAAI/bge-m3) | Multilingual embeddings that include Turkish | mit | 2024-07 |
| [intfloat/multilingual-e5-large](https://huggingface.co/intfloat/multilingual-e5-large) | Multilingual embeddings that include Turkish | mit | 2026-04 |

## Speech

| Name | What it is | License | Updated |
|---|---|---|---|
| [Trendyol/Trendyol-TTS](https://huggingface.co/Trendyol/Trendyol-TTS) | Text to speech, built on VoxCPM2 | mit | 2026-06 |
| [coqui/XTTS-v2](https://huggingface.co/coqui/XTTS-v2) | Multilingual text to speech with voice cloning; Turkish is one of its languages | other | 2023-12 |
| [facebook/mms-tts-tur](https://huggingface.co/facebook/mms-tts-tur) | Turkish text to speech from Meta's MMS | cc-by-nc-4.0 | 2023-09 |
| [turkmedstt/whisper-large-v3-turkish-general](https://huggingface.co/turkmedstt/whisper-large-v3-turkish-general) | Whisper large-v3 fine-tuned on Turkish | apache-2.0 | 2026-06 |
| [selimc/whisper-large-v3-turbo-turkish](https://huggingface.co/selimc/whisper-large-v3-turbo-turkish) | Whisper large-v3 turbo fine-tuned on Turkish | mit | 2025-03 |
| [turkish-sa-asr/bitig-large-v1.0](https://huggingface.co/turkish-sa-asr/bitig-large-v1.0) | Whisper large-v3 fine-tuned on Turkish, with a faster-whisper build | apache-2.0 | 2026-12 |
| [mihuai/turkish-stt-66m-v2](https://huggingface.co/mihuai/turkish-stt-66m-v2) | 66M streaming speech recognition that runs on CPU, Zipformer with sherpa-onnx | other | 2026-11 |
| [openai/whisper-large-v3](https://huggingface.co/openai/whisper-large-v3) | Multilingual speech recognition from OpenAI | apache-2.0 | 2024-08 |
| [ysdede/turkish_asr_leaderboard](https://huggingface.co/spaces/ysdede/turkish_asr_leaderboard) | Compares Turkish speech recognition models | - | 2026-06 |
| [alidoganerr/turkish-wer](https://github.com/alidoganerr/turkish-wer) | Word error rate for Turkish speech recognition, split by where the errors come from | MIT | 2026-12 |
| [issai/Turkish_Speech_Corpus](https://huggingface.co/datasets/issai/Turkish_Speech_Corpus) | Turkish speech corpus | mit | 2025-02 |

## Benchmarks and leaderboards

| Name | What it is | License | Updated |
|---|---|---|---|
| [KUIS-AI/Cetvel](https://huggingface.co/spaces/KUIS-AI/Cetvel) | Leaderboard for understanding, generation and cultural knowledge | mit | 2026-01 |
| [TurkBench/TurkBench](https://huggingface.co/spaces/TurkBench/TurkBench) | Benchmark and leaderboard for Turkish LLMs | mit | 2026-08 |
| [AYueksel/TurkishMMLU](https://huggingface.co/datasets/AYueksel/TurkishMMLU) | MMLU-style multiple-choice questions | - | 2025-02 |
| [alibayram/turkish_mmlu_leaderboard](https://huggingface.co/spaces/alibayram/turkish_mmlu_leaderboard) | Leaderboard on a Turkish MMLU set | cc-by-nc-4.0 | 2025-12 |
| [newmindai/Mizan](https://huggingface.co/spaces/newmindai/Mizan) | Results for embedding models | apache-2.0 | 2026-01 |
| [ytu-ce-cosmos/gsm8k_tr](https://huggingface.co/datasets/ytu-ce-cosmos/gsm8k_tr) | GSM8K in Turkish | apache-2.0 | 2024-08 |
| [ytu-ce-cosmos/gpqa-extended_tr](https://huggingface.co/datasets/ytu-ce-cosmos/gpqa-extended_tr) | GPQA extended in Turkish | apache-2.0 | 2025-10 |
| [bezir/IFEval_tr](https://huggingface.co/datasets/bezir/IFEval_tr) | IFEval in Turkish | apache-2.0 | 2024-08 |
| [CohereLabs/Global-MMLU](https://huggingface.co/datasets/CohereLabs/Global-MMLU) | MMLU in many languages, Turkish included | apache-2.0 | 2025-08 |
| [saidsurucu/TRLawBench](https://github.com/saidsurucu/TRLawBench) | Questions on Turkish law | - | 2026-07 |
| [alidoganerr/turkic-token-tax](https://github.com/alidoganerr/turkic-token-tax) | How many more tokens Turkish and other Turkic languages take than English, per tokenizer | MIT | 2026-12 |

## Datasets

| Name | What it is | License | Updated |
|---|---|---|---|
| [ytu-ce-cosmos/Cosmos-Turkish-Corpus-v1.0](https://huggingface.co/datasets/ytu-ce-cosmos/Cosmos-Turkish-Corpus-v1.0) | Turkish pretraining corpus | cc-by-4.0 | 2025-12 |
| [HuggingFaceFW/fineweb-2](https://huggingface.co/datasets/HuggingFaceFW/fineweb-2) | Multilingual web text; Turkish is the tur_Latn subset | odc-by | 2025-10 |
| [HPLT/HPLT2.0_cleaned](https://huggingface.co/datasets/HPLT/HPLT2.0_cleaned) | Multilingual web text with a Turkish subset | cc0-1.0 | 2026-06 |
| [vngrs-ai/vngrs-web-corpus](https://huggingface.co/datasets/vngrs-ai/vngrs-web-corpus) | Turkish web corpus | cc-by-nc-sa-4.0 | 2024-04 |
| [turkish-nlp-suite/InstrucTurca](https://huggingface.co/datasets/turkish-nlp-suite/InstrucTurca) | Turkish instruction data | cc-by-sa-4.0 | 2024-08 |
| [CohereLabs/aya_dataset](https://huggingface.co/datasets/CohereLabs/aya_dataset) | Human-written instructions in many languages, Turkish included | apache-2.0 | 2025-04 |
| [WiroAI/dolphin-r1-turkish](https://huggingface.co/datasets/WiroAI/dolphin-r1-turkish) | Reasoning traces in Turkish | apache-2.0 | 2025-03 |
| [alibayram/diyalog-dataset](https://huggingface.co/datasets/alibayram/diyalog-dataset) | Synthetic multi-turn conversations in Turkish | apache-2.0 | 2026-02 |
| [Metin/WikiRAG-TR](https://huggingface.co/datasets/Metin/WikiRAG-TR) | Questions over Turkish Wikipedia, for RAG | apache-2.0 | 2024-08 |
| [boun-tabi/squad_tr](https://huggingface.co/datasets/boun-tabi/squad_tr) | SQuAD in Turkish | cc-by-nc-nd-4.0 | 2025-08 |
| [mteb/turkish-rag-eval](https://huggingface.co/datasets/mteb/turkish-rag-eval) | RAG evaluation set | cc-by-sa-4.0 | 2026-10 |

## Libraries

| Name | What it is | License | Updated |
|---|---|---|---|
| [ahmetaa/zemberek-nlp](https://github.com/ahmetaa/zemberek-nlp) | Java NLP toolkit for Turkish | see repo | 2026-12 |
| [obulat/zeyrek](https://github.com/obulat/zeyrek) | Morphological analyzer for Python, ported from Zemberek | MIT | 2026-12 |
| [vngrs-ai/vnlp](https://github.com/vngrs-ai/vnlp) | Python NLP tools from VNGRS | AGPL-3.0 | 2025-09 |
| [StarlangSoftware/TurkishMorphologicalAnalysis](https://github.com/StarlangSoftware/TurkishMorphologicalAnalysis) | Morphological analysis, with ports to several languages | GPL-3.0 | 2026-06 |
| [turkish-nlp-suite/turkish-spacy-models](https://github.com/turkish-nlp-suite/turkish-spacy-models) | spaCy pipelines for Turkish | CC-BY-SA-4.0 | 2025-11 |
| [boun-tabi-LMG/turkish-lm-tuner](https://github.com/boun-tabi-LMG/turkish-lm-tuner) | Fine-tuning and evaluation toolkit for Turkish models | MIT | 2024-11 |
| [stefan-it/turkish-bert](https://github.com/stefan-it/turkish-bert) | Turkish BERT, ELECTRA, ConvBERT and T5 models | - | 2025-03 |

## MCP servers

| Name | What it is | License | Updated |
|---|---|---|---|
| [saidsurucu/borsa-mcp](https://github.com/saidsurucu/borsa-mcp) | Stock and fund data, Borsa Istanbul included | MIT | 2026-09 |
| [saidsurucu/yoktez-mcp](https://github.com/saidsurucu/yoktez-mcp) | YÖK national thesis database | MIT | 2026-10 |
| [saidsurucu/ihale-mcp](https://github.com/saidsurucu/ihale-mcp) | Government tenders | MIT | 2026-09 |
| [saidsurucu/yokatlas-mcp](https://github.com/saidsurucu/yokatlas-mcp) | YÖK Atlas university program data | MIT | 2026-07 |
| [saidsurucu/literatur-mcp](https://github.com/saidsurucu/literatur-mcp) | Journal articles from DergiPark | MIT | 2026-04 |
| [saidsurucu/yargi-mcp](https://github.com/saidsurucu/yargi-mcp) | Turkish legal databases | - | 2026-10 |
| [alidoganerr/myk-mcp](https://github.com/alidoganerr/myk-mcp) | MYK national occupational standards and qualifications | MIT | 2026-12 |

## Skills and writing

| Name | What it is | License | Updated |
|---|---|---|---|
| [yucezerey/turkish-anti-ai-skill](https://github.com/yucezerey/turkish-anti-ai-skill) | Finds AI patterns, translationese and spelling errors in Turkish text | MIT | 2026-11 |
| [bushrabeg/turkce-humanizer](https://github.com/bushrabeg/turkce-humanizer) | Claude skill that removes AI patterns from Turkish text | MIT | 2026-08 |
| [oguzhankayan/turkish-native](https://github.com/oguzhankayan/turkish-native) | Skill for natural Turkish without translationese | MIT | 2026-12 |
| [saidsurucu/turkce-imla-skill](https://github.com/saidsurucu/turkce-imla-skill) | Spelling and grammar check | MIT | 2026-03 |
| [saidsurucu/dergipark-skill](https://github.com/saidsurucu/dergipark-skill) | Search DergiPark | MIT | 2026-07 |
| [saidsurucu/trdizin-skill](https://github.com/saidsurucu/trdizin-skill) | Search TR Dizin | MIT | 2026-06 |
| [komunite/kalfa](https://github.com/komunite/kalfa) | Claude Code agents and skills in Turkish | MIT | 2026-04 |
| [alidoganerr/yapay-zeka-turkcesi](https://github.com/alidoganerr/yapay-zeka-turkcesi) | Guide to AI patterns in Turkish writing, with examples | CC-BY-4.0 | 2026-11 |
| [alidoganerr/tells](https://github.com/alidoganerr/tells) | CLI that flags AI writing patterns in English and Turkish | MIT | 2026-12 |

## Papers

| Title | Date |
|---|---|
| [Resources for Turkish Natural Language Processing: A critical survey](https://arxiv.org/abs/2204.05042) | 2022-04 |
| [Introducing cosmosGPT: Monolingual Training for Turkish Language Models](https://arxiv.org/abs/2404.17336) | 2024-04 |
| [TurkishMMLU: Measuring Massive Multitask Language Understanding in Turkish](https://arxiv.org/abs/2407.12402) | 2024-07 |
| [Evaluating the Quality of Benchmark Datasets for Low-Resource Languages: A Case Study on Turkish](https://arxiv.org/abs/2504.09714) | 2025-04 |
| [Tokens with Meaning: A Hybrid Tokenization Approach for Turkish](https://arxiv.org/abs/2508.14292) | 2025-08 |
| [Cetvel: A Unified Benchmark for Evaluating Language Understanding, Generation and Cultural Capacity of LLMs for Turkish](https://arxiv.org/abs/2508.16431) | 2025-08 |
| [TurkBench: A Benchmark for Evaluating Turkish Large Language Models](https://arxiv.org/abs/2601.07020) | 2026-01 |
| [Mecellem Models: Turkish Models Trained from Scratch and Continually Pre-trained for the Legal Domain](https://arxiv.org/abs/2601.16018) | 2026-01 |
| [Morpheus: A Morphology-Aware Neural Tokenizer and Word Embedder for Turkish](https://arxiv.org/abs/2606.18717) | 2026-06 |
| [MoganBert-TR: A Turkish Encoder Foundation Model Trained from Scratch with a CLM-to-MLM Curriculum](https://arxiv.org/abs/2608.25768) | 2026-08 |
| [Comparing Chunking and Embedding Strategies for Turkish RAG Systems](https://arxiv.org/abs/2608.26192) | 2026-08 |
| [Turkish MMLU Pro: Traceable Option Augmentation and Its Validity Limits in Turkish Multiple-Choice Evaluation](https://arxiv.org/abs/2609.15467) | 2026-09 |

## Other lists

| Name | What it is | License | Updated |
|---|---|---|---|
| [kesimeg/awesome-turkish-language-models](https://github.com/kesimeg/awesome-turkish-language-models) | Larger list of Turkish models, datasets and papers | - | 2026-11 |
| [bilalabic/awesome-turkish-datasets](https://github.com/bilalabic/awesome-turkish-datasets) | Turkish datasets | CC-BY-4.0 | 2026-12 |
| [atasoglu/awesome-turkish-vlm](https://github.com/atasoglu/awesome-turkish-vlm) | Turkish vision-language models | MIT | 2025-07 |
| [eruo005-dev/awesome-turkish-mcp](https://github.com/eruo005-dev/awesome-turkish-mcp) | Turkish MCP servers | see repo | 2026-06 |

<!-- list:end -->

## Adding something

Add a line to `entries.json` with the link and a short description, run `python3 update.py`, and open a pull request with both files. Standard library only, Python 3.9+. Set `GITHUB_TOKEN` if you hit the GitHub rate limit.

What goes in: things you can download or use today, with Turkish support stated on the page. Multilingual projects are fine when Turkish is clearly one of their languages. Old machine-translated sets usually stay out.

`python3 update.py --check` only reports dead or archived links; CI runs it every week.

The list is released under [CC0](LICENSE).
