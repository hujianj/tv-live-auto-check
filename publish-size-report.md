# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 288209
Unique payload blob bytes: 234501
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 30518

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 15259 | 15698a42eb65666590c59b948e2fec5397a71c3f77bc9c172be61a66896a2c9e | 9cf5ddb91341053edd5229305299d3315fc33ab4 |
| live.txt | 15259 | 15698a42eb65666590c59b948e2fec5397a71c3f77bc9c172be61a66896a2c9e | 9cf5ddb91341053edd5229305299d3315fc33ab4 |
| live-verified.txt | 15259 | 15698a42eb65666590c59b948e2fec5397a71c3f77bc9c172be61a66896a2c9e | 9cf5ddb91341053edd5229305299d3315fc33ab4 |
| ku9-live.txt | 18510 | d1ee4fc71bc0614e33d35bfab026a4dbbcf6740754d22e626a5e9fa41e54e0e8 | cea80751f5bb0d46a5263b48a8d325d569bf1e65 |
| live.m3u | 29661 | ebda6b220d59778f437f548c658d946e7ce2887124fb508ec8e84f633cf517ac | ede2290f0863f7ac747e2f05bdc294aa3c8cd088 |
| ku9-family.txt | 15001 | 2946bdfddf638dbefd4a707add5a392f4c400abbc5be1b1cb68c8cee5fcdf83f | f9ae950d467bb0b0e02787e92c43afc8f2e6d6a5 |
| live-family.txt | 15001 | 2946bdfddf638dbefd4a707add5a392f4c400abbc5be1b1cb68c8cee5fcdf83f | f9ae950d467bb0b0e02787e92c43afc8f2e6d6a5 |
| family.m3u | 29158 | ec6f6350fa653252917339f91805cfb10e855cb1cac52f62b4ed834dfaeb197b | 1b8ced5a58987daed756a9a15046db2935009cda |
| final-publish-report.md | 11345 | f72d7faaa2d085b6d251426651d77c437c5b082e74aef3cc792f4303e2c2a71c | f9816765276314ea8058c92063e88322f84e2a69 |
| coverage-report.md | 2195 | 7c434635543214fc958968d2eec9f00a15a50d08fe8547a1ed98d3511898c5e7 | 07562d39b08d8600029028557e9da251ca103805 |
| quality-audit-report.md | 4749 | 31bae16f4ee1bf3ac89242a440cd479aa60bebb1c491839f4c3ef5951e666a9e | 8016d3c51d592e0837f550a0d24947b6f83bd834 |
| publish-guard-report.md | 1508 | a94e18d5e3c9b39872f3d3ad5a264b85f0da83ed844ba7bc173701353dff4b4a | f3e4ed3d35f358aa59ae4283afc6b7f0dca0ef56 |
| published-recheck-report.md | 26780 | 8ebe4554c038472c2969b8d0567d952ea76579a97d2c14ba61b4b8edf6547057 | 832d97caf8dab0c6de07aae08b67433690533334 |
| source-report.md | 8189 | 521fbf5e8a4fb92e6caef2087aa999307169fe219f5412e5e10eec7250cf9f5b | 87eb6aa4c9673ea62910dca3949cb30def210df9 |
| check-report.md | 8189 | 521fbf5e8a4fb92e6caef2087aa999307169fe219f5412e5e10eec7250cf9f5b | 87eb6aa4c9673ea62910dca3949cb30def210df9 |
| curated-report.md | 1834 | 9b0860a4c0a3a2ffd06d84b5e725393b9e3c6bb7a4f040dc8b498ed1677ba471 | 1005bfc7f0582d38213e7fd8fd3a0515b30dfb2f |
| sources_status.csv | 4243 | a98daabfc8583b5aed942c9484f663d0a93e4b816aeefd42c9a84a4d807e3508 | 79a508075c7869df9bd1fca81e706c4b05b23c13 |
| tv-coverage.m3u | 42259 | c3b5f575c2c81cc0a0a82d84f1dc85a29b81aef63a35fd0fb6608cca8b7a621e | 551930dfd97d80465a204eb1d3fad37f1962c15d |
| tv-review-report.json | 15190 | 3a8db553bc42d6b5168f9d81e828c4f5f5e0f68e3f76ff9db5099b523bb49b78 | 84a41181b71bc2ea82357d1ab4fd02506c47feae |
| tv-review-report.md | 8620 | 189453c7eef5f260885480d90552d5c400f07534ba4ac6c304607c123f31bb5a | 7b0cdb2fd7c174eed7c06945880214c4e9b2ece3 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
