# Publish guard report

Status: ok
Baseline lines: 274
Current lines: 273
Total drop ratio: 0.4%
Relative baseline comparable: True
Relative guard migration: none
Coverage metric: canonical_channels
Independent channel coverage: {'total': 234, 'groups': {'央视频道': 17, '卫视频道': 18, '地方频道': 107, '影视剧场': 66, '少儿动漫': 1, '体育纪实': 15, '音乐综艺': 1, '综合娱乐': 9}}

## Group deltas

| Group | Baseline | Current | Delta | Drop | Minimum |
|---|---:|---:|---:|---:|---:|
| 央视频道 | 27 | 27 | 0 | 0.0% | 1 |
| 卫视频道 | 29 | 26 | -3 | 10.3% | 1 |
| 地方频道 | 125 | 127 | 2 | -1.6% | 1 |
| 影视剧场 | 63 | 67 | 4 | -6.3% | 0 |
| 少儿动漫 | 2 | 1 | -1 | 50.0% | 0 |
| 体育纪实 | 19 | 15 | -4 | 21.1% | 0 |
| 音乐综艺 | 0 | 1 | 1 | n/a | 0 |
| 生活休闲 | 0 | 0 | 0 | n/a | 0 |
| 综合娱乐 | 9 | 9 | 0 | 0.0% | 0 |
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
