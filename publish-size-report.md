# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 329610
Unique payload blob bytes: 266315
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 37084

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 18542 | 7298a98370025b4f95a7d5aa06e1047dbef89dbf3ca4b51891db2a20bd4d41e1 | 0779753c9071b16576985ac4e82b62ba26bb6006 |
| live.txt | 18542 | 7298a98370025b4f95a7d5aa06e1047dbef89dbf3ca4b51891db2a20bd4d41e1 | 0779753c9071b16576985ac4e82b62ba26bb6006 |
| live-verified.txt | 18542 | 7298a98370025b4f95a7d5aa06e1047dbef89dbf3ca4b51891db2a20bd4d41e1 | 0779753c9071b16576985ac4e82b62ba26bb6006 |
| ku9-live.txt | 21944 | 9a2827b0f611ab2d1c0f645b3b58f6415e328fb42b717bc0f8db6700b4a473fc | 4474a485670d540906512a2047080662e0df640f |
| live.m3u | 35702 | 1f495264b31ab127fbfe67ce0adeb79432845a546851b541a26116d29f20e15d | 911db5ad3ac1b2e906b4c2245bc1a49bf75e9116 |
| ku9-family.txt | 18057 | 5d71345d908795bc162d4f2acb2e4763ed944e923fcdf805d55d8b3cb72a4394 | 8720084f7f4a777f7e0d42e82d6b95c7ac5bfab4 |
| live-family.txt | 18057 | 5d71345d908795bc162d4f2acb2e4763ed944e923fcdf805d55d8b3cb72a4394 | 8720084f7f4a777f7e0d42e82d6b95c7ac5bfab4 |
| family.m3u | 34786 | 54a0189f253b72b99f741c203f7579b393b9d11b1f56e018ff856f9ae76573bc | b517981d9819203b833b47dfdd65ef200fe32c58 |
| final-publish-report.md | 11185 | 819573fd480017401f4edcb31c973e02befdf69690b4cb3a014c2ec99cd12d4d | 3958b422f0af7f383c18d482d3a2b1e27c2ee7e8 |
| coverage-report.md | 2195 | a6aeade2b37374f497d3d31f6a8dc7c3e38936231ed7e9243672b343d4981b64 | 612b2638231b02fc37ff50ec553c0fa1aaa12b16 |
| quality-audit-report.md | 4719 | b8c77f11615becb9c00a30dbe5aa5bdfd8ecf7c727b442a2461beb62326e4879 | 0c11013e995f7fae938f6cea81d240c79d9aa95d |
| publish-guard-report.md | 1529 | 4e71657c7c790beacf28c45c3e231b94b1bed784eb223ce22a302892a04689af | 05efd1deecf6415f84bc94977a8518c44bc723e2 |
| published-recheck-report.md | 28429 | 29068cc7676f13a9cedbcdf99514d517f882e3bedde0111913abe79e6df2b0a3 | 31dbfee39661c2b1dca7877127ca9671d121d32a |
| source-report.md | 8154 | e983c6e9a758781ba019df5de5b66565ac1e8e3fc7a56eb1972b64598063cd05 | ddc360c33d3a2682776ded693306d0725ce7b697 |
| check-report.md | 8154 | e983c6e9a758781ba019df5de5b66565ac1e8e3fc7a56eb1972b64598063cd05 | ddc360c33d3a2682776ded693306d0725ce7b697 |
| curated-report.md | 1834 | f84533a983b9b0c783b1137ced7dadcd72aefb13fc6a68d3b03945748c6d274a | cfd4e6e678326905a838e9483d6253c9fe550a17 |
| sources_status.csv | 4182 | 5d19ba4b2e87711ee24628510abae2dd6351967ae6efd0ec93736ed229edef63 | ff44d4df268c5bc896fbaa25ba7212c1165f7e04 |
| tv-coverage.m3u | 49733 | dd4f1fb5b5c4645f74f106e23ca2b39f7d6288f6492b171583adcfb3f2eaf76a | db36bcb6facb171fae91d7e5cbcd2663608d18b4 |
| tv-review-report.json | 16142 | 361b0fd1b7c84adf81120578890aaaa93f656a9ad4d41a8b22d393db0071f0de | b31a660c4811300ddd7285e08c96151b9cbba35d |
| tv-review-report.md | 9182 | d28e9dd8324d1d93f3223f0525b5fcaf8b695c460af2d7ecfda7605f92d15854 | fd59c3d0c51ab53d72e1017ce52005a665391dba |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
