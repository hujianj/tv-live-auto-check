# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 302217
Unique payload blob bytes: 245749
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 32526

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 16263 | 8b44421ec495096e3c6c96538cf0da73a8125a620fc143a50911d41383d9f6d1 | 4184f6dc46d04e9669fce2ef47c270e725aa5302 |
| live.txt | 16263 | 8b44421ec495096e3c6c96538cf0da73a8125a620fc143a50911d41383d9f6d1 | 4184f6dc46d04e9669fce2ef47c270e725aa5302 |
| live-verified.txt | 16263 | 8b44421ec495096e3c6c96538cf0da73a8125a620fc143a50911d41383d9f6d1 | 4184f6dc46d04e9669fce2ef47c270e725aa5302 |
| ku9-live.txt | 19375 | 04e2b89220dc606344682894030ae464773e0074317431a803acc45ac2940d91 | 90d6ff8738171b78e1efc4d2198dac3e2435506b |
| live.m3u | 31328 | 647a20258b5da9f1c2eee342089a00235bf1ca006a66c4ab701bdf5377955d0d | e0aa8ef854468abc6bda0fc504f46e0682202481 |
| ku9-family.txt | 15778 | e576f99723afa6cb26b9913bc457da3eb198904abdf4a6db4d823e706f7b1e07 | 56bd36e5f8aa9f14d06ea44b68b3bbed1b8715d6 |
| live-family.txt | 15778 | e576f99723afa6cb26b9913bc457da3eb198904abdf4a6db4d823e706f7b1e07 | 56bd36e5f8aa9f14d06ea44b68b3bbed1b8715d6 |
| family.m3u | 30412 | 97a6da1f2618898cc0f7a10ab06595fa62f4de493e29d850ec0fa8772249809b | b97e755b20c0ebc86277e0d2fcd88a28fccd5c6b |
| final-publish-report.md | 11364 | 0bfa7b6ebc4e4e46b7c30f81542d0b246c38e3c5e1fc383771042b8ed5000b6f | 1f8e4f376891c3a76d162b82c0657db2024c19e4 |
| coverage-report.md | 2195 | 630c0947baaf7dfa8819aeb90ad573cba521c1d8617aab98edbfa1a6582444de | 4c28bc014c298b98fcb89906980d05a61c7601d2 |
| quality-audit-report.md | 4707 | af296f203dae68235cc6a48a5c081283a6b08df089de81eb2d5f0ef3ac40c8ea | 08368d27e35e5a08524b946ccf0d2b194327fe1a |
| publish-guard-report.md | 1535 | ff47c725575bda5556c9dc53db294841a8fd7370b37d9163dc2d74a28cb4a55c | 3f74b971b10ed898c3a0619d5706439a0b2fe807 |
| published-recheck-report.md | 31712 | b6b585568c8ac1eb42d159fc190b44604e624b769012d05866fd5ce9992e0e1f | e280e29d64a5a0526de114dd561a1dd01c70a9cf |
| source-report.md | 8164 | f0bc2fff69d0ecfe7ed099ad0e52dec34a74234f44c27294439cb3b83010aad5 | c7bab955e1b228c388533d59c489c7a2db74326f |
| check-report.md | 8164 | f0bc2fff69d0ecfe7ed099ad0e52dec34a74234f44c27294439cb3b83010aad5 | c7bab955e1b228c388533d59c489c7a2db74326f |
| curated-report.md | 1832 | 79bbd28ed78a39e63a9a074dbe16d0b78cc96c0b6eba91b091eb61745253b896 | 6b52d39bab6ea50859123d6bf1a3ce0baba70e60 |
| sources_status.csv | 4183 | ef5e574beab689eb10d7883a1531232176e3976c98e697bd3e4e8803ca923ae1 | ada337693d56ab1030057d6c920b6c8b5fc8a27e |
| tv-coverage.m3u | 43829 | a4021f291ab35e5dda9cd714631e2ffcb9f4c5ae5d655c646c59274f48062c5e | 619daf9f5d8ad9d7c73c918be26b751f0011b30f |
| tv-review-report.json | 14626 | 2e4b470f2c0b4408536bc784820929752867f21d8d0b160984a4ddc768dd2b7a | 3459a0b7c2c93d800d342873f60e08825766beea |
| tv-review-report.md | 8446 | 3e4478eb8ff7ea9489d221a7ddeb22913afded528d3fd1ecfdb6d6e4df668391 | 6d5a9f43a60e6df6c9bf1d18d8fc9d1be5a020d1 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
