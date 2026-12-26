# IPTV source verification report

Generated: 2026-12-26 14:56:01
Generated UTC: 2026-12-26T14:56:01Z
Generated Beijing: 2026-12-26 22:56:01 Asia/Shanghai
Elapsed: 80.5s
Sources configured: 43 (enabled=34, recovery=2, disabled=7)
Sources probed: 36
Sources fetched OK: 18
Sources with parsed rows (before policy filters): 16
Sources with media-eligible candidates: 5
Network scope: current_execution_environment; no region or home-broadband qualification
Channel scope: domestic_chinese
Parsed candidates: 12671
Policy-excluded candidates (not media-checked): 11960
Eligible candidates before URL deduplication: 711
Unique name+URL candidates: 403
Unique stream URLs: 393
Checked unique stream URLs: 393
Checked all unique URLs: True
Playable channel names: 271
Playable unique URLs: 344
Playable name+URL lines: 354
Playable URLs found (legacy line count): 354
Pre-curated published playable lines: 354

## Source fetch status

The legacy contributed CSV flag means parsed rows, not permission approval or final publication.

| Source | Mode | Fetch | Has parsed rows | Parsed | Media eligible | Bytes | Truncated | Error |
|---|---|---:|---:|---:|---:|---:|---:|---|
| iyouhun_zb | enabled | FAIL | NO | 0 | 0 | 0 | False | TimeoutError('URL total budget exceeded during response read') |
| zbds_iptv4_txt | enabled | OK | YES | 374 | 364 | 31297 | False |  |
| guovin_all | enabled | FAIL | NO | 0 | 0 | 0 | False | <HTTPError 503: 'Backend.max_conn reached'> |
| guovin_ipv4 | enabled | OK | YES | 398 | 0 | 106329 | False |  |
| guovin_ipv6 | enabled | FAIL | NO | 0 | 0 | 0 | False | <HTTPError 503: 'Backend.max_conn reached'> |
| suxuang_ipv4 | enabled | FAIL | NO | 0 | 0 | 0 | False | <HTTPError 503: 'Backend.max_conn reached'> |
| suxuang_ipv6 | enabled | FAIL | NO | 0 | 0 | 0 | False | <HTTPError 503: 'Backend.max_conn reached'> |
| zbds_iptv4_m3u | enabled | OK | YES | 287 | 280 | 68981 | False |  |
| burningc4_ipv4 | enabled | FAIL | NO | 0 | 0 | 0 | False | <HTTPError 503: 'Backend.max_conn reached'> |
| vamoschuck_m3u | enabled | FAIL | NO | 0 | 0 | 0 | False | <HTTPError 503: 'Backend.max_conn reached'> |
| zbds_iptv6_txt | enabled | OK | YES | 2 | 0 | 267 | False |  |
| zbds_iptv6_m3u | enabled | OK | YES | 1 | 0 | 282 | False |  |
| fanmingming_ipv6_raw | enabled | FAIL | NO | 0 | 0 | 0 | False | <HTTPError 503: 'Backend.max_conn reached'> |
| fanmingming_ipv6_mirror | enabled | OK | YES | 69 | 0 | 25215 | False |  |
| kimentanm_aptv | enabled | FAIL | NO | 0 | 0 | 0 | False | <HTTPError 503: 'Backend.max_conn reached'> |
| bigbiggrandg_gather | enabled | FAIL | NO | 0 | 0 | 0 | False | <HTTPError 503: 'Backend.max_conn reached'> |
| yang_gather | enabled | FAIL | NO | 0 | 0 | 0 | False | <HTTPError 503: 'Backend.max_conn reached'> |
| iptv_org_all | enabled | OK | YES | 10852 | 18 | 2635548 | False |  |
| epg_cn | enabled | OK | YES | 293 | 0 | 96528 | False |  |
| epg_hk | enabled | OK | YES | 6 | 0 | 1961 | False |  |
| epg_mo | enabled | OK | YES | 19 | 0 | 6134 | False |  |
| epg_tw | enabled | OK | YES | 2 | 0 | 692 | False |  |
| iptv_org_tw | enabled | OK | YES | 38 | 0 | 7110 | False |  |
| epg_sg | enabled | OK | YES | 1 | 0 | 371 | False |  |
| epg_my | enabled | OK | YES | 4 | 0 | 1369 | False |  |
| free_tv_world | enabled | FAIL | NO | 0 | 0 | 0 | False | <HTTPError 503: 'Backend.max_conn reached'> |
| mursor_yy | enabled | FAIL | NO | 0 | 0 | 0 | False | PublicURLPolicyError('DNS resolution failed for gongdian.top: [Errno -5] No address associated with hostname') |
| mursor_bililive | enabled | FAIL | NO | 0 | 0 | 0 | False | PublicURLPolicyError('DNS resolution failed for gongdian.top: [Errno -5] No address associated with hostname') |
| freetv_huya | recovery | FAIL | NO | 0 | 0 | 0 | False | TimeoutError('URL total budget exceeded during connection retry') |
| freetv_douyu | recovery | FAIL | NO | 0 | 0 | 0 | False | TimeoutError('URL total budget exceeded during connection retry') |
| iptv_org_cn | enabled | OK | YES | 137 | 18 | 34174 | False |  |
| tvapp_catalog | enabled | FAIL | NO | 0 | 0 | 0 | False | <HTTPError 503: 'Backend.max_conn reached'> |
| qist_catalog | enabled | OK | NO | 0 | 0 | 5067 | False | catalog only; child links not fetched or executed |
| yingshitv_catalog | enabled | OK | NO | 0 | 0 | 2788 | False | catalog only; child links not fetched or executed |
| tomorrow_catalog | enabled | FAIL | NO | 0 | 0 | 0 | False | <HTTPError 503: 'Backend.max_conn reached'> |
| oktv_comprehensive_php | enabled | OK | YES | 188 | 31 | 42900 | False |  |

