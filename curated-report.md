# Pre-recheck curated Ku9 playlist report

This report is generated immediately after curation and before the final published URL recheck. See `final-publish-report.md` for the TV-facing result after recheck.

Pre-recheck candidate lines: 465
Published channel names: 362
Stability history URLs loaded: 618
Home priority URLs loaded: ok=0, failed=0, enabled=False

## Quality filters and limits

- Strict quality filter dropped rows: 0
- Channel limit trimmed rows: 0
- Group limit trimmed rows: 0
- Quality config: `config/quality.json`

### Drop counts

- ambiguous_url_identity: 33

### Group limit trims

- none

## Groups
- 央视频道: 47
- 卫视频道: 62
- 地方频道: 226
- 影视剧场: 67
- 少儿动漫: 4
- 体育纪实: 19
- 音乐综艺: 17
- 生活休闲: 4
- 综合娱乐: 19

## Final published lines by source

| Source | Lines |
|---|---:|
| zbds_iptv4_txt | 294 |
| shangyan_gitv_m3u | 133 |
| oktv_comprehensive_php | 22 |
| iptv_org_cn | 10 |
| free_tv_world | 6 |

## Top sources per group

### 央视频道
- shangyan_gitv_m3u: 17
- oktv_comprehensive_php: 12
- iptv_org_cn: 10
- free_tv_world: 6
- zbds_iptv4_txt: 2

### 卫视频道
- shangyan_gitv_m3u: 38
- zbds_iptv4_txt: 14
- oktv_comprehensive_php: 10

### 地方频道
- zbds_iptv4_txt: 169
- shangyan_gitv_m3u: 57

### 影视剧场
- zbds_iptv4_txt: 65
- shangyan_gitv_m3u: 2

### 少儿动漫
- shangyan_gitv_m3u: 3
- zbds_iptv4_txt: 1

### 体育纪实
- zbds_iptv4_txt: 19

### 音乐综艺
- zbds_iptv4_txt: 17

### 生活休闲
- shangyan_gitv_m3u: 4

### 综合娱乐
- shangyan_gitv_m3u: 12
- zbds_iptv4_txt: 7


## Rules
- CCTV sorted as CCTV-1, CCTV-2, CCTV-3...
- Mainland CCTV/satellite/local channels first
- Explicit Chinese Hong Kong/Macau/Taiwan channels moved later
- Foreign channels, including overseas Chinese stations, excluded
- English/foreign-language channels removed
- English category names removed
- Not24/7 and obvious unstable entries removed from TV-facing playlist
- Pseudo-CCTV aliases containing RTHK/TVB/ViuTV/HK/TW markers removed from CCTV
