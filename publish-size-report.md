# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 297824
Unique payload blob bytes: 240640
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 32888

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 16444 | 8813b90b12b00c9833298f42cc6c31a65545a3d25b71d216304f84e97a5664be | 649b573499fea43a65e8a3ab1ea341b7e3d13117 |
| live.txt | 16444 | 8813b90b12b00c9833298f42cc6c31a65545a3d25b71d216304f84e97a5664be | 649b573499fea43a65e8a3ab1ea341b7e3d13117 |
| live-verified.txt | 16444 | 8813b90b12b00c9833298f42cc6c31a65545a3d25b71d216304f84e97a5664be | 649b573499fea43a65e8a3ab1ea341b7e3d13117 |
| ku9-live.txt | 19893 | 6a934a33bfb498c51ee8d537820567e1530f5d0c08d01a79cf1d94dc2083fa01 | 67e3f15b5b24508e85d303eb4f6c26a8292ff797 |
| live.m3u | 32023 | 063742d3ccb4df37fcab7495dcb75643fc3578d0bcad8f968e206ee8d4b0a50f | c1535e06a8a2d7a8a222eca785583133233b5da2 |
| ku9-family.txt | 16117 | 8a3b23895c839537b10cfd926bdaaea9b1b71b31e3f7f5e2ecb5c850dcb5b706 | 0a2f68abb69c6815e2e7b89f20c4d94ad7f1c04d |
| live-family.txt | 16117 | 8a3b23895c839537b10cfd926bdaaea9b1b71b31e3f7f5e2ecb5c850dcb5b706 | 0a2f68abb69c6815e2e7b89f20c4d94ad7f1c04d |
| family.m3u | 31389 | 8d4ec5fd1062316c720ac52c3644b8b9118b97c7fdb56e93186158ed41ec75cc | 7cae2ab544109bcd2501db6a4cb25902a8b80edd |
| final-publish-report.md | 11351 | 6c5b2c9bf6f4d7074e805ad2085dcbbdbc319b879c05d17c9ef81bfe7fc892ba | 20b2f75c28ed8b015ec614fef66c97a8d63e69d0 |
| coverage-report.md | 2195 | 07878aecdd9697f56d0e584c2cb95057dfe7610bc4dba97c0a97b322ded7f493 | b9d3bbafd153df1e27d7dca7c44ccbadc4d674ee |
| quality-audit-report.md | 4718 | c9176920c13d07d9ed34a44e60e3332f4ca9426bbfeb5fa38608ff15243bfeef | 280471e7377b843a12b4c6c473d3ab4833b48296 |
| publish-guard-report.md | 1532 | 21cd7d7da98dd0b98ec1c94e28c646866f368521b7e636756009511bc4d3067d | a92f7f39aedcb7776502a3c3e05600d499d0aed7 |
| published-recheck-report.md | 20571 | e0d0760c9f5073659513fb5ca1b50c65a7886e6ef8d922105a4ebe6ae6e6487a | 0b6a95d797f796468f9e7e497d52de59c4c31c39 |
| source-report.md | 8179 | 967728c17f16650bd65d6e15d07bda32c465bb4e88aff1855ab3c9a38880311f | 6a56b07933c1a109d0379167a5a9dd5201f2fd33 |
| check-report.md | 8179 | 967728c17f16650bd65d6e15d07bda32c465bb4e88aff1855ab3c9a38880311f | 6a56b07933c1a109d0379167a5a9dd5201f2fd33 |
| curated-report.md | 1832 | 24e801444b0888f23cc6877d7b61c0b926804ec8981a0ddbd310e1b008c01fab | 2f0d027c4aa28af824a7423a29f76c6834b14915 |
| sources_status.csv | 4182 | f28466e0da62d180a2955f61dd99d6d3e0d28063f6c432bc2012a3784df93e49 | 4495f2503f118f6ee5677bce9998c558ba07dd14 |
| tv-coverage.m3u | 45385 | 580fedfe56e93fdf6eaea648447531a84f15fe8dcfe42df3c24b61724112f4de | cca7b77f4c21bee90e8e67c83d7f76c691b13adb |
| tv-review-report.json | 15797 | c981a682817bf9c2245c446a75dca9ceda87aa393dea2281d82e10577fcadec1 | 754872ae0e6197efd42374b746d7e6734904fa67 |
| tv-review-report.md | 9032 | d7a3a2f49fb7208c6ad5b3bfe6e7c2cf7b002fd0a93bdaab00c8b69443985bcd | 0e6b44463eba3d244c03bea7b57cb12eca37fb1d |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