## Pre-curation playable lines by source

| Source | Lines |
|---|---:|
| zbds_iptv4_txt | 319 |
| oktv_comprehensive_php | 25 |
| iptv_org_cn | 10 |

## First 80 pre-curation playable channel candidates

- 央视频道 / CCTV-1 / iptv_org_cn
- 央视频道 / CCTV-1 / oktv_comprehensive_php
- 央视频道 / CCTV-10 / iptv_org_cn
- 央视频道 / CCTV-10 / oktv_comprehensive_php
- 央视频道 / CCTV-11 / iptv_org_cn
- 央视频道 / CCTV-11 / oktv_comprehensive_php
- 央视频道 / CCTV-12 / iptv_org_cn
- 央视频道 / CCTV-13 / zbds_iptv4_txt
- 央视频道 / CCTV-13 / iptv_org_cn
- 央视频道 / CCTV-14 / oktv_comprehensive_php
- 央视频道 / CCTV-15 / iptv_org_cn
- 央视频道 / CCTV-15 / oktv_comprehensive_php
- 央视频道 / CCTV-16 / oktv_comprehensive_php
- 央视频道 / CCTV-17 / oktv_comprehensive_php
- 央视频道 / CCTV-2 / iptv_org_cn
- 央视频道 / CCTV-2 / oktv_comprehensive_php
- 央视频道 / CCTV-3 / iptv_org_cn
- 央视频道 / CCTV-3 / oktv_comprehensive_php
- 央视频道 / CCTV-4 / oktv_comprehensive_php
- 央视频道 / CCTV-4亚洲 / oktv_comprehensive_php
- 央视频道 / CCTV-6 / oktv_comprehensive_php
- 央视频道 / CCTV-7 / iptv_org_cn
- 央视频道 / CCTV-7 / oktv_comprehensive_php
- 央视频道 / CCTV-8 / iptv_org_cn
- 央视频道 / CCTV-8 / oktv_comprehensive_php
- 卫视频道 / 东南卫视 / zbds_iptv4_txt
- 卫视频道 / 东方卫视 / oktv_comprehensive_php
- 卫视频道 / 人间卫视 / zbds_iptv4_txt
- 卫视频道 / 人间卫视 / zbds_iptv4_txt
- 卫视频道 / 内蒙古卫视 / zbds_iptv4_txt
- 卫视频道 / 北京卫视 / oktv_comprehensive_php
- 卫视频道 / 天津卫视 / oktv_comprehensive_php
- 卫视频道 / 安徽卫视 / oktv_comprehensive_php
- 卫视频道 / 山东卫视 / oktv_comprehensive_php
- 卫视频道 / 广东卫视 / zbds_iptv4_txt
- 卫视频道 / 广东卫视 / oktv_comprehensive_php
- 卫视频道 / 延边卫视 / zbds_iptv4_txt
- 卫视频道 / 延边卫视 / zbds_iptv4_txt
- 卫视频道 / 延边卫视 / zbds_iptv4_txt
- 卫视频道 / 江苏卫视 / oktv_comprehensive_php
- 卫视频道 / 河北卫视 / oktv_comprehensive_php
- 卫视频道 / 浙江卫视 / zbds_iptv4_txt
- 卫视频道 / 浙江卫视 / zbds_iptv4_txt
- 卫视频道 / 浙江卫视 / zbds_iptv4_txt
- 卫视频道 / 浙江卫视 / zbds_iptv4_txt
- 卫视频道 / 浙江卫视 / oktv_comprehensive_php
- 卫视频道 / 深圳卫视 / oktv_comprehensive_php
- 卫视频道 / 湖南卫视 / zbds_iptv4_txt
- 卫视频道 / 湖南卫视 / oktv_comprehensive_php
- 地方频道 / 七台河新闻综合 / zbds_iptv4_txt
- 地方频道 / 万荣综合 / zbds_iptv4_txt
- 地方频道 / 上虞文化影院 / zbds_iptv4_txt
- 地方频道 / 上虞新商都 / zbds_iptv4_txt
- 地方频道 / 上虞新闻综合 / zbds_iptv4_txt
- 地方频道 / 东莞新闻综合 / zbds_iptv4_txt
- 地方频道 / 中国蓝新闻 / zbds_iptv4_txt
- 地方频道 / 乐至综合 / zbds_iptv4_txt
- 地方频道 / 九台综合 / zbds_iptv4_txt
- 地方频道 / 云和新闻综合 / zbds_iptv4_txt
- 地方频道 / 云和新闻综合 / zbds_iptv4_txt
- 地方频道 / 云霄综合 / zbds_iptv4_txt
- 地方频道 / 云霄综合 / zbds_iptv4_txt
- 地方频道 / 云霄综合 / zbds_iptv4_txt
- 地方频道 / 井研综合 / zbds_iptv4_txt
- 地方频道 / 亳州农村 / zbds_iptv4_txt
- 地方频道 / 亳州农村 / zbds_iptv4_txt
- 地方频道 / 余姚姚江文化 / zbds_iptv4_txt
- 地方频道 / 余姚姚江文化 / zbds_iptv4_txt
- 地方频道 / 余姚新闻综合 / zbds_iptv4_txt
- 地方频道 / 余姚新闻综合 / zbds_iptv4_txt
- 地方频道 / 余姚综合 / zbds_iptv4_txt
- 地方频道 / 余姚综合 / zbds_iptv4_txt
- 地方频道 / 余姚综合 / zbds_iptv4_txt
- 地方频道 / 余杭未来E / zbds_iptv4_txt
- 地方频道 / 余杭未来E / zbds_iptv4_txt
- 地方频道 / 余杭综合 / zbds_iptv4_txt
- 地方频道 / 余杭综合 / zbds_iptv4_txt
- 地方频道 / 兰溪新闻综合 / zbds_iptv4_txt
- 地方频道 / 兵团五师双河影 / zbds_iptv4_txt
- 地方频道 / 兵团五师双河新闻综合 / zbds_iptv4_txt
