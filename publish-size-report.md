# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 303431
Unique payload blob bytes: 245735
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 33280

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 16640 | c762faee347cceccc4ea43d7fe99c33a9d6d6c9852cb1cb1145ad82f9463e2c5 | fd331959f368052c34db4cf0696bc25e265ed89d |
| live.txt | 16640 | c762faee347cceccc4ea43d7fe99c33a9d6d6c9852cb1cb1145ad82f9463e2c5 | fd331959f368052c34db4cf0696bc25e265ed89d |
| live-verified.txt | 16640 | c762faee347cceccc4ea43d7fe99c33a9d6d6c9852cb1cb1145ad82f9463e2c5 | fd331959f368052c34db4cf0696bc25e265ed89d |
| ku9-live.txt | 19128 | 446ed26de74d24ef3dbb46065f7c3b0615f82aaa058815001c2ae70f368265e4 | 2b2f0d2967882345e0d66da9258eb2e4b199896e |
| live.m3u | 32094 | 83ba6ad4db9d8c29ac344ee573e75f556e5c3510e96de5ea5a983c528141eb67 | f56c70f1b73c89669b9b0791ff3e4b5f6adbc8b0 |
| ku9-family.txt | 16237 | b66cbcde9789fab23aa8b203b0e18f7233b73cd3b8741c24674c6ff483854398 | 09e4f3d155e5ed6f1b868810a2b1c16fa180cb2b |
| live-family.txt | 16237 | b66cbcde9789fab23aa8b203b0e18f7233b73cd3b8741c24674c6ff483854398 | 09e4f3d155e5ed6f1b868810a2b1c16fa180cb2b |
| family.m3u | 31322 | b5e92cbbc71685da9fb8cabecb7effe1f1e5afe5a1bd1475b93babae2c837937 | 97f62dfc332fc7180dd339b24550c7726d288fe7 |
| final-publish-report.md | 11419 | fb29acf98834747efb28cbe9284c268f28d3a971a6a592197372c6038985ef9a | a8b56643d6bc4439c0922b332602aa663766568e |
| coverage-report.md | 2200 | eee6c26f69ec80c5f39129325c5336faf794948f88f57ee89d4ea082d419b1e8 | 1e837e3912cabdf62d21ee46285beaf542d21903 |
| quality-audit-report.md | 4705 | cef60c8e19b5bf9daa59198004eda4256909468ad7a760077e106d28c23dab50 | e2f8506a1a036d8ef59c101e56554c8fc3ce0509 |
| publish-guard-report.md | 1530 | f3f337cac248740ff2ce489f204ebcc434c1bac9aa800df7f90dc2321c90c738 | 8162973cbbb07e4f964f5038f8d02a2a5ea1eeff |
| published-recheck-report.md | 30940 | 141cfc1f621fc8e2ccb63035848912cca0c9e1a16059daace8bdcd8a953a276f | e8ea494112b132555af454a650149e1551e4a747 |
| source-report.md | 8179 | a4fe9f456e59331a21c6508df910ed5dbb6eee6e352d13e3cec09ae836fac786 | e2068528b0b95aec127b54dcff5dbc9f2e67beb4 |
| check-report.md | 8179 | a4fe9f456e59331a21c6508df910ed5dbb6eee6e352d13e3cec09ae836fac786 | e2068528b0b95aec127b54dcff5dbc9f2e67beb4 |
| curated-report.md | 1834 | d52ac21a927a8dc4117b6b31ab9cb682eca22dc9b2f0ce80d52a0636b7504203 | bc554f9f63954ae601a7b1b1c663944f2c03ab84 |
| sources_status.csv | 4240 | 3dbc669ab62f3d4d48b99b27e34500b951d574b7e7e3c5d994b5312050ecc4c9 | c9531d2f5fce91ac9dce8cee9f6ad6001ef4d22c |
| tv-coverage.m3u | 44147 | 56f70091ff706222d3e2b1e809af829d71687b5be270da17c4acbef05e38b4f2 | 8a2eba2dd3d06fdce2c06e7f10f7b7bb17a92922 |
| tv-review-report.json | 13650 | 980d6fba1b89af075ad90d6dba14525af10a0345edadf8869e183835200cbd29 | d54a17d18a71adcdcdb1e1d9a25e940dea3b9150 |
| tv-review-report.md | 7470 | fa21df46e61c169486881976b76d588ac142dd65db18f7612c714120727f369e | 0498ea7dc25a8268ad629ec6b1f69923477df81c |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
