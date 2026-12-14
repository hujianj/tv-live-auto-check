# Publish guard report

Status: ok
Baseline lines: 265
Current lines: 270
Total drop ratio: -1.9%
Relative baseline comparable: True
Relative guard migration: none
Coverage metric: canonical_channels
Independent channel coverage: {'total': 228, 'groups': {'央视频道': 19, '卫视频道': 19, '地方频道': 103, '影视剧场': 61, '少儿动漫': 2, '体育纪实': 17, '综合娱乐': 7}}

## Group deltas

| Group | Baseline | Current | Delta | Drop | Minimum |
|---|---:|---:|---:|---:|---:|
| 央视频道 | 33 | 33 | 0 | 0.0% | 1 |
| 卫视频道 | 26 | 26 | 0 | 0.0% | 1 |
| 地方频道 | 114 | 121 | 7 | -6.1% | 1 |
| 影视剧场 | 64 | 62 | -2 | 3.1% | 0 |
| 少儿动漫 | 2 | 2 | 0 | 0.0% | 0 |
| 体育纪实 | 18 | 19 | 1 | -5.6% | 0 |
| 音乐综艺 | 1 | 0 | -1 | 100.0% | 0 |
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
