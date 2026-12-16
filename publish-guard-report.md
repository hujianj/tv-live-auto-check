# Publish guard report

Status: ok
Baseline lines: 278
Current lines: 275
Total drop ratio: 1.1%
Relative baseline comparable: True
Relative guard migration: none
Coverage metric: canonical_channels
Independent channel coverage: {'total': 232, 'groups': {'央视频道': 18, '卫视频道': 18, '地方频道': 107, '影视剧场': 64, '少儿动漫': 2, '体育纪实': 15, '音乐综艺': 1, '综合娱乐': 7}}

## Group deltas

| Group | Baseline | Current | Delta | Drop | Minimum |
|---|---:|---:|---:|---:|---:|
| 央视频道 | 30 | 31 | 1 | -3.3% | 1 |
| 卫视频道 | 25 | 25 | 0 | 0.0% | 1 |
| 地方频道 | 130 | 127 | -3 | 2.3% | 1 |
| 影视剧场 | 65 | 65 | 0 | 0.0% | 0 |
| 少儿动漫 | 2 | 2 | 0 | 0.0% | 0 |
| 体育纪实 | 18 | 17 | -1 | 5.6% | 0 |
| 音乐综艺 | 1 | 1 | 0 | 0.0% | 0 |
| 生活休闲 | 0 | 0 | 0 | n/a | 0 |
| 综合娱乐 | 7 | 7 | 0 | 0.0% | 0 |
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
