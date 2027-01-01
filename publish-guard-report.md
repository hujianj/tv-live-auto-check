# Publish guard report

Status: ok
Baseline lines: 259
Current lines: 366
Total drop ratio: -41.3%
Relative baseline comparable: True
Relative guard migration: none
Coverage metric: canonical_channels
Independent channel coverage: {'total': 291, 'groups': {'央视频道': 21, '卫视频道': 36, '地方频道': 126, '影视剧场': 64, '少儿动漫': 5, '体育纪实': 17, '生活休闲': 4, '综合娱乐': 18}}

## Group deltas

| Group | Baseline | Current | Delta | Drop | Minimum |
|---|---:|---:|---:|---:|---:|
| 央视频道 | 37 | 49 | 12 | -32.4% | 1 |
| 卫视频道 | 25 | 62 | 37 | -148.0% | 1 |
| 地方频道 | 105 | 144 | 39 | -37.1% | 1 |
| 影视剧场 | 64 | 65 | 1 | -1.6% | 0 |
| 少儿动漫 | 2 | 5 | 3 | -150.0% | 0 |
| 体育纪实 | 19 | 19 | 0 | 0.0% | 0 |
| 音乐综艺 | 0 | 0 | 0 | n/a | 0 |
| 生活休闲 | 0 | 4 | 4 | n/a | 0 |
| 综合娱乐 | 7 | 18 | 11 | -157.1% | 0 |
| 港澳台频道 | 0 | 0 | 0 | n/a | 0 |
| 海外华语频道 | 0 | 0 | 0 | n/a | 0 |

## Source health

- Enabled source failures: none
- Enabled sources fetched but zero parsed: none
- Enabled sources unavailable for guard purposes: none
- Recovery source failures (non-blocking): none
- Recovery sources fetched but zero parsed (non-blocking): none
- Candidate source failures (non-blocking): mursor_yy, mursor_bililive
- Candidate sources parsed empty (non-blocking): none

## Warnings

- candidate-only sources unavailable (non-blocking): ['mursor_yy', 'mursor_bililive']
