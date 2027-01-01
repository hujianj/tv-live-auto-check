# Publish guard report

Status: ok
Baseline lines: 366
Current lines: 378
Total drop ratio: -3.3%
Relative baseline comparable: True
Relative guard migration: none
Coverage metric: canonical_channels
Independent channel coverage: {'total': 300, 'groups': {'央视频道': 21, '卫视频道': 36, '地方频道': 134, '影视剧场': 66, '少儿动漫': 4, '体育纪实': 17, '生活休闲': 4, '综合娱乐': 18}}

## Group deltas

| Group | Baseline | Current | Delta | Drop | Minimum |
|---|---:|---:|---:|---:|---:|
| 央视频道 | 49 | 49 | 0 | 0.0% | 1 |
| 卫视频道 | 62 | 59 | -3 | 4.8% | 1 |
| 地方频道 | 144 | 158 | 14 | -9.7% | 1 |
| 影视剧场 | 65 | 67 | 2 | -3.1% | 0 |
| 少儿动漫 | 5 | 4 | -1 | 20.0% | 0 |
| 体育纪实 | 19 | 19 | 0 | 0.0% | 0 |
| 音乐综艺 | 0 | 0 | 0 | n/a | 0 |
| 生活休闲 | 4 | 4 | 0 | 0.0% | 0 |
| 综合娱乐 | 18 | 18 | 0 | 0.0% | 0 |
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
