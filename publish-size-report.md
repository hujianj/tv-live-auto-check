# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 283115
Unique payload blob bytes: 226288
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 32724

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 16362 | 83a144c85d2cf9d1c5407ff0b8c021fc7412a14aa24a019645fa86706262a4c6 | b21933e7e4cc4def60b19bb9148211c5b131b34d |
| live.txt | 16362 | 83a144c85d2cf9d1c5407ff0b8c021fc7412a14aa24a019645fa86706262a4c6 | b21933e7e4cc4def60b19bb9148211c5b131b34d |
| live-verified.txt | 16362 | 83a144c85d2cf9d1c5407ff0b8c021fc7412a14aa24a019645fa86706262a4c6 | b21933e7e4cc4def60b19bb9148211c5b131b34d |
| ku9-live.txt | 17959 | dc5c1a87cc877e3d343983878a56f8d3f41ba73510838a4401f283a38423db55 | 99f66e156df447c60a8feaa6d27c2e3e3e2f59b9 |
| live.m3u | 31687 | 3753baac330c7c8cbd1f9ed44a7ab85d1fd1abca16fb126ca45069a45d709951 | 89e45d46fb8a024a00602ce8cb51f13663117347 |
| ku9-family.txt | 15960 | 4562dd2fea4e5875f663fc3855d23902f61af693b57a427ae3ae02d0ce1b2b53 | e9c6497fc959c5ba37a0ddc1db9701ddbb453b3c |
| live-family.txt | 15960 | 4562dd2fea4e5875f663fc3855d23902f61af693b57a427ae3ae02d0ce1b2b53 | e9c6497fc959c5ba37a0ddc1db9701ddbb453b3c |
| family.m3u | 30916 | edc851b49004785ad8d7b509f4a423e1dce3a783a72e639a0de9b623529895d9 | bd0813a0dcd9063e5adb321eabdd331acf4ce089 |
| final-publish-report.md | 10963 | 3ee5d650a430f567c588ee8abd76e0f641ec55982109da123ba5707fcd7b9e76 | ef630e033fc022760566ffa06c0ee42f10153203 |
| coverage-report.md | 2180 | 5562241576d535928a91ccd1f827bdaa45c90641a5f1977e977fc78c1a57e7da | 9c7d8555438a6eceb86d5ef0a58bda2f48db7b30 |
| quality-audit-report.md | 4695 | 863649f6e559ec71c3f079ae5ec4b69fd05dadc135a67108a51f8453ea360179 | 569a34007c7d4cf0012edfe6951185a66d5ead20 |
| publish-guard-report.md | 1487 | 15c0c67b57ec36ce685165ef270a62a5d73ad76c4e28e92495f2bd66e8d028e4 | e61fe36a6040e5d0cc736aca091b958f9059d2b5 |
| published-recheck-report.md | 25828 | 29cacd7f7fedc0d54d8dad1fe9dc042a2d15920469fd021d691a642430ccab8d | 00d4ea40e462e9a8595cf9a496df698568bf8dc8 |
| source-report.md | 8143 | e86a4722d30a733e2aa8404b1e4a09eb4ed835681e523ed949fc3c3ce7bef618 | b6ccc8184b92d886bd7ab704c0752c33a706978e |
| check-report.md | 8143 | e86a4722d30a733e2aa8404b1e4a09eb4ed835681e523ed949fc3c3ce7bef618 | b6ccc8184b92d886bd7ab704c0752c33a706978e |
| curated-report.md | 1834 | f749f172874e7b6a014abae3ecc165c9be9506a0a81a999f9154ce2ccf84afc9 | e10bbefe8c52d9817e303bb0f33b9ed77d1a6ee1 |
| sources_status.csv | 4180 | 3313d6f2d6efe6a0d23c1043e513a01661a6b8a380fd3fe0fb200db04e037d3c | 2ea534ac16430d8f18526675536228dfeaacadc3 |
| tv-coverage.m3u | 41555 | a1cdcd5dde341f27312e093abec54f61a1ac7d40b5d17395abdc4958ddbe365f | 3307b3f0b502a1687f64e1f3ffc6c8e2f0dd4e8d |
| tv-review-report.json | 8092 | 254af9ab7bae90b4178a8c9e4eb2543216f57799969af1e5abbd12894cffecc0 | d3e4e2623b70e2167f40c51dfc7020e2c6ccc065 |
| tv-review-report.md | 4447 | abfd41bad9dd442f209b9b590e7a7d08325091eaa4e1fe6ae9c0a7d9e7cb8b29 | c6d871c3aaed64d6b3268328a795c9a99102586e |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
