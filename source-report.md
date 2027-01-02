# IPTV source verification report

Generated: 2027-01-02 01:14:22
Generated UTC: 2027-01-02T01:14:22Z
Generated Beijing: 2027-01-02 09:14:22 Asia/Shanghai
Elapsed: 80.4s
Sources configured: 44 (enabled=35, recovery=2, disabled=7)
Sources probed: 37
Sources fetched OK: 33
Sources with parsed rows (before policy filters): 29
Sources with media-eligible candidates: 8
Network scope: current_execution_environment; no region or home-broadband qualification
Channel scope: domestic_chinese
Parsed candidates: 30216
Policy-excluded candidates (not media-checked): 29244
Eligible candidates before URL deduplication: 972
Unique name+URL candidates: 633
Unique stream URLs: 614
Checked unique stream URLs: 614
Checked all unique URLs: True
Playable channel names: 387
Playable unique URLs: 492
Playable name+URL lines: 511
Playable URLs found (legacy line count): 511
Pre-curated published playable lines: 511

## Source fetch status

The legacy contributed CSV flag means parsed rows, not permission approval or final publication.

| Source | Mode | Fetch | Has parsed rows | Parsed | Media eligible | Bytes | Truncated | Error |
|---|---|---:|---:|---:|---:|---:|---:|---|
| iyouhun_zb | enabled | OK | YES | 7168 | 0 | 538821 | False |  |
| zbds_iptv4_txt | enabled | OK | YES | 394 | 384 | 32855 | False |  |
| guovin_all | enabled | OK | YES | 1456 | 0 | 396412 | False |  |
| guovin_ipv4 | enabled | OK | YES | 398 | 0 | 106329 | False |  |
| guovin_ipv6 | enabled | OK | YES | 1215 | 0 | 330476 | False |  |
| suxuang_ipv4 | enabled | OK | YES | 1189 | 0 | 268845 | False |  |
| suxuang_ipv6 | enabled | OK | YES | 815 | 0 | 200521 | False |  |
| zbds_iptv4_m3u | enabled | OK | YES | 305 | 298 | 72698 | False |  |
| burningc4_ipv4 | enabled | OK | YES | 58 | 58 | 8021 | False |  |
| vamoschuck_m3u | enabled | OK | YES | 786 | 0 | 147124 | False |  |
| zbds_iptv6_txt | enabled | OK | YES | 2 | 0 | 267 | False |  |
| zbds_iptv6_m3u | enabled | OK | YES | 1 | 0 | 282 | False |  |
| fanmingming_ipv6_raw | enabled | OK | YES | 69 | 0 | 25215 | False |  |
| fanmingming_ipv6_mirror | enabled | OK | YES | 69 | 0 | 25215 | False |  |
| kimentanm_aptv | enabled | OK | YES | 121 | 0 | 22334 | False |  |
| bigbiggrandg_gather | enabled | OK | YES | 1900 | 0 | 329793 | False |  |
| yang_gather | enabled | OK | YES | 123 | 0 | 26227 | False |  |
| iptv_org_all | enabled | OK | YES | 10448 | 18 | 2552590 | False |  |
| epg_cn | enabled | OK | YES | 904 | 0 | 285936 | False |  |
| epg_hk | enabled | OK | YES | 16 | 0 | 5105 | False |  |
| epg_mo | enabled | OK | YES | 19 | 0 | 6134 | False |  |
| epg_tw | enabled | OK | YES | 35 | 0 | 11099 | False |  |
| iptv_org_tw | enabled | OK | YES | 36 | 0 | 7095 | False |  |
| epg_sg | enabled | OK | YES | 12 | 0 | 3707 | False |  |
| epg_my | enabled | OK | YES | 14 | 0 | 4476 | False |  |
| free_tv_world | enabled | OK | YES | 2189 | 20 | 588841 | False |  |
| mursor_yy | enabled | FAIL | NO | 0 | 0 | 0 | False | PublicURLPolicyError('DNS resolution failed for gongdian.top: [Errno -5] No address associated with hostname') |
| mursor_bililive | enabled | FAIL | NO | 0 | 0 | 0 | False | PublicURLPolicyError('DNS resolution failed for gongdian.top: [Errno -5] No address associated with hostname') |
| freetv_huya | recovery | FAIL | NO | 0 | 0 | 0 | False | TimeoutError('URL total budget exceeded during connection retry') |
| freetv_douyu | recovery | FAIL | NO | 0 | 0 | 0 | False | TimeoutError('URL total budget exceeded during connection retry') |
| iptv_org_cn | enabled | OK | YES | 140 | 18 | 34829 | False |  |
| tvapp_catalog | enabled | OK | NO | 0 | 0 | 35983 | False | catalog only; child links not fetched or executed |
| qist_catalog | enabled | OK | NO | 0 | 0 | 5067 | False | catalog only; child links not fetched or executed |
| yingshitv_catalog | enabled | OK | NO | 0 | 0 | 2788 | False | catalog only; child links not fetched or executed |
| tomorrow_catalog | enabled | OK | NO | 0 | 0 | 1779 | False | catalog only; child links not fetched or executed |
| oktv_comprehensive_php | enabled | OK | YES | 188 | 31 | 42900 | False |  |
| shangyan_gitv_m3u | enabled | OK | YES | 146 | 145 | 19787 | False |  |

## Pre-curation playable lines by source

| Source | Lines |
|---|---:|
| zbds_iptv4_txt | 327 |
| shangyan_gitv_m3u | 136 |
| oktv_comprehensive_php | 31 |
| iptv_org_cn | 10 |
| free_tv_world | 7 |

## First 80 pre-curation playable channel candidates

