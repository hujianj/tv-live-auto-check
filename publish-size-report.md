# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 325702
Unique payload blob bytes: 264126
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 35902

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 17951 | abf2f473a0459af439d20dccb3bca6ddcaa48e9116cd192c83409c335a0b8ad3 | 5929761d22b474d4e001e9b263cdc5c6402e4296 |
| live.txt | 17951 | abf2f473a0459af439d20dccb3bca6ddcaa48e9116cd192c83409c335a0b8ad3 | 5929761d22b474d4e001e9b263cdc5c6402e4296 |
| live-verified.txt | 17951 | abf2f473a0459af439d20dccb3bca6ddcaa48e9116cd192c83409c335a0b8ad3 | 5929761d22b474d4e001e9b263cdc5c6402e4296 |
| ku9-live.txt | 21445 | bc770c28fcb8ab8a3be8333a3271de7783ec31eaafd3eaf0a82d713554c9b406 | 5a47b11b4d7b75652e288ea403b7633ba719d9a2 |
| live.m3u | 34681 | e77fb31dabf57857e4b614a710a7932df77bf40b0c8dd1d66f8188a5266e7699 | 2046677c323345f3286d054f6b8b1bb52e871ee7 |
| ku9-family.txt | 17523 | 1a7a4edd66a02c7ac61bc9e5993c5bc26cc04ecd9025ffa27756086d96498724 | 1333c6ae438f711ac9f4e6260abaea68b3206542 |
| live-family.txt | 17523 | 1a7a4edd66a02c7ac61bc9e5993c5bc26cc04ecd9025ffa27756086d96498724 | 1333c6ae438f711ac9f4e6260abaea68b3206542 |
| family.m3u | 33884 | 96245f596a53b9a2a4e546b2a3641e79d37ea4d53c3347ab86e06533e17ae087 | 0f960fe64d9d49e62aea1eda7a565fa57091c635 |
| final-publish-report.md | 11215 | efd809fd6c4149db3fbeaad37ff83f46948f7d6efb541198e5145035a40bb6d1 | c0c65d2e7a00b47c189c0a654c45bc050ad865fd |
| coverage-report.md | 2200 | 692beb549f9b9c4d58b28c2a11065130d1d0ce6a35ef28b6162d8b9e2d84afa9 | 0152767e55c4ee783edb58f78fa503ed8d19da25 |
| quality-audit-report.md | 4700 | a754c8651550e5fe535e00a7e8747632968b648ac0ee30251108e803426f2e95 | 15d5d07d882be7574a857a09bca31c4b07349204 |
| publish-guard-report.md | 1516 | ea49e50211831fd6b533b949090349a639480b1dacbf0e58fa85fe7aed513046 | b1745c3d29d45dad101616bbf71d140f548d5482 |
| published-recheck-report.md | 29497 | a1753ec0c63601af334221a22d9d36c88ac5d9be64dead53ee45aeec88b2717a | b988b6f179362719287ce99d4f6f892979a83bb6 |
| source-report.md | 8151 | 0c73feeb925208c706ffdec058b877cef3a92815d4adfa81495ba25888bd5a77 | db57e901b51364757f2ef3cf1ad2e028691f2091 |
| check-report.md | 8151 | 0c73feeb925208c706ffdec058b877cef3a92815d4adfa81495ba25888bd5a77 | db57e901b51364757f2ef3cf1ad2e028691f2091 |
| curated-report.md | 1853 | f2f6979ddb62aebc2148b3df06440f498d1eda31ac31c619a94911901ad8fd5f | 7b7e4969c77e923f44742faddcb8742291a4c029 |
| sources_status.csv | 4182 | 6c8a8062e6ac27fbf3b53c852b1dc827b3f0967cd1058aac0de11f2b9103ca7c | 3df7e2bd843fff38cd6513776e222922f1cb6825 |
| tv-coverage.m3u | 48723 | 3d802aa71e9073adc7bc6d4458f1da59ffab07fa9ee5cf2e0c1f58b7e7f71672 | f9da300c96b8f524f53f814ffc76a2c890a11c6a |
| tv-review-report.json | 16880 | a33a1861abc5493c9eef950027df422614a7b95cc65dd278e08a673784963cbb | 64dac54ca5b9f550f8ca5e371b81f856e06cc4e2 |
| tv-review-report.md | 9725 | 2ff963ad6170e6930dc430773bcb7cf9da401c2d78b901d684b8d3ea1a569db4 | 8594fa957e10e4790a868fceb161aa5e5cab46ac |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
