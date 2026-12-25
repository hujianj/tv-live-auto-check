# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 323646
Unique payload blob bytes: 263261
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 35098

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 17549 | 53cbad17537f272bdd67a0557e138e044c3a389775b58c19d8847c78739b5fcd | 6d92e090a095c09632a42b23b75f7a5cc0415349 |
| live.txt | 17549 | 53cbad17537f272bdd67a0557e138e044c3a389775b58c19d8847c78739b5fcd | 6d92e090a095c09632a42b23b75f7a5cc0415349 |
| live-verified.txt | 17549 | 53cbad17537f272bdd67a0557e138e044c3a389775b58c19d8847c78739b5fcd | 6d92e090a095c09632a42b23b75f7a5cc0415349 |
| ku9-live.txt | 21260 | 8a456a1c3e3de2589b88c0e6f3a60c6dacfacad0050078b74139356f14b41e7a | a3c6cc755bbbbadf15c85895cf58f33206d856dc |
| live.m3u | 33831 | 430d46a88859e5a6a4c0af9d67844265c66417d9e367c6e163226289bca3aef2 | 7e37b9fbb39ebc2fc95c6758718cbb3f68a0adc3 |
| ku9-family.txt | 17070 | 8d30daefbbc0a7f4a65b52a7a8626981ceb3c73a74f12905e1e47de391091a94 | 3ef3173b5f31e7a321de4e3384a85833a0296782 |
| live-family.txt | 17070 | 8d30daefbbc0a7f4a65b52a7a8626981ceb3c73a74f12905e1e47de391091a94 | 3ef3173b5f31e7a321de4e3384a85833a0296782 |
| family.m3u | 32921 | 446f3801907272791f91f2dc2448b9b75189846112f5fd89f76ac8394daaaaa8 | acba3a466eea729ad9542972da9a964f74cac3ed |
| final-publish-report.md | 11294 | 56b5055e3bca19a8f5320b1186ea518b82384c1dc0c9a12aa4d6387b03428fcc | 867d24872db33d783771d7cd40542070c5d860c4 |
| coverage-report.md | 2205 | d36600273508d4213e3d231a2dd2ca6d2627eeda54c5fa9ed06563fc24e8b2c5 | 4fbb362772734b1b99af2dfcb38fc40ed97d4e14 |
| quality-audit-report.md | 4707 | 344e4936cc6541c13e91b567f3b023694a825fbb9a0de376d9938efcd8a48735 | 675d16004fdd03b04d3ba7d2b00f209c3a96caf2 |
| publish-guard-report.md | 1517 | 1e825c676528425a2fa778834aeac37ed927e6c5048298dbf360a182bd3c9445 | f5943d38d22f20af7a0723a179747274b5e8bb2e |
| published-recheck-report.md | 31989 | f5a0deb6ba9cd7baf29f180c0d0d703fa1bef6a75acfd5eda1b1bb054f9fe3ce | 6e78680ca9da659be3b4983cc11f0607c8adf027 |
| source-report.md | 8217 | a7b18d7f8ae51164e63b6ee5e5e2e68ea753483a4b040a252c01c128e1cf7fd0 | 11ce3cc8a5196c439fc8cf6c52a5d8ed552b18c6 |
| check-report.md | 8217 | a7b18d7f8ae51164e63b6ee5e5e2e68ea753483a4b040a252c01c128e1cf7fd0 | 11ce3cc8a5196c439fc8cf6c52a5d8ed552b18c6 |
| curated-report.md | 1834 | 35cf26d33f1ccb8411751738cb684d88c411dd31e9be813368724866bc2ef209 | f8c4745af86ce16c8dd9d80fb7790be8c124f118 |
| sources_status.csv | 4233 | 9283ff8124c28739ea70c1591af9efeb4e51da91a14c065de1413a2e74adeae6 | 6871c5e3f05c08100136ab02039fe5c3c58b8086 |
| tv-coverage.m3u | 48000 | e74c19fd4f299580d5eb1339814079d0280324b746f94755b1919f4cae0dc8fe | 04cb4b7c2e098e14f53a42e6b00b1daeb82a1b1e |
| tv-review-report.json | 16992 | d5df2e37ac0b94b47dd65aff64d3c4ef7012f26c0fa5c1d7aaadde76947d13b3 | c48057fc32385279ecd17816d37463008414005c |
| tv-review-report.md | 9642 | 247fee63cf30961806fe6416d1a31eb6dbf832982e7cf7d1d713b69cb736d7b3 | 2b1c204451b6689e7866b64ec3c98256d675312f |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
