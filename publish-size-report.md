# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 325993
Unique payload blob bytes: 260704
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 38402

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 19201 | 9ec46b83cb436933a413f311bfd3ccee1c9cc55126c21c1571caac33f2d14f50 | b6dc723faeef3d78e48ad67e39f4d9bcebda67bb |
| live.txt | 19201 | 9ec46b83cb436933a413f311bfd3ccee1c9cc55126c21c1571caac33f2d14f50 | b6dc723faeef3d78e48ad67e39f4d9bcebda67bb |
| live-verified.txt | 19201 | 9ec46b83cb436933a413f311bfd3ccee1c9cc55126c21c1571caac33f2d14f50 | b6dc723faeef3d78e48ad67e39f4d9bcebda67bb |
| ku9-live.txt | 21354 | db3f950517287c71569c45da53f6e744afd0af7b7df8ef9efce202d50564a279 | bdef36f2dcb582503a151a4fc982de73337cbebc |
| live.m3u | 36985 | b30bf759e38426545ab88c11eef60a7685a48f80109d373268786db2c96064e9 | 8b50c4df252fce85bfe3156fb57026bb3c05986e |
| ku9-family.txt | 18716 | b47d5247810f782a5ffcf8f920a0f637a96d9641d18fe7f8a955a91e01f9ffd9 | ff600a3e056d75f2f553b2638d774726d7c97e6c |
| live-family.txt | 18716 | b47d5247810f782a5ffcf8f920a0f637a96d9641d18fe7f8a955a91e01f9ffd9 | ff600a3e056d75f2f553b2638d774726d7c97e6c |
| family.m3u | 36069 | de233c2544b056f851f44eb57d591e10b3463df488075447527199d125fbd0b1 | 5fe638fd79f671decda00dec78e222ce335e81e1 |
| final-publish-report.md | 10971 | 7483ed1e05d621212cfaa2c02508bf6afb8b483e7c8a09216378ccdfbdee0432 | 9143ff4c5ab8fe5e6c50b66810d0711294dd2c29 |
| coverage-report.md | 2175 | 9680c261113bdbbabb57196dbabc8cae22c2ff1088bbce44af77a057c7e7167d | 337567f324dfa6481aec9b4385261f3f834b610b |
| quality-audit-report.md | 4725 | b23b487bbba237999643e5166e6a5cad0334e4dc1d6dcf3b2dfe8872a92837f9 | 1699a596eed60990a81f52d4ca0115df0cf872fc |
| publish-guard-report.md | 1532 | 1ff282abd88e3bba215d8a2766d77c593ee86007ca8b0e31cd4a08f76ca087ff | 3c65774f4e34361d647d2eeb6e1ed32dbcf7c5ee |
| published-recheck-report.md | 30344 | 1dcf3c73e8c064d31119e413f06ec83a0c961ead6135e690250b8ae27c476c28 | 7bf6423695d5d6772d0722ecc3efeb9aa247d1df |
| source-report.md | 8171 | c945ce98d2ece87e0c6aea659aa1d2ce84ed5d89d49805c68f5152476185ccf8 | 3491f73fb4f8951374516134d1ce2c033e3a1edf |
| check-report.md | 8171 | c945ce98d2ece87e0c6aea659aa1d2ce84ed5d89d49805c68f5152476185ccf8 | 3491f73fb4f8951374516134d1ce2c033e3a1edf |
| curated-report.md | 1836 | 95710fd7394b7d3cd977244d37357543af64d18490a7cbfc478c3481e2651192 | 9f9f9c82e4037e7ff081a626eb530ed738307aea |
| sources_status.csv | 4184 | efa033c3c59b0cb801ea8ea9d2d78ada52efa3a61c4d129ef1a1b2d813f91d46 | 8675d916a6ba89820e1189dc219473ef593778c0 |
| tv-coverage.m3u | 48689 | 409c0e5adf480faeb72abb3a350d5bf8006ecf40c4a436d61e740c0d2cf6cc4b | 68c60b28d78eb47be38f5645ed717954a2eab635 |
| tv-review-report.json | 9991 | 2e561a76cdb45941fc2a01a7199985529bc1ffe5a0a9a6a2bce7d0e947375363 | 0af58d6e7528da1f294ea17d726ff104dfc15b6d |
| tv-review-report.md | 5761 | 756147e785255b6a59441131ada62704237d250fbc7a77ff2f32d9d5aea1410a | fa2f07133394e969d761cbde42604cf64a1be332 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
