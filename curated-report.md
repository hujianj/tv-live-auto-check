# Pre-recheck curated Ku9 playlist report

This report is generated immediately after curation and before the final published URL recheck. See `final-publish-report.md` for the TV-facing result after recheck.

Pre-recheck candidate lines: 316
Published channel names: 247
Stability history URLs loaded: 490
Home priority URLs loaded: ok=0, failed=0, enabled=False

## Quality filters and limits

- Strict quality filter dropped rows: 0
- Channel limit trimmed rows: 0
- Group limit trimmed rows: 0
- Quality config: `config/quality.json`

### Drop counts

- ambiguous_url_identity: 21

### Group limit trims

- none

## Groups
- 央视频道: 32
- 卫视频道: 25
- 地方频道: 152
- 影视剧场: 62
- 少儿动漫: 2
- 体育纪实: 19
- 音乐综艺: 16
- 综合娱乐: 8

## Final published lines by source

| Source | Lines |
|---|---:|
| zbds_iptv4_txt | 275 |
| oktv_comprehensive_php | 24 |
| iptv_org_cn | 10 |
| free_tv_world | 7 |

## Top sources per group

### 央视频道
- oktv_comprehensive_php: 13
- iptv_org_cn: 10
- free_tv_world: 6
- zbds_iptv4_txt: 3

### 卫视频道
- zbds_iptv4_txt: 14
- oktv_comprehensive_php: 11

### 地方频道
- zbds_iptv4_txt: 151
- free_tv_world: 1

### 影视剧场
- zbds_iptv4_txt: 62

### 少儿动漫
- zbds_iptv4_txt: 2

### 体育纪实
- zbds_iptv4_txt: 19

### 音乐综艺
- zbds_iptv4_txt: 16

### 综合娱乐
- zbds_iptv4_txt: 8


## Rules
- CCTV sorted as CCTV-1, CCTV-2, CCTV-3...
- Mainland CCTV/satellite/local channels first
- Explicit Chinese Hong Kong/Macau/Taiwan channels moved later
- Foreign channels, including overseas Chinese stations, excluded
- English/foreign-language channels removed
- English category names removed
- Not24/7 and obvious unstable entries removed from TV-facing playlist
- Pseudo-CCTV aliases containing RTHK/TVB/ViuTV/HK/TW markers removed from CCTV
