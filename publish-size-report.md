# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 312734
Unique payload blob bytes: 254772
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 33444

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 16722 | 100eb69bbd144f118ed40e88d34520e5d2cc5532f5dcbe8da602a7c509bc10a2 | b093672297da56f345b0291b4817f13db2f28e49 |
| live.txt | 16722 | 100eb69bbd144f118ed40e88d34520e5d2cc5532f5dcbe8da602a7c509bc10a2 | b093672297da56f345b0291b4817f13db2f28e49 |
| live-verified.txt | 16722 | 100eb69bbd144f118ed40e88d34520e5d2cc5532f5dcbe8da602a7c509bc10a2 | b093672297da56f345b0291b4817f13db2f28e49 |
| ku9-live.txt | 20426 | 28b5b9a675cf7bc8eb5c29674cf014635a25ec722679c7003fde31e98aee55d8 | ade8694d4c32cb425cb9064f3ae54d971924a1b6 |
| live.m3u | 32228 | d5b1fd8beaceb64f43c82c429949cfadbe3a5700da296b38c9e8bacd5e65a724 | 4ab827623d6b7415e4c126a77af9d35c0122a259 |
| ku9-family.txt | 16363 | 32fb2411e911ae9016d7f243c1d4135ce21db8e6eef9dd55a534c9b373a13179 | 0009d371209729879ab487b21247f9dbe5cd52d1 |
| live-family.txt | 16363 | 32fb2411e911ae9016d7f243c1d4135ce21db8e6eef9dd55a534c9b373a13179 | 0009d371209729879ab487b21247f9dbe5cd52d1 |
| family.m3u | 31562 | 1caa916780d77bfb23a973aaddf61ced42d0e4af48000f1d2315d59f6660dd7e | a125ef95f0be091ce1b0745ceb1aa3dd04653a2c |
| final-publish-report.md | 11705 | 879bbdd850f23e65a70e19acd11a17e1759aa28ce66c9178ffc698a034146c33 | 4f2d9d561ad728df864d774c238eb51b41a621b2 |
| coverage-report.md | 2210 | 00683c0aa2b679201cc867b20dc8da439a3be8f84daf75b186a07d1942e1de08 | 13c9b00f91424d960217f8c336fe849a9ccd89a0 |
| quality-audit-report.md | 4732 | 92bdac51a4e2e909f7b37c8c9fef948e2182b980874ffec1a5278fd79addf387 | f79cd7c425792ea6d1426c1d8ef85bf28634a819 |
| publish-guard-report.md | 1501 | 810e251e9132824f17e37634ae10380265145e6dd33b010f64716dafe3bd89e5 | bed76de76e17fb645d4f4849cbf15303a44ba7ab |
| published-recheck-report.md | 30284 | 7cd26857bd2da0e9b41698af3538e2d87e58c0e0d20e2d05212a2d1f6f599832 | b8c0c6e358e0107aa79e936220bdc7cca72398e7 |
| source-report.md | 8155 | 23bfa2a5465b4ec175dff04b6633d42d199d669a3c8f7c0c87e9a22e65a883b3 | 4ccf269033f1c8b5bf077c2fdffd6a0334f1c2e8 |
| check-report.md | 8155 | 23bfa2a5465b4ec175dff04b6633d42d199d669a3c8f7c0c87e9a22e65a883b3 | 4ccf269033f1c8b5bf077c2fdffd6a0334f1c2e8 |
| curated-report.md | 1834 | 142c150578e23215b57987c2dbe47e7a76e9562edce8d0c3fbe3ba8b649b147d | ddb8f417f4ced265947285c4c7c3c2b5592f61f0 |
| sources_status.csv | 4179 | fc7cb2d53789a3a299ebdd13b7c5357e3f5ed81099982aca10d512daada2a767 | 0afae42b8629f5d1299ee25eb2a472e99a72b2a3 |
| tv-coverage.m3u | 46081 | dddf14f4a486c8fff4cc27b09e91e19290c046367b8c85a9b76b2fbd1b1b13f9 | 4a390088e6902db2f5908cff0e4df9469a51dcc2 |
| tv-review-report.json | 17070 | f2a4f4851fae79c9e0ea1e734def35cc024317fd39d486fee6a1362dae4b64cb | 054f6d77dfa1df45a84d3edd0c3d0814c894e7fa |
| tv-review-report.md | 9720 | b9d97e1569bdcdc78b2127ea6263ceb60b7e69982ad90d8f3a5b4e7eab177249 | 8dabd51b361c14d9925a22dbf768ad6508d724b6 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
