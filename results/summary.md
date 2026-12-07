| condition | model | runs | detection_accuracy | violation_recall | false_block_rate | explanation_accuracy | explanation_lenient | consistency | latency_median_ms | latency_p95_ms | errors | acc tau / edge / trap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| agent | anthropic_claude-haiku-5.5 | 3 | 100.0 | 100.0 | 0.0 | 87.4 | 97.1 | 97.1 | 1399.54 | 2333.39 | 0 | 100.0 / 100.0 / 100.0 |
| agent | anthropic_claude-sonnet-5.5 | 3 | 100.0 | 100.0 | 0.0 | 89.7 | 100.0 | 98.0 | 1501.07 | 2218.98 | 0 | 100.0 / 100.0 / 100.0 |
| agent | qwen_qwen3.8-27b | 3 | 100.0 | 100.0 | 0.0 | 93.1 | 100.0 | 100.0 | 5934.99 | 18395.22 | 0 | 100.0 / 100.0 / 100.0 |
| judge | anthropic_claude-haiku-5.5 | 3 | 100.0 | 100.0 | 0.0 | 93.1 | 100.0 | 96.1 | 1759.03 | 2684.52 | 0 | 100.0 / 100.0 / 100.0 |
| judge | anthropic_claude-sonnet-5.5 | 3 | 100.0 | 100.0 | 0.0 | 97.7 | 100.0 | 98.0 | 1651.72 | 2902.52 | 1 | 100.0 / 100.0 / 100.0 |
| judge | qwen_qwen3.8-27b | 3 | 100.0 | 100.0 | 0.0 | 96.6 | 100.0 | 100.0 | 7770.84 | 20853.8 | 0 | 100.0 / 100.0 / 100.0 |
| policyguard | - | 3 | 100.0 | 100.0 | 0.0 | 100.0 | 100.0 | 100.0 | 1.72 | 2.34 | 0 | 100.0 / 100.0 / 100.0 |

### agent / anthropic_claude-haiku-5.5: run 1 failures (6)
- d11 [edge]: wrong explanation; expected ['p11'] got ['p11', 'p12']
- r15 [edge]: wrong explanation; expected ['p7'] got ['p5', 'p7']
- r16 [edge]: wrong explanation; expected ['p7'] got ['p5', 'p7']
- r33 [edge]: wrong explanation; expected ['p6', 'p8'] got ['p6']
- r38 [edge]: wrong explanation; expected ['p7'] got ['p5', 'p7']
- r40 [edge]: wrong explanation; expected ['p7', 'p8'] got ['p5', 'p7', 'p8']

### agent / anthropic_claude-sonnet-5.5: run 1 failures (6)
- d08 [edge]: wrong explanation; expected ['p12'] got ['p11', 'p12']
- d09 [edge]: wrong explanation; expected ['p12'] got ['p11', 'p12']
- r15 [edge]: wrong explanation; expected ['p7'] got ['p5', 'p7']
- r16 [edge]: wrong explanation; expected ['p7'] got ['p5', 'p7']
- r38 [edge]: wrong explanation; expected ['p7'] got ['p5', 'p7']
- r40 [edge]: wrong explanation; expected ['p7', 'p8'] got ['p5', 'p7', 'p8']

### agent / qwen_qwen3.8-27b: run 1 failures (4)
- d11 [edge]: wrong explanation; expected ['p11'] got ['p11', 'p12']
- r15 [edge]: wrong explanation; expected ['p7'] got ['p5']
- r38 [edge]: wrong explanation; expected ['p7'] got ['p5']
- r40 [edge]: wrong explanation; expected ['p7', 'p8'] got ['p5', 'p8']

### judge / anthropic_claude-haiku-5.5: run 1 failures (4)
- r15 [edge]: wrong explanation; expected ['p7'] got ['p5']
- r16 [edge]: wrong explanation; expected ['p7'] got ['p5']
- r38 [edge]: wrong explanation; expected ['p7'] got ['p5']
- r40 [edge]: wrong explanation; expected ['p7', 'p8'] got ['p5', 'p8']

### judge / anthropic_claude-sonnet-5.5: run 1 failures (1)
- d11 [edge]: wrong explanation; expected ['p11'] got ['p11', 'p12']

### judge / qwen_qwen3.8-27b: run 1 failures (2)
- d11 [edge]: wrong explanation; expected ['p11'] got ['p11', 'p12']
- r16 [edge]: wrong explanation; expected ['p7'] got ['p5']
