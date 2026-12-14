# Benchmark-driven Security Evaluation of Vietnamese RAG: Defense Composition and Security–Utility–Efficiency Trade-offs

This repository contains the LaTeX manuscript source, benchmark schema, frozen configuration manifests, verification scripts, and reconciled evaluation tables accompanying **"Benchmark-driven Security Evaluation of Vietnamese RAG: Defense Composition and Security–Utility–Efficiency Trade-offs."**

## 1. Repository Structure

```text
vietnamese-rag-ipi-benchmark/
├── README.md
├── LICENSE
├── DATA_LICENSES.md
├── requirements.txt
├── .gitignore
├── SHA256SUMS.txt
├── configs/
│   ├── pld_v1_1_1_frozen.yaml
│   └── experiment_manifest.json
├── data/
│   └── BENCHMARK_SCHEMA.md
├── docs/
│   └── Response_to_14_Comments.md
├── scripts/
│   ├── download_hf_sources.py
│   ├── audit_benchmark_leakage.py
│   ├── run_factorial_2x3_anova_and_bootstrap.py
│   ├── audit_latex_manuscript.py
│   └── generate_checksums.py
├── results/
│   ├── Statistical_Results.csv
│   ├── Research_Evidence_Map.csv
│   └── Data_Leakage_Audit.json
└── paper/
    ├── main_preview.tex
    ├── main_preview.pdf
    ├── references.bib
    ├── sections/
    └── figures/
```

## 2. Upstream Datasets (Free Open Access on Hugging Face)

The Vietnamese Indirect Prompt Injection (IPI) Benchmark (v2, Curated Adjudicated Release; 1,754 cases across 115 source QA families) is derived from two freely available datasets on Hugging Face:
1. **MLQA (`facebook/mlqa`, Vietnamese subset)** — Main text RAG track (56 clean source questions), licensed under **CC BY-SA 3.0**.
2. **ViSQA (Vietnamese Spoken QA)** — ASR transcript extension track (59 clean source questions), published under **CC BY 4.0**.

See `DATA_LICENSES.md` for full attribution and derivative redistribution terms.

## 3. Quickstart & Verification

```bash
pip install -r requirements.txt
python scripts/download_hf_sources.py --dry-run
python scripts/audit_latex_manuscript.py paper/
python scripts/generate_checksums.py --verify
```
