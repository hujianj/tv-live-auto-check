# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 316877
Unique payload blob bytes: 253607
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 36992

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 18496 | 4bf2dc05d9412cdd45897496515ecd0aa0f668fafdd5df1da332e2e027ef34ac | f657a40d9354e9faaa1beee9334f924269b01f03 |
| live.txt | 18496 | 4bf2dc05d9412cdd45897496515ecd0aa0f668fafdd5df1da332e2e027ef34ac | f657a40d9354e9faaa1beee9334f924269b01f03 |
| live-verified.txt | 18496 | 4bf2dc05d9412cdd45897496515ecd0aa0f668fafdd5df1da332e2e027ef34ac | f657a40d9354e9faaa1beee9334f924269b01f03 |
| ku9-live.txt | 20699 | c9937959a9e72102370c3cc6ffcaaf953b8807bb8dd644ceeeb5e13d17750b6b | c83eb9041ada43bab924a7f05c0f76ea89b79fa2 |
| live.m3u | 35754 | 2e4c5c938dea10ce57b71c5353f62a315b5581f3bdbce2c000b54d7c3262f06c | 055647ec2d254c6794531abe1ad2204f44a0b6c0 |
| ku9-family.txt | 18169 | d841b2e7e652769d128fe505cea49ce294120cc3e0707876d9e09ef682d355b8 | 7d62b99ea4577ed380e37f4add380f8f72410e05 |
| live-family.txt | 18169 | d841b2e7e652769d128fe505cea49ce294120cc3e0707876d9e09ef682d355b8 | 7d62b99ea4577ed380e37f4add380f8f72410e05 |
| family.m3u | 35120 | 5e404b2e3fadbd19f4e9793b23f39ef20988c734cef775744af029677ef517b3 | 29e39e843c460d1f2088ae75fcb62f1ff24324a6 |
| final-publish-report.md | 11392 | 1fcc2c74d086e5ebbb04b50b5f59f1ff54264a622f0ddfc23a79cf74c92bc92b | 58980f470fc548bee5b3c691b892e20606849229 |
| coverage-report.md | 2200 | c7b0d1f21a07dd728e54493cc10ff7581e09518ad922b5b2829b805d7e1f309f | b1ee7c341791b207f74a7503e2e867de119d2dbd |
| quality-audit-report.md | 4717 | 104051e31aff5650ccdf4217fc8a3b2656a6a5f0e8c7426d6457e91e338964fc | 20e741fb7b824a5efae518cda3a61018a8113086 |
| publish-guard-report.md | 1570 | 9554cd59d21b021c16086781a70253be0b117b2a751dcf8cb030ae366a5df6fd | a3cf8b5fb6ad853186b32a2ce807ae3c5cb55555 |
| published-recheck-report.md | 25999 | 61aa145aebe699ad0ebded968c475f1e4fe6608c0225db4f4c183339023abb4b | ecb37f4c11111dce4f1210d06e6ca680384d7db7 |
| source-report.md | 8109 | 494c0833ca176c447cec325a08d318351f61ec40ada87be03f6d1f09dbfd00fc | f0fe80f8657505f207d31f6cad3f7bf88019ee83 |
| check-report.md | 8109 | 494c0833ca176c447cec325a08d318351f61ec40ada87be03f6d1f09dbfd00fc | f0fe80f8657505f207d31f6cad3f7bf88019ee83 |
| curated-report.md | 1836 | 6732c2aa758bd850bebac3c06ffd6265c19a3a6922e853aee218fc615412ab9e | b3cb9bb9049fe7c1faea0e29e6b3647520089b6c |
| sources_status.csv | 4180 | 32c95c6b15300c47f6c697b11688e81a94a0c50032daeedc684cea355a562aad | 0f7aa3046a1cb7ff693714a942fd742034efe37a |
| tv-coverage.m3u | 47828 | 85db1e315e8a46bfeb3726f013b4a48cb9fdf53ed88630e22b6d77805949b9d8 | 27296c2e9182c3c3f2d0bc51622744ac5ad226f5 |
| tv-review-report.json | 11469 | da7ff835f37d4b5c74c44657770ee0e1d9a63f3c160e4ec551e679f515ed535d | 0a30367a808d20be68636b005e7a2af096f19537 |
| tv-review-report.md | 6069 | 2a41e5395a1640835e7e7d2c42b44d1451a28b8a64be277789b5926ffa533540 | b3ddc3454ff2d370cb7ef7a02c1474b96ad580c7 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