- 央视频道 / CCTV-1 / iptv_org_cn
- 央视频道 / CCTV-1 / oktv_comprehensive_php
- 央视频道 / CCTV-1 / shangyan_gitv_m3u
- 央视频道 / CCTV-10 / iptv_org_cn
- 央视频道 / CCTV-10 / oktv_comprehensive_php
- 央视频道 / CCTV-10 / shangyan_gitv_m3u
- 央视频道 / CCTV-11 / iptv_org_cn
- 央视频道 / CCTV-11 / oktv_comprehensive_php
- 央视频道 / CCTV-11 / shangyan_gitv_m3u
- 央视频道 / CCTV-12 / iptv_org_cn
- 央视频道 / CCTV-12 / oktv_comprehensive_php
- 央视频道 / CCTV-12 / shangyan_gitv_m3u
- 央视频道 / CCTV-13 / zbds_iptv4_txt
- 央视频道 / CCTV-13 / iptv_org_cn
- 央视频道 / CCTV-13 / oktv_comprehensive_php
- 央视频道 / CCTV-13 / shangyan_gitv_m3u
- 央视频道 / CCTV-14 / free_tv_world
- 央视频道 / CCTV-14 / oktv_comprehensive_php
- 央视频道 / CCTV-14 / shangyan_gitv_m3u
- 央视频道 / CCTV-15 / iptv_org_cn
- 央视频道 / CCTV-15 / oktv_comprehensive_php
- 央视频道 / CCTV-15 / shangyan_gitv_m3u
- 央视频道 / CCTV-16 / oktv_comprehensive_php
- 央视频道 / CCTV-17 / free_tv_world
- 央视频道 / CCTV-17 / oktv_comprehensive_php
- 央视频道 / CCTV-17农业 / shangyan_gitv_m3u
- 央视频道 / CCTV-2 / iptv_org_cn
- 央视频道 / CCTV-2 / oktv_comprehensive_php
- 央视频道 / CCTV-2 / shangyan_gitv_m3u
- 央视频道 / CCTV-3 / zbds_iptv4_txt
- 央视频道 / CCTV-3 / iptv_org_cn
- 央视频道 / CCTV-3 / oktv_comprehensive_php
- 央视频道 / CCTV-3 / shangyan_gitv_m3u
- 央视频道 / CCTV-4 / oktv_comprehensive_php
- 央视频道 / CCTV-4 / shangyan_gitv_m3u
- 央视频道 / CCTV-4中文国际（亚） / free_tv_world
- 央视频道 / CCTV-4中文国际（欧） / free_tv_world
- 央视频道 / CCTV-4亚洲 / oktv_comprehensive_php
- 央视频道 / CCTV-5 / oktv_comprehensive_php
- 央视频道 / CCTV-5 / shangyan_gitv_m3u
- 央视频道 / CCTV-5+ / oktv_comprehensive_php
- 央视频道 / CCTV-5+ / shangyan_gitv_m3u
- 央视频道 / CCTV-6 / free_tv_world
- 央视频道 / CCTV-6 / oktv_comprehensive_php
- 央视频道 / CCTV-6 / shangyan_gitv_m3u
- 央视频道 / CCTV-7 / iptv_org_cn
- 央视频道 / CCTV-7 / oktv_comprehensive_php
- 央视频道 / CCTV-7 / shangyan_gitv_m3u
- 央视频道 / CCTV-8 / iptv_org_cn
- 央视频道 / CCTV-8 / oktv_comprehensive_php
- 央视频道 / CCTV-8 / shangyan_gitv_m3u
- 央视频道 / CCTV-9 / free_tv_world
- 央视频道 / CCTV-9 / oktv_comprehensive_php
- 央视频道 / CCTV-9 / shangyan_gitv_m3u
- 卫视频道 / 东南卫视 / zbds_iptv4_txt
- 卫视频道 / 东南卫视 / shangyan_gitv_m3u
- 卫视频道 / 东方卫视 / zbds_iptv4_txt
- 卫视频道 / 东方卫视 / zbds_iptv4_txt
- 卫视频道 / 东方卫视 / oktv_comprehensive_php
- 卫视频道 / 东方卫视 / shangyan_gitv_m3u
- 卫视频道 / 东方卫视4K / zbds_iptv4_txt
- 卫视频道 / 云南卫视 / shangyan_gitv_m3u
- 卫视频道 / 人间卫视 / zbds_iptv4_txt
- 卫视频道 / 人间卫视 / zbds_iptv4_txt
- 卫视频道 / 兵团卫视 / shangyan_gitv_m3u
- 卫视频道 / 内蒙古卫视 / zbds_iptv4_txt
- 卫视频道 / 内蒙古卫视 / shangyan_gitv_m3u
- 卫视频道 / 北京卫视 / oktv_comprehensive_php
- 卫视频道 / 北京卫视 / shangyan_gitv_m3u
- 卫视频道 / 厦门卫视 / shangyan_gitv_m3u
- 卫视频道 / 吉林卫视 / shangyan_gitv_m3u
- 卫视频道 / 四川卫视 / shangyan_gitv_m3u
- 卫视频道 / 天津卫视 / zbds_iptv4_txt
- 卫视频道 / 天津卫视 / oktv_comprehensive_php
- 卫视频道 / 天津卫视 / shangyan_gitv_m3u
- 卫视频道 / 宁夏卫视 / shangyan_gitv_m3u
- 卫视频道 / 安徽卫视 / oktv_comprehensive_php
- 卫视频道 / 安徽卫视 / shangyan_gitv_m3u
- 卫视频道 / 山东卫视 / oktv_comprehensive_php
- 卫视频道 / 山东卫视 / shangyan_gitv_m3u
