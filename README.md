# Awesome AI Document Processing [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> AI models and classic tools for document processing, with benchmarks and datasets for getting answers out of documents: converting formats, indexing for search, finding the passage, extracting fields, answering questions, making yes/no decisions — and knowing when the answer is not in the document.

The list is organised **by task, not by model type**. For each task it puts large LLMs, small specialised models and classic tools side by side on the same metrics, so you can see for yourself where a smaller model is enough and where it is not.

Scope starts where text already exists. For OCR (scans and photos to text) see awesome-ocr under Related lists.

There is no "best" here. Each table gives the metrics that matter for the task — quality on public benchmarks, cost, limits — and you pick what fits your documents, languages, hardware and budget. Rows are sorted alphabetically; stars and downloads show adoption, not quality. Every number names its source, linked where it first appears; a dash means no public number yet.

Stars and downloads are a snapshot of 2026-12-28.

**Approach** column: `LLM` — general generative model behind the tool; `small LM` — generative model up to a few billion parameters; `encoder` — BERT-class model, runs on CPU; `rules` — no learned model.

## Contents

- [Document parsing and conversion (PDF to Markdown)](#document-parsing-and-conversion-pdf-to-markdown)
- [Indexing documents for search and RAG](#indexing-documents-for-search-and-rag)
- [Finding the relevant passage](#finding-the-relevant-passage)
- [Document extraction: fields and entities](#document-extraction-fields-and-entities)
- [Document question answering](#document-question-answering)
- [Yes/no decisions and classification](#yesno-decisions-and-classification)
- [Benchmarks](#benchmarks)
- [Datasets](#datasets)
- [Related lists](#related-lists)

## Document parsing and conversion (PDF to Markdown)

PDF and office files to Markdown or JSON that keeps the document structure.

**What to compare:** quality on OmniDocBench (text, tables, formulas, reading order) and olmOCR-Bench (both in Benchmarks below); pages per second on CPU and GPU; input formats; whether output keeps page coordinates (needed to point an answer back to its place); whether you need scans at all.

| Tool                                                                                                  | What it does                                                                                                                                                                  | License             | Popularity |
| ----------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------- | ---------- |
| [Camelot](https://github.com/camelot-dev/camelot)                                                     | Tables from text-based PDFs                                                                                                                                                   | MIT                 | 4k ★       |
| [deepdoctection](https://github.com/deepdoctection/deepdoctection)                                    | Pipelines for layout analysis and extraction                                                                                                                                  | Apache-2.0          | 3k ★       |
| [Docling](https://github.com/docling-project/docling)                                                 | Many formats to a unified document model, export to Markdown/JSON                                                                                                             | MIT                 | 73k ★      |
| [Granite Docling V2](https://huggingface.co/ibm-granite/granite-docling-v2-2b)                        | Page image to DocLang (element type, box, reading order), exported to Markdown, HTML or JSON; 2B and [500M](https://huggingface.co/ibm-granite/granite-docling-v2-500m)       | Apache-2.0          | 76k ↓/mo   |
| [GROBID](https://github.com/grobidOrg/grobid)                                                         | Scholarly PDFs to TEI XML: header, references, body                                                                                                                           | Apache-2.0          | 5k ★       |
| [LiteParse](https://github.com/run-llama/liteparse)                                                   | Local PDF and office parser to text, JSON or Markdown with bounding boxes; CPU OCR and layout with OCRia-nano                                                                 | Apache-2.0 ¹        | 14k ★      |
| [Marker](https://github.com/datalab-to/marker)                                                        | PDF to Markdown and JSON                                                                                                                                                      | Apache-2.0 ¹        | 41k ★      |
| [MarkItDown](https://github.com/microsoft/markitdown)                                                 | Office files, PDF, HTML and more to Markdown                                                                                                                                  | MIT                 | 205k ★     |
| [MinerU](https://github.com/opendatalab/MinerU)                                                       | PDF and office files to Markdown/JSON, layout, tables, formulas                                                                                                               | custom              | 88k ★      |
| [MiniCPM-OCR](https://huggingface.co/openbmb/MiniCPM-OCR-1.0)                                         | PDF and page images to Markdown/JSON in reading order: tables, formulas, charts, seals; a [second model](https://github.com/OpenBMB/MiniCPM-OCR) scores OCR output for review | Apache-2.0          | 532k ↓/mo  |
| [OCRia-1](https://huggingface.co/llamaindex/OCRia-1)                                                  | Page image to Markdown; complex tables and charts to HTML tables, keeps formatting marks                                                                                      | modified OpenRAIL-M | 266k ↓/mo  |
| [OpenDataLoader PDF](https://github.com/opendataloader-project/opendataloader-pdf)                    | PDF parser for AI-ready data                                                                                                                                                  | Apache-2.0          | 31k ★      |
| [Open Parse](https://github.com/Filimoa/open-parse)                                                   | Layout-aware parsing                                                                                                                                                          | MIT                 | 3k ★       |
| [OvisOCR3](https://huggingface.co/ATH-MaaS/OvisOCR3)                                                  | Page image to Markdown or JSON with boxes; joins tables that run across pages; also extracts key fields                                                                       | Apache-2.0          | 172k ↓/mo  |
| [PaddleOCR-VL](https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8)                                  | Layout model plus 0.9B reader: PDF and images to Markdown/JSON, tables, formulas, charts, seals                                                                               | Apache-2.0          | 127k ↓/mo  |
| [pdfplumber](https://github.com/jsvine/pdfplumber)                                                    | Characters, lines, boxes and tables of a PDF page                                                                                                                             | MIT                 | 11k ★      |
| [PyMuPDF](https://github.com/pymupdf/PyMuPDF) / [PyMuPDF4LLM](https://github.com/pymupdf/pymupdf4llm) | Fast low-level PDF access; Markdown output                                                                                                                                    | AGPL-3.0            | 11k ★      |
| [ReadAnyDoc](https://github.com/arpitpatel25/ReadAnyDoc)                                              | PDF, scans, images and office files to Markdown/JSON with page coordinates; local layout detection and OCR, then a vision model (Claude by default, on your own key) reads the page | Apache-2.0          | 29 ★       |
| [Unstructured](https://github.com/Unstructured-IO/unstructured)                                       | Partitioning of many file types into typed elements                                                                                                                           | Apache-2.0          | 16k ★      |

¹ Model weights may carry a separate license — check before commercial use.

## Indexing documents for search and RAG

How a document becomes searchable: pieces, vectors, terms, annotations, an index. Most of this is done by encoders and classic search; LLMs come in for enrichment.

**What to compare:** retrieval quality in your language (MTEB/MMTEB Retrieval nDCG@10, [BEIR](https://github.com/beir-cellar/beir); [ViDoRe](https://huggingface.co/vidore) for page images); maximum input length; storage per million chunks (dimensions × bytes, much more for multi-vector); latency on CPU; cost of building the index (LLM calls for graphs and summaries); whether new documents can be added without a rebuild; hybrid search and filters in the engine.

### Chunking

| Tool                                          | Approach        | What it does                                 | License | Popularity |
| --------------------------------------------- | --------------- | -------------------------------------------- | ------- | ---------- |
| [Chonkie](https://github.com/feyninc/chonkie) | rules / encoder | Token, sentence, semantic and other chunkers | MIT     | 5k ★       |

### Dense embeddings

| Model / tool                                                                      | Approach | Notes                                                                              | License      | Popularity |
| --------------------------------------------------------------------------------- | -------- | ---------------------------------------------------------------------------------- | ------------ | ---------- |
| [bge-m3](https://huggingface.co/BAAI/bge-m3)                                      | encoder  | Multilingual; dense, sparse and multi-vector output from one model                 | MIT          | 26.3M ↓/mo |
| [FlagEmbedding](https://github.com/FlagOpen/FlagEmbedding)                        | encoder  | BGE models, training and inference                                                 | MIT          | 12k ★      |
| [jina-embeddings-v3](https://huggingface.co/jinaai/jina-embeddings-v3)            | encoder  | Task-specific adapters                                                             | CC BY-NC 4.0 | 891k ↓/mo  |
| [MTEB](https://github.com/embeddings-benchmark/mteb)                              | —        | Benchmark and leaderboard for embedders                                            | Apache-2.0   | 4k ★       |
| [multilingual-e5-large](https://huggingface.co/intfloat/multilingual-e5-large)    | encoder  | Multilingual                                                                       | MIT          | 7.4M ↓/mo  |
| [Nemotron-3.5-Embed-1B](https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16) | small LM | Queries in text, documents as text, page images or both; 34 languages, 32k context | OpenMDW-1.1  | 67k ↓/mo   |
| [Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B)          | small LM | Embeddings from a decoder model, long context                                      | Apache-2.0   | 4.3M ↓/mo  |
| [Sentence Transformers](https://github.com/huggingface/sentence-transformers)     | encoder  | Library to run and train embedders and rerankers                                   | Apache-2.0   | 19k ★      |

### Lexical and sparse

| Tool / model                                          | Approach | Notes                                                                | License         | Popularity |
| ----------------------------------------------------- | -------- | -------------------------------------------------------------------- | --------------- | ---------- |
| [bm25s](https://github.com/xhluca/bm25s)              | rules    | Fast BM25 in Python                                                  | MIT             | 2k ★       |
| [mSlideOn](https://huggingface.co/lightonai/mSlideOn) | encoder  | Multilingual learned sparse vectors (9 languages + code), 8k context | Apache-2.0      | 0.6k ↓/mo  |
| [rank_bm25](https://github.com/dorianbrown/rank_bm25) | rules    | BM25 variants in Python                                              | Apache-2.0      | 1k ★       |
| [SPLADE v3](https://huggingface.co/naver/splade-v3)   | encoder  | Learned sparse vectors, works with an inverted index                 | CC BY-NC-SA 4.0 | 83k ↓/mo   |

### Late interaction (multi-vector)

| Tool / model                                                                                                             | Approach       | Notes                                                                    | License    | Popularity       |
| ------------------------------------------------------------------------------------------------------------------------ | -------------- | ------------------------------------------------------------------------ | ---------- | ---------------- |
| [ColBERT](https://github.com/stanford-futuredata/ColBERT) / [colbertv2.0](https://huggingface.co/colbert-ir/colbertv2.0) | encoder        | A vector per token, matched at query time                                | MIT        | 4k ★ / 1.1M ↓/mo |
| [ColPali](https://github.com/illuin-tech/colpali)                                                                        | vision encoder | Late interaction over page images, no conversion step                    | MIT        | 3k ★             |
| [granite-embedding-748m-vision-r2](https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2)                  | vision encoder | Text and page images; single vector or 128-d multi-vector from one model | Apache-2.0 | 2.5k ↓/mo        |
| [pplx-embed-v2-late-0.6b](https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b)                                  | small LM       | Text, images and page images; shares an index space with the 9B model    | MIT        | 1.6k ↓/mo        |
| [PyLate](https://github.com/lightonai/pylate)                                                                            | encoder        | Training and retrieval with late-interaction models                      | MIT        | 0.9k ★           |

### Annotation, summaries and graphs

Adding structure on top of the text: entities, relations, summaries of sections, a tree or graph to search over.

| Tool                                              | Approach | What it builds                                | License    | Popularity |
| ------------------------------------------------- | -------- | --------------------------------------------- | ---------- | ---------- |
| GLiNER (see Document extraction)                  | encoder  | Entity tags as metadata for filtering         | Apache-2.0 | 4k ★       |
| [GraphRAG](https://github.com/microsoft/graphrag) | LLM      | Entity graph and community summaries          | MIT        | 38k ★      |
| [LightRAG](https://github.com/HKUDS/LightRAG)     | LLM      | Lighter graph index with dual-level retrieval | MIT        | 41k ★      |
| [RAPTOR](https://github.com/parthsarthi03/raptor) | LLM      | Tree of recursive summaries                   | MIT        | 2k ★       |

### Indexes and search engines

| Tool                                                           | Kind                      | License      | ★   |
| -------------------------------------------------------------- | ------------------------- | ------------ | --- |
| [Chroma](https://github.com/chroma-core/chroma)                | embedded vector store     | Apache-2.0   | 30k |
| [Elasticsearch](https://github.com/elastic/elasticsearch)      | full-text + vector engine | mixed ²      | 80k |
| [FAISS](https://github.com/facebookresearch/faiss)             | vector index library      | MIT          | 42k |
| [LanceDB](https://github.com/lancedb/lancedb)                  | embedded multimodal store | Apache-2.0   | 12k |
| [Milvus](https://github.com/milvus-io/milvus)                  | vector database           | Apache-2.0   | 47k |
| [OpenSearch](https://github.com/opensearch-project/OpenSearch) | full-text + vector engine | Apache-2.0   | 14k |
| [pgvector](https://github.com/pgvector/pgvector)               | vectors in PostgreSQL     | PostgreSQL   | 24k |
| [Qdrant](https://github.com/qdrant/qdrant)                     | vector database           | Apache-2.0   | 36k |
| [Tantivy](https://github.com/quickwit-oss/tantivy)             | full-text library (Rust)  | MIT          | 17k |
| [Vespa](https://github.com/vespa-engine/vespa)                 | search and ranking engine | Apache-2.0   | 7k  |
| [Weaviate](https://github.com/weaviate/weaviate)               | vector database           | BSD-3-Clause | 17k |

² Elasticsearch is offered under several licenses (AGPL among them) — check the repository.

## Finding the relevant passage

Reranking and retrieval pipelines on top of an index.

**What to compare:** reranking nDCG@10 on BEIR (MIRACL for many languages); latency per query × 100 candidates; maximum pair length.

| Tool / model                                                                        | Approach | What it does                                                            | License     | Popularity |
| ----------------------------------------------------------------------------------- | -------- | ----------------------------------------------------------------------- | ----------- | ---------- |
| [bge-reranker-v2-m3](https://huggingface.co/BAAI/bge-reranker-v2-m3)                | encoder  | Multilingual cross-encoder reranker                                     | Apache-2.0  | 12.7M ↓/mo |
| [Haystack](https://github.com/deepset-ai/haystack)                                  | any      | Pipelines mixing retrievers, readers and LLMs                           | Apache-2.0  | 27k ★      |
| [Nemotron-3.5-Rerank-1B](https://huggingface.co/nvidia/Nemotron-3.5-Rerank-1B-BF16) | small LM | Cross-encoder reranker for text and page-image candidates, 34 languages | OpenMDW-1.1 | 35k ↓/mo   |
| [RAGatouille](https://github.com/AnswerDotAI/RAGatouille)                           | encoder  | ColBERT retrieval and reranking made simple                             | Apache-2.0  | 4k ★       |
| [RAGFlow](https://github.com/infiniflow/ragflow)                                    | LLM      | RAG engine with its own document conversion                             | Apache-2.0  | 96k ★      |
| [txtai](https://github.com/neuml/txtai)                                             | any      | Semantic search and pipelines in one package                            | Apache-2.0  | 14k ★      |

## Document extraction: fields and entities

Values and records out of text, ideally with a pointer back to the source.

**What to compare:** field-level F1 or exact match on data like yours; share of values that do not occur in the text; share of outputs that match the schema; whether each value points to its span; cost per 1,000 documents; nested schemas.

| Tool / model                                                                                                            | Approach             | What it does                                                                                                       | Points to source                      | License             | Popularity |
| ----------------------------------------------------------------------------------------------------------------------- | -------------------- | ------------------------------------------------------------------------------------------------------------------ | ------------------------------------- | ------------------- | ---------- |
| [BAML](https://github.com/BoundaryML/baml)                                                                              | LLM                  | Language for typed LLM functions                                                                                   | no                                    | Apache-2.0          | 10k ★      |
| [Clairic](https://huggingface.co/Cloudflare/clairic) / [Clairic-flash](https://huggingface.co/Cloudflare/clairic-flash) | LLM                  | Typed fields from text, images and PDFs; also computes, estimates and forecasts values; null probability per field | yes (character spans)                 | Apache-2.0          | 4.2k ↓/mo  |
| [GLiNER](https://github.com/urchade/GLiNER)                                                                             | encoder              | Named entities of any type given by name                                                                           | yes (spans)                           | Apache-2.0          | 4k ★       |
| [GLiNER2](https://github.com/fastino-ai/GLiNER2)                                                                        | encoder              | Entities, classification and structured fields in one schema                                                       | yes (spans)                           | Apache-2.0          | 3k ★       |
| [Instructor](https://github.com/567-labs/instructor)                                                                    | LLM                  | Pydantic-typed outputs from LLM APIs                                                                               | no                                    | MIT                 | 14k ★      |
| [LangExtract](https://github.com/google/langextract)                                                                    | LLM                  | Schema-driven extraction                                                                                           | yes                                   | Apache-2.0          | 40k ★      |
| [lift](https://huggingface.co/datalab-to/lift)                                                                          | LLM                  | JSON from PDFs and page images to any JSON schema, constrained decoding                                            | no (citations only in the hosted API) | modified OpenRAIL-M | 1.5k ↓/mo  |
| [NuExtract3](https://huggingface.co/numind/NuExtract3)                                                                  | small LM             | Template-based extraction to JSON from text or page images; also page to Markdown                                  | no                                    | Apache-2.0          | 19k ↓/mo   |
| [Outlines](https://github.com/dottxt-ai/outlines)                                                                       | LLM                  | Constrained generation to a schema                                                                                 | no                                    | Apache-2.0          | 16k ★      |
| [spaCy](https://github.com/explosion/spaCy)                                                                             | rules / small models | Pipelines, entity rules, matchers                                                                                  | yes (spans)                           | MIT                 | 34k ★      |

## Document question answering

**What to compare:** EM/F1 on answerable and on unanswerable questions **separately** (SQuAD 2.0 reports both); maximum document length; whether the answer cites its place; whether the refusal threshold can be tuned (a score you can threshold, not only a prompt); cost per 1,000 questions.

| Tool / model                                                                      | Approach   | Answer form                                                             | Says "not in the document"                                                               | License                | Popularity |
| --------------------------------------------------------------------------------- | ---------- | ----------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- | ---------------------- | ---------- |
| [deberta-v3-large-squad2](https://huggingface.co/deepset/deberta-v3-large-squad2) | encoder    | span of the text                                                        | yes, no-answer score with a threshold (SQuAD 2.0 dev: NoAns EM 90.8)                     | CC BY 4.0              | 6.3k ↓/mo  |
| [Inola Resolver](https://inola.ai/docs/models/resolver/)                          | hosted API | verbatim spans of the text with character offsets and confidence scores | yes, a probability per question that you can threshold                                   | proprietary, free plan | —          |
| [Kotaemon](https://github.com/Cinnamon/kotaemon)                                  | LLM        | chat over documents with citations                                      | by prompt only ("if you don't know, say so")                                             | Apache-2.0             | 26k ★      |
| [OCC-RAG-2B](https://huggingface.co/occ-ai/OCC-RAG-2B)                            | small LM   | JSON: short answer, full answer, ids of the supporting passages         | yes, an `UNANSWERABLE` status field; no score                                            | Apache-2.0             | 0.9k ↓/mo  |
| [PaperQA](https://github.com/Future-House/paper-qa)                               | LLM        | text with citations, scientific papers                                  | by prompt; a sentinel phrase marks the answer as unsuccessful                            | Apache-2.0             | 10k ★      |
| [roberta-base-squad2](https://huggingface.co/deepset/roberta-base-squad2)         | encoder    | span of the text                                                        | yes, no-answer score with a threshold (SQuAD 2.0 dev: NoAns EM 81.8)                     | CC BY 4.0              | 246k ↓/mo  |
| [Turion Extract alpha](https://huggingface.co/turion-ai/turion-extract-alpha)     | LLM        | span of the text with character offsets, or a typed value, per question | yes, a `p_null` per question that you can threshold (null precision 91.4%, recall 94.1%) | Apache-2.0             | <0.1k ↓/mo |

## Yes/no decisions and classification

Does the document say X? Which of these categories applies? Zero-shot unless noted.

**What to compare:** accuracy or AUC on a set with a "not mentioned" class (ContractNLI); calibration — whether probabilities can be thresholded; an explicit "don't know" output; labels per pass; cost when you ask many questions about one document (is the document read once or once per question).

| Tool / model                                                                                         | Approach   | What it does                                                                                                                                                                                                | License                       | Popularity |
| ---------------------------------------------------------------------------------------------------- | ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------- | ---------- |
| [aplomb-1](https://huggingface.co/empiriolabsai/aplomb-1)                                            | small LM   | Up to 128 questions about one input in one request. Each answer is a probability, plus the probability that the input does not contain what the question needs. Calibrated (Brier 0.065 on typed decisions) | EmpirioLabs Model License 1.0 | 0.2k ↓/mo  |
| [Bitsy-3.3B](https://huggingface.co/chowderai/Bitsy-3.3B)                                            | small LM   | Document + statement in, probabilities for true / false / unknown out, in one forward pass. Documents up to 12,288 tokens                                                                                   | Apache-2.0                    | 0.3k ↓/mo  |
| [deberta-v3-large-zeroshot-v2.0](https://huggingface.co/MoritzLaurer/deberta-v3-large-zeroshot-v2.0) | encoder    | Zero-shot classification via entailment                                                                                                                                                                     | MIT                           | 205k ↓/mo  |
| [Decision 3.0 (d3)](https://huggingface.co/vllm-sr/d3)                                               | LLM        | Family from 0.6B (d3-edge) to 27B. Choice, yes/no and score questions about one input answered together, a probability for every answer, no generated text. No separate "not stated" output                 | Apache-2.0                    | 2.4k ↓/mo  |
| [GLiClass](https://github.com/Knowledgator/GLiClass)                                                 | encoder    | Zero-shot classification, many labels in one pass                                                                                                                                                           | Apache-2.0                    | 0.6k ★     |
| [Inola Decider](https://inola.ai/docs/models/decider/)                                               | hosted API | Several questions about one document in one request; each answer has a probability, plus the probability that the document does not say. The document is billed once for all questions                      | proprietary, free plan        | —          |
| [nli-deberta-v3-base](https://huggingface.co/cross-encoder/nli-deberta-v3-base)                      | encoder    | Entailment / contradiction / neutral for a claim and a text                                                                                                                                                 | Apache-2.0                    | 210k ↓/mo  |
| [QEV-2B](https://huggingface.co/ken-jo/QEV-2B)                                                       | small LM   | Questions over text and images. Calibrated option probabilities (ECE 0.018 after temperature scaling) plus an abstain signal with per-type thresholds                                                       | Apache-2.0                    | 0.1k ↓/mo  |
| [SetFit](https://github.com/huggingface/setfit)                                                      | encoder    | Few-shot classifier from a handful of examples                                                                                                                                                              | Apache-2.0                    | 3k ★       |

## Benchmarks

| Benchmark                                                               | Task                                                                            | Documents                                               | Unanswerable questions                                        | License           |
| ----------------------------------------------------------------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------- | ------------------------------------------------------------- | ----------------- |
| [ContractNLI](https://github.com/stanfordnlp/contract-nli)              | Hypothesis vs. contract                                                         | NDAs                                                    | yes, "not mentioned": 43% of test pairs (903 of 2,091)        | CC BY 4.0         |
| [CUAD](https://github.com/The-Atticus-Project/cuad)                     | Clause extraction                                                               | commercial contracts                                    | yes (clause absent)                                           | CC BY 4.0         |
| [ExtractBench](https://github.com/run-llama/ExtractBench)               | Schema-guided extraction with page and box evidence                             | 370 enterprise documents (4,869 pages), 67 types        | yes, blank fields must come back `null` (count not published) | Apache-2.0        |
| [FinanceBench](https://github.com/patronus-ai/financebench)             | QA over financial filings                                                       | SEC filings                                             | no                                                            | CC BY-NC 4.0      |
| [LongBench](https://github.com/THUDM/LongBench)                         | Long-context understanding                                                      | mixed                                                   | no                                                            | MIT               |
| [LongHisDoc](https://github.com/SCUT-DLVCLab/LongHisDoc)                | QA over full books                                                              | Chinese historical PDFs, 101 books, 85 pages on average | yes, 10% (98 of 1,012)                                        | CC BY-NC-ND 4.0   |
| [MMLongBench-Doc](https://github.com/mayubo2333/MMLongBench-Doc)        | QA over long multimodal documents                                               | long PDFs                                               | yes, 21% (223 of 1,082)                                       | Apache-2.0 (code) |
| [olmOCR-Bench](https://github.com/allenai/olmocr)                       | PDF linearization unit tests                                                    | PDF pages                                               | —                                                             | Apache-2.0        |
| [OmniDocBench](https://github.com/opendatalab/OmniDocBench)             | Parsing: text, tables, formulas, reading order                                  | mixed PDF pages                                         | —                                                             | Apache-2.0        |
| [ParseBench-2](https://huggingface.co/datasets/llamaindex/ParseBench-2) | Parsing: text, formatting, tables, charts, layout, forms; severity-aware scores | 4,317 pages from 2,645 documents                        | —                                                             | Apache-2.0        |
| [Qasper](https://allenai.org/data/qasper)                               | QA over full papers                                                             | NLP papers                                              | yes                                                           | CC BY 4.0         |
| [SQuAD 2.0](https://rajpurkar.github.io/SQuAD-explorer/)                | Extractive QA                                                                   | Wikipedia paragraphs                                    | yes, 50% of dev (5,945 of 11,873)                             | CC BY-SA 4.0      |

### Published results: small models and LLMs

Numbers come from different papers with different prompts, splits and settings. Compare rows within one source; across sources treat them as orientation, not a ranking. Model size is given as a rough proxy for cost.

| Benchmark                   | Model                        | Approach        | Size              | Setting                           | Result                           | Source                                                                            |
| --------------------------- | ---------------------------- | --------------- | ----------------- | --------------------------------- | -------------------------------- | --------------------------------------------------------------------------------- |
| SQuAD 2.0 dev               | RoBERTa-base                 | encoder         | 0.1B              | fine-tuned                        | F1 82.4, NoAns EM 83.5           | [Fischer et al. 2024](https://arxiv.org/abs/2412.12893)                           |
| SQuAD 2.0 dev               | Llama-3.1-70B-Instruct       | LLM             | 70B               | zero-shot                         | F1 73.7, NoAns EM 81.6           | Fischer et al. 2024                                                               |
| SQuAD 2.0 dev               | GPT-4 Turbo                  | LLM             | —                 | zero-shot                         | F1 59.6, NoAns EM 49.1           | Fischer et al. 2024                                                               |
| SQuAD 2.0 dev               | DeBERTa-v3-large             | encoder         | 0.4B              | fine-tuned                        | F1 90.8, NoAns EM 90.8           | model card (see Document question answering)                                      |
| ContractNLI test            | DeBERTa-v2-xlarge (Span NLI) | encoder         | 0.9B              | fine-tuned                        | accuracy 0.892                   | [Koreeda & Manning 2021](https://aclanthology.org/2021.findings-emnlp.164/)       |
| ContractNLI test            | GPT-4                        | LLM             | —                 | prompted                          | accuracy 0.87                    | [NLLP 2024](https://aclanthology.org/2024.nllp-1.11/)                             |
| ContractNLI test            | Gemma-4 26B                  | LLM             | 26B               | zero-shot, quantized              | accuracy 0.812                   | [AACL 2026](https://aclanthology.org/2026.aacl-short.57/)                         |
| ContractNLI test            | Qwen3.5-9B                   | LLM             | 9B                | fine-tuned on verdict labels only | accuracy 0.896                   | [Nayakanti et al. 2026](https://arxiv.org/abs/2610.06962)                         |
| ContractNLI test            | Qwen3.5-9B                   | LLM             | 9B                | zero-shot                         | accuracy 0.747                   | Nayakanti et al. 2026                                                             |
| ContractNLI test            | GPT-5.2                      | LLM             | —                 | zero-shot                         | accuracy 0.808                   | Nayakanti et al. 2026                                                             |
| CUAD                        | DeBERTa-xlarge               | encoder         | 0.9B              | fine-tuned, span extraction       | AUPR 47.8, P@80%R 44.0           | [Hendrycks et al. 2021](https://arxiv.org/abs/2103.06268)                         |
| CUAD-SL (23 clause types)   | DeBERTa                      | encoder         | —                 | fine-tuned                        | weighted accuracy 87.8           | [O'Connell et al. 2025](https://doi.org/10.1007/s10506-025-09484-4)               |
| CUAD-SL (23 clause types)   | GPT-4                        | LLM             | —                 | zero-shot                         | weighted accuracy 67.2           | O'Connell et al. 2025                                                             |
| Qasper test                 | LED-base                     | encoder-decoder | 0.16B             | fine-tuned, full paper            | answer F1 33.6                   | [Dasigi et al. 2021](https://huggingface.co/datasets/allenai/qasper)              |
| Qasper (ZeroSCROLLS subset) | Flan-UL2                     | LM              | 20B               | zero-shot                         | answer F1 56.9                   | [ZeroSCROLLS](https://arxiv.org/abs/2305.14196)                                   |
| Qasper (ZeroSCROLLS subset) | GPT-4                        | LLM             | —                 | zero-shot                         | answer F1 50.7 ²                 | ZeroSCROLLS                                                                       |
| MMLongBench-Doc             | GPT-4o                       | LLM (vision)    | —                 | page images                       | F1 44.9                          | [Ma et al. 2024](https://arxiv.org/abs/2407.01523)                                |
| MMLongBench-Doc             | Nemotron 3.5 Super VL        | LLM (vision)    | 120B (12B active) | page images                       | accuracy 66.6, unanswerable 64.1 | [leaderboard](https://huggingface.co/datasets/OpenIXCLab/mmlongbench-doc-results) |

² The ZeroSCROLLS authors note that GPT-4 often ignored the answer format, which F1 penalises; judged by hand it was correct more often than Flan-UL2.

Note how the split matters: on SQuAD 2.0 the gap between models is largest on the unanswerable half (NoAns EM from 1.3 to 90.8 across the models in these two sources).

## Datasets

Corpora and labelled sets for training and testing your own pipeline. Benchmarks above are not repeated here.

| Dataset                                                                                                                       | Documents                                         | Labels                                                                                  | Language | License                |
| ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------- | --------------------------------------------------------------------------------------- | -------- | ---------------------- |
| [CUAD](https://huggingface.co/datasets/theatticusproject/cuad)                                                                | 510 commercial contracts                          | 13k clause spans, 41 categories                                                         | en       | CC BY 4.0              |
| [MAUD](https://huggingface.co/datasets/theatticusproject/maud)                                                                | merger agreements                                 | deal-point questions, multiple choice                                                   | en       | CC BY 4.0              |
| [LexGLUE](https://huggingface.co/datasets/coastalcph/lex_glue)                                                                | contracts, case law, legislation                  | classification tasks (incl. LEDGAR provisions)                                          | en       | CC BY 4.0              |
| [LegalBench](https://huggingface.co/datasets/nguha/legalbench)                                                                | legal texts                                       | 160+ small tasks, many yes/no over a passage                                            | en       | CC BY 4.0 (most tasks) |
| [ALEA defined terms](https://huggingface.co/datasets/alea-institute/alea-defined-terms)                                       | 6,008 rows of SEC EDGAR contract excerpts (EX-10) | is a term defined, absent, or used without a definition; quote a definition; list terms | en       | CC BY 4.0              |
| [Kleister NDA](https://github.com/applicaai/kleister-nda) / [Kleister Charity](https://github.com/applicaai/kleister-charity) | NDAs; charity financial reports                   | key fields over long documents                                                          | en       | see repository         |
| [EDGAR-CORPUS](https://huggingface.co/datasets/eloukas/edgar-corpus)                                                          | annual reports (10-K), by section                 | none (raw corpus)                                                                       | en       | Apache-2.0             |
| [FinQA](https://huggingface.co/datasets/ibm-research/finqa)                                                                   | earnings reports, text and tables                 | numeric QA with programs                                                                | en       | CC BY 4.0              |
| [TAT-QA](https://huggingface.co/datasets/next-tat/TAT-QA)                                                                     | financial reports, text and tables                | QA over hybrid content                                                                  | en       | CC BY 4.0              |
| [NarrativeQA](https://huggingface.co/datasets/deepmind/narrativeqa)                                                           | books and scripts                                 | free-form QA over long texts                                                            | en       | Apache-2.0             |
| [peS2o](https://huggingface.co/datasets/allenai/peS2o)                                                                        | scientific papers, full text                      | none (raw corpus)                                                                       | en       | ODC-By                 |
| [Pile of Law](https://huggingface.co/datasets/pile-of-law/pile-of-law)                                                        | legal and administrative texts                    | none (raw corpus)                                                                       | en       | CC BY-NC-SA 4.0        |

Gaps worth knowing: almost all labelled document sets are English, and very few mark questions whose answer is absent (see the benchmarks table).

## Related lists

- [awesome-ocr](https://github.com/kba/awesome-ocr) - OCR software and resources.
- [awesome-document-understanding](https://github.com/tstanislawek/awesome-document-understanding) - Research on document understanding (papers, pre-LLM era).
- [Awesome-Document-Understanding](https://github.com/harrytea/Awesome-Document-Understanding) - Papers on multimodal LLMs for documents.

## Contributing

See [contributing.md](contributing.md).
