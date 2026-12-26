# Publish guard report

Status: ok
Baseline lines: 245
Current lines: 227
Total drop ratio: 7.3%
Relative baseline comparable: True
Relative guard migration: none
Coverage metric: canonical_channels
Independent channel coverage: {'total': 185, 'groups': {'央视频道': 18, '卫视频道': 15, '地方频道': 78, '影视剧场': 65, '少儿动漫': 2, '体育纪实': 2, '综合娱乐': 5}}

## Group deltas

| Group | Baseline | Current | Delta | Drop | Minimum |
|---|---:|---:|---:|---:|---:|
| 央视频道 | 31 | 32 | 1 | -3.2% | 1 |
| 卫视频道 | 23 | 22 | -1 | 4.3% | 1 |
| 地方频道 | 100 | 96 | -4 | 4.0% | 1 |
| 影视剧场 | 64 | 66 | 2 | -3.1% | 0 |
| 少儿动漫 | 1 | 2 | 1 | -100.0% | 0 |
| 体育纪实 | 18 | 4 | -14 | 77.8% | 0 |
| 音乐综艺 | 1 | 0 | -1 | 100.0% | 0 |
| 生活休闲 | 0 | 0 | 0 | n/a | 0 |
| 综合娱乐 | 7 | 5 | -2 | 28.6% | 0 |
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
