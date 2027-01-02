# Publish guard report

Status: ok
Baseline lines: 378
Current lines: 375
Total drop ratio: 0.8%
Relative baseline comparable: True
Relative guard migration: none
Coverage metric: canonical_channels
Independent channel coverage: {'total': 293, 'groups': {'央视频道': 21, '卫视频道': 36, '地方频道': 125, '影视剧场': 66, '少儿动漫': 5, '体育纪实': 16, '音乐综艺': 1, '生活休闲': 4, '综合娱乐': 19}}

## Group deltas

| Group | Baseline | Current | Delta | Drop | Minimum |
|---|---:|---:|---:|---:|---:|
| 央视频道 | 49 | 52 | 3 | -6.1% | 1 |
| 卫视频道 | 59 | 64 | 5 | -8.5% | 1 |
| 地方频道 | 158 | 145 | -13 | 8.2% | 1 |
| 影视剧场 | 67 | 67 | 0 | 0.0% | 0 |
| 少儿动漫 | 4 | 5 | 1 | -25.0% | 0 |
| 体育纪实 | 19 | 18 | -1 | 5.3% | 0 |
| 音乐综艺 | 0 | 1 | 1 | n/a | 0 |
| 生活休闲 | 4 | 4 | 0 | 0.0% | 0 |
| 综合娱乐 | 18 | 19 | 1 | -5.6% | 0 |
| 港澳台频道 | 0 | 0 | 0 | n/a | 0 |
| 海外华语频道 | 0 | 0 | 0 | n/a | 0 |

## Source health

- Enabled source failures: none
- Enabled sources fetched but zero parsed: none
- Enabled sources unavailable for guard purposes: none
- Recovery source failures (non-blocking): none
- Recovery sources fetched but zero parsed (non-blocking): none
- Candidate source failures (non-blocking): mursor_yy, mursor_bililive, freetv_huya, freetv_douyu
- Candidate sources parsed empty (non-blocking): none

## Warnings

- candidate-only sources unavailable (non-blocking): ['mursor_yy', 'mursor_bililive', 'freetv_huya', 'freetv_douyu']
