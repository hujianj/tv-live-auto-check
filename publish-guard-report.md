# Publish guard report

Status: ok
Baseline lines: 263
Current lines: 230
Total drop ratio: 12.5%
Relative baseline comparable: True
Relative guard migration: none
Coverage metric: canonical_channels
Independent channel coverage: {'total': 192, 'groups': {'央视频道': 18, '卫视频道': 17, '地方频道': 75, '影视剧场': 58, '少儿动漫': 2, '体育纪实': 15, '音乐综艺': 1, '综合娱乐': 6}}

## Group deltas

| Group | Baseline | Current | Delta | Drop | Minimum |
|---|---:|---:|---:|---:|---:|
| 央视频道 | 36 | 31 | -5 | 13.9% | 1 |
| 卫视频道 | 26 | 24 | -2 | 7.7% | 1 |
| 地方频道 | 109 | 90 | -19 | 17.4% | 1 |
| 影视剧场 | 66 | 59 | -7 | 10.6% | 0 |
| 少儿动漫 | 2 | 2 | 0 | 0.0% | 0 |
| 体育纪实 | 17 | 17 | 0 | 0.0% | 0 |
| 音乐综艺 | 0 | 1 | 1 | n/a | 0 |
| 生活休闲 | 0 | 0 | 0 | n/a | 0 |
| 综合娱乐 | 7 | 6 | -1 | 14.3% | 0 |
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
