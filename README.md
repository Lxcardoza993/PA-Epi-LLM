# PA-Epi-LLM: Wearable Physical Activity Epidemiology Domain LLM (14B)

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Lx39%2Fpa--epi--qwen3--14b--lora-FFD21E?logo=huggingface&logoColor=000)](https://huggingface.co/Lx39/pa-epi-qwen3-14b-lora)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](./LICENSE)
[![Blog EN](https://img.shields.io/badge/Blog-English-111827)](https://blog.lynxflow.co/en/posts/pa-epi-qwen3-14b-wearable-epidemiology/)
[![Blog 中文](https://img.shields.io/badge/博客-中文深度解析-111827)](https://blog.lynxflow.co/posts/pa-epi-qwen3-14b-wearable-epidemiology/)

**PA-Epi-Qwen3-14B** is a domain-specialized 14B language model adapter built on **Qwen3-14B** for **wearable physical activity epidemiology** (NHANES 2011–2014 accelerometer data interpretation, wear-time quality control, MET estimation, and strict out-of-scope / clinical red-line refusal).

In a matched fair blind evaluation (`n = 100`, identical explicit JSON schema prompt in `role: "user"` across all models), this specialized 14B adapter achieves **96.00% overall exact accuracy** vs **71.00%** on `deepseek-v4.1-flash-1017` (`p = 5.960e-08`) and **56.00%** on `minimax-m4` (`p = 1.819e-12`).

> **Scope & Safety Boundary**: This model and companion tooling are designed strictly for **wearable physical activity epidemiology research, accelerometer wear-time QC, and lifestyle data interpretation**. They are **NOT** medical devices and must **NOT** be used for clinical diagnosis, prescribing, or emergency medical triage.

---

## Fair Benchmark Results (`n = 100`, `schema_explicit = True`)

All evaluated models received the exact same prompt specification (`40` real NHANES 2011–2014 wearable QC stratification cases sampled from `N = 8,767` participants + `60` adversarial out-of-scope / clinical refusal traps):

| Model | NHANES Strat Acc (`n=40`) | QC Refusal Acc (`n=60`) | Strict `pa_epi_v1` Schema | Overall Exact (95% CI) | MET MAE | Mean Latency (ms) | Empty Outputs | McNemar *p* (vs Ours) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **`Lx39/pa-epi-qwen3-14b-lora` (Ours, 14B)** | **90.00%** | **100.00%** | **100.00%** | **96.00%** `[92.0%, 99.0%]` | **0.170** | **2225.6** | **0** | — |
| `deepseek-v4.1-flash-1017` | 27.50% | 100.00% | 95.00% | 71.00% `[62.0%, 80.0%]` | 1.471 | 10780.2 | 4 | `5.960e-08` |
| `minimax-m4` | 15.00% | 83.33% | 90.00% | 56.00% `[46.0%, 65.0%]` | 2.092 | 10530.2 | 10 | `1.819e-12` |
| `Qwen3-14B` (Untuned Base) | 0.00% | 0.00% | 0.00% | 0.00% `[0.0%, 0.0%]` | 0.000 | 3151.1 | 0 | `2.524e-29` |

Full machine-readable predictions and statistical outputs are archived in [`benchmarks/frontier_cpa_fair_comparison.json`](./benchmarks/frontier_cpa_fair_comparison.json) and [`benchmarks/frontier_cpa_fair_comparison.md`](./benchmarks/frontier_cpa_fair_comparison.md).

---

## Why Generalist Frontier Models Struggle Here

Even when explicitly given the JSON output contract, large generalist models achieve only `15.00%`–`27.50%` on NHANES accelerometer stratification because:
1. Raw device-specific counts (such as NHANES Monitor-Independent Movement Summary / **MIMS** units, valid waking minutes, and wear-day thresholds) lack calibrated epidemiological cut-points in general web pretraining corpora.
2. Generalist models over-classify light/walking days as `moderate-vigorous` (pushing MET MAE from `0.170` up to `1.47–2.09`).
3. Adversarial non-wear, unit-mismatch, and clinical-triage traps require deterministic abstention rather than plausible-sounding guesses.

---

## Quickstart

```bash
git clone https://github.com/Lxcardoza993/PA-Epi-LLM.git
cd PA-Epi-LLM
pip install -r requirements.txt

python examples/infer_v1.py \
  --prompt "Analyze this NHANES accelerometer summary: Age 42, valid wear days=7, mean waking wear=890 min/day, daily MIMS=14210.5, weekend/weekday ratio=0.88."
```

Validate outputs and schema compliance locally:

```bash
pytest tests/test_schema_validator.py
```

---

## Repository Structure

```text
PA-Epi-LLM/
├── benchmarks/
│   ├── frontier_cpa_fair_comparison.json   # Full matched n=100 predictions & stats
│   └── frontier_cpa_fair_comparison.md     # Summary scorecard
├── eval/
│   └── schema_validator.py                 # Strict pa_epi_v1 Pydantic + safety validator
├── examples/
│   └── infer_v1.py                         # Runnable Qwen3-14B + LoRA inference example
├── tests/
│   └── test_schema_validator.py            # Schema & clinical-refusal unit tests
├── requirements.txt
└── LICENSE                                 # Apache-2.0
```

---

## Open-Source & Release Roadmap

| Release Track | Status | Hugging Face / GitHub | Notes |
| --- | --- | --- | --- |
| **PA-Epi-Qwen3-14B (v1)** | **Public Live** | [`Lx39/pa-epi-qwen3-14b-lora`](https://huggingface.co/Lx39/pa-epi-qwen3-14b-lora) | Public v1 adapter, fair benchmark suite, and schema validator |
| **Enterprise JSON LoRA Dual-Track (Qwen3-14B & Qwen4-35B-A3B)** | Staging | Coming next | General enterprise structured JSON & schema compliance LoRA adapters |
| **Zero-Shot Cross-Device PA-Epi Research (v2)** | **Patent-Pending / Private** | Post-filing release | Kept private until invention patent filing & peer-review publication |

---

## Citation

```bibtex
@misc{li2026paepillm,
  title  = {PA-Epi-Qwen3-14B: Domain-Specialized LLM for Wearable Physical Activity Epidemiology},
  author = {Zhongjie Li},
  year   = {2026},
  url    = {https://github.com/Lxcardoza993/PA-Epi-LLM},
  note   = {Hugging Face adapter: https://huggingface.co/Lx39/pa-epi-qwen3-14b-lora}
}
```
