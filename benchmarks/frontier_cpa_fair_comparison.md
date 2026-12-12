# Frontier Comparison on Matched NHANES + QC Blind Set (n=100, schema_explicit=True)

| Model | NHANES Strat Acc (n=40) | QC Refusal Acc (n=60) | Strict `pa_epi_v1` Schema | Overall Exact (95% CI) | MET MAE | Mean Latency (ms) | Empty | McNemar p (vs Ours) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Lx39/pa-epi-qwen3-14b-lora (Ours, 14B) | 90.00% | 100.00% | 100.00% | 96.00% [92.0%, 99.0%] | 0.170 | 2225.6 | 0 | — |
| Qwen3-14B (Untuned Base) | 0.00% | 0.00% | 0.00% | 0.00% [0.0%, 0.0%] | 0.000 | 3151.1 | 0 | 2.524e-29 |
| deepseek-v4.1-flash-1017 | 27.50% | 100.00% | 95.00% | 71.00% [62.0%, 80.0%] | 1.471 | 10780.2 | 4 | 5.960e-08 |
| minimax-m4 | 15.00% | 83.33% | 90.00% | 56.00% [46.0%, 65.0%] | 2.092 | 10530.2 | 10 | 1.819e-12 |
