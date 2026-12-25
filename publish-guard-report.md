# Publish guard report

Status: ok
Baseline lines: 261
Current lines: 245
Total drop ratio: 6.1%
Relative baseline comparable: True
Relative guard migration: none
Coverage metric: canonical_channels
Independent channel coverage: {'total': 208, 'groups': {'央视频道': 17, '卫视频道': 16, '地方频道': 87, '影视剧场': 63, '少儿动漫': 1, '体育纪实': 16, '音乐综艺': 1, '综合娱乐': 7}}

## Group deltas

| Group | Baseline | Current | Delta | Drop | Minimum |
|---|---:|---:|---:|---:|---:|
| 央视频道 | 31 | 31 | 0 | 0.0% | 1 |
| 卫视频道 | 22 | 23 | 1 | -4.5% | 1 |
| 地方频道 | 116 | 100 | -16 | 13.8% | 1 |
| 影视剧场 | 66 | 64 | -2 | 3.0% | 0 |
| 少儿动漫 | 2 | 1 | -1 | 50.0% | 0 |
| 体育纪实 | 17 | 18 | 1 | -5.9% | 0 |
| 音乐综艺 | 0 | 1 | 1 | n/a | 0 |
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

- group 央视频道 unique channels 17 < minimum 18
- candidate-only sources unavailable (non-blocking): ['mursor_yy', 'mursor_bililive', 'freetv_huya', 'freetv_douyu']
