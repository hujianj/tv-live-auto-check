# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 384859
Unique payload blob bytes: 298712
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 52228

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 26114 | 6f3ed24d2eb5c51c0216546709a5ecf6f9e7ef18dff9d3bca18905f4f43be713 | 49267a79da522334bef5d7c9a9eac6759fb8ae9b |
| live.txt | 26114 | 6f3ed24d2eb5c51c0216546709a5ecf6f9e7ef18dff9d3bca18905f4f43be713 | 49267a79da522334bef5d7c9a9eac6759fb8ae9b |
| live-verified.txt | 26114 | 6f3ed24d2eb5c51c0216546709a5ecf6f9e7ef18dff9d3bca18905f4f43be713 | 49267a79da522334bef5d7c9a9eac6759fb8ae9b |
| ku9-live.txt | 26172 | ccb561d49a3c0abffbe9175d998c83762527a80ebdd19c4e2a0812b5aad838f0 | 68a30bf447d8c177acb73d9960306893834578b8 |
| live.m3u | 49516 | 903baf4d02e8653f042aa381d21c9f7c8bfb85638e48b57aa5d362a4ecc9bf9c | 056680d1ab2a27847046c48fcfd1164a20114438 |
| ku9-family.txt | 25705 | ec3c1241ab8a8d74db2b3f8e3d693b7accafcfd5ffa61bce5b563c75a0869ff3 | 0e9a961eecd59d576ed79ef718aac353381446d6 |
| live-family.txt | 25705 | ec3c1241ab8a8d74db2b3f8e3d693b7accafcfd5ffa61bce5b563c75a0869ff3 | 0e9a961eecd59d576ed79ef718aac353381446d6 |
| family.m3u | 48738 | c2d56b26de98b1894bd603d70b6040c0996c4b19519cb5b2f372133a15af4bed | ed2690dbdffe1c276ba4fe5fb7b7e5353c3390e2 |
| final-publish-report.md | 11906 | b5fee9fa610c49bda11eecbfba2136d6bd32587db29820e15c8b268c4ae609eb | 90c0f743c3fa75e850295e074717c1fedb5abc27 |
| coverage-report.md | 2113 | 40e98de061a368e533b86e937bd3db78303d7b1b6b0dc8bd69265b84702496c5 | 580bb2dfaeadc53af547e9ab625ff279d9d9f235 |
| quality-audit-report.md | 4283 | 4ef9c3ad2d0c1c7a9dab273b7caf0b92db5e80c51954615f57bb3ef06061768c | 3ac0be0d1b8c2a94d1f576d8501eb29950077913 |
| publish-guard-report.md | 1556 | a53dd93e03c9f4efd86518bc82e2d547fbafce7f7a1adf029844ac74ce67abfd | 422b575dca0d1de120f7c6fbf20fa935ce6bb52c |
| published-recheck-report.md | 26423 | 568a1789da952d1b7ce23d93daa138ea7cc7e310cf69e8615d1ec2bab66b3989 | 0e073124e88a7ee3416b56906b7a98943b093689 |
| source-report.md | 8214 | 22051779d15a45de8358b51ebff308a8d6a675aaa332d895b7f4f6450c134d57 | cf064f4b90d3d684c791a5f3bdb7f9cefeb20c9f |
| check-report.md | 8214 | 22051779d15a45de8358b51ebff308a8d6a675aaa332d895b7f4f6450c134d57 | cf064f4b90d3d684c791a5f3bdb7f9cefeb20c9f |
| curated-report.md | 2064 | 123eaad89780e4f4b98ebb0448943f679769e97a0fc8c051db1906f8d262fc38 | 1ed2ce0dcb6ed4cbc11b07f30875b20ba57616be |
| sources_status.csv | 4385 | d2e474299dca24779d60d094b807b7795bcb4bfae419e5055ccbf685449a433b | 0500750c4aaf6e593ff4b9e00ea463474de026de |
| tv-coverage.m3u | 59424 | 3e991717f4340716a909b455b46a8f5226ebad7c8fc5cff8ed7b72dac4da3946 | af6a84b5440908a2cdf08d95ed8081adfe43e8c1 |
| tv-review-report.json | 1117 | aa137ff6be9d152f1ef0bf47f1ea609306c44eec8b556768833664fef0d4eea6 | 42503b4f239bbcd149b7fcacccd8e4e82f49d1f6 |
| tv-review-report.md | 982 | e4020db699f3d8a48ec16d1298f96df3a64ece7265f37432a055d1b90e6144e3 | 5ed7b9465d0a9c7ad781442d482d14b706a877f2 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
