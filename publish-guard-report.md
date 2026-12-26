# Publish guard report

Status: ok
Baseline lines: 227
Current lines: 261
Total drop ratio: -15.0%
Relative baseline comparable: True
Relative guard migration: none
Coverage metric: canonical_channels
Independent channel coverage: {'total': 217, 'groups': {'央视频道': 17, '卫视频道': 17, '地方频道': 95, '影视剧场': 63, '少儿动漫': 1, '体育纪实': 16, '音乐综艺': 1, '综合娱乐': 7}}

## Group deltas

| Group | Baseline | Current | Delta | Drop | Minimum |
|---|---:|---:|---:|---:|---:|
| 央视频道 | 32 | 30 | -2 | 6.2% | 1 |
| 卫视频道 | 22 | 24 | 2 | -9.1% | 1 |
| 地方频道 | 96 | 116 | 20 | -20.8% | 1 |
| 影视剧场 | 66 | 64 | -2 | 3.0% | 0 |
| 少儿动漫 | 2 | 1 | -1 | 50.0% | 0 |
| 体育纪实 | 4 | 18 | 14 | -350.0% | 0 |
| 音乐综艺 | 0 | 1 | 1 | n/a | 0 |
| 生活休闲 | 0 | 0 | 0 | n/a | 0 |
| 综合娱乐 | 5 | 7 | 2 | -40.0% | 0 |
| 港澳台频道 | 0 | 0 | 0 | n/a | 0 |
| 海外华语频道 | 0 | 0 | 0 | n/a | 0 |

## Source health

- Enabled source failures: burningc4_ipv4, free_tv_world
- Enabled sources fetched but zero parsed: none
- Enabled sources unavailable for guard purposes: burningc4_ipv4, free_tv_world
- Recovery source failures (non-blocking): none
- Recovery sources fetched but zero parsed (non-blocking): none
- Candidate source failures (non-blocking): iyouhun_zb, guovin_all, guovin_ipv6, suxuang_ipv4, suxuang_ipv6, vamoschuck_m3u, fanmingming_ipv6_raw, kimentanm_aptv, bigbiggrandg_gather, yang_gather, mursor_yy, mursor_bililive, freetv_huya, freetv_douyu, tvapp_catalog, tomorrow_catalog
- Candidate sources parsed empty (non-blocking): none

## Warnings

- group 央视频道 unique channels 17 < minimum 18
- candidate-only sources unavailable (non-blocking): ['iyouhun_zb', 'guovin_all', 'guovin_ipv6', 'suxuang_ipv4', 'suxuang_ipv6', 'vamoschuck_m3u', 'fanmingming_ipv6_raw', 'kimentanm_aptv', 'bigbiggrandg_gather', 'yang_gather', 'mursor_yy', 'mursor_bililive', 'freetv_huya', 'freetv_douyu', 'tvapp_catalog', 'tomorrow_catalog']
