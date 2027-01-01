# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 375952
Unique payload blob bytes: 291882
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 50966

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 25483 | aebfd9ffedbf012ab7112c9319ad989a7bb76baf24a2d034850b030ae5ce34dc | 0fdd5a13e5171f2380117db736b8885314bbcafb |
| live.txt | 25483 | aebfd9ffedbf012ab7112c9319ad989a7bb76baf24a2d034850b030ae5ce34dc | 0fdd5a13e5171f2380117db736b8885314bbcafb |
| live-verified.txt | 25483 | aebfd9ffedbf012ab7112c9319ad989a7bb76baf24a2d034850b030ae5ce34dc | 0fdd5a13e5171f2380117db736b8885314bbcafb |
| ku9-live.txt | 25476 | 7c616c3b9aedb436a728c0332cab70ad61572f54e473fdaeb9748cda12b95253 | 13586a921fe46d21ed0fdcb35e2b7181b3a84ab4 |
| live.m3u | 48329 | 55f023f1057003ed3fe0a0f873ceb166af3b0b10d1185e381a2145a6481c848e | ecee0020baeda100911ccf13f29f19345fe8e0ae |
| ku9-family.txt | 24998 | 168a6ed96c286742d3d276e890cf87bb836a4f29d43529a02b4b7abe4998ea76 | d8a7757627a97f0a6fa5a6e5d680ffde1ccb68c0 |
| live-family.txt | 24998 | 168a6ed96c286742d3d276e890cf87bb836a4f29d43529a02b4b7abe4998ea76 | d8a7757627a97f0a6fa5a6e5d680ffde1ccb68c0 |
| family.m3u | 47413 | 876b7b060ba9a09c71b5dd90be491dfc2863e3c43b6ef258d3e7178c9cc9ce88 | 3af8551e49bbad03036a35e7b1a9fbb97445d531 |
| final-publish-report.md | 11924 | 6add45575df3d29730a784320b57b9bc945cd17a0519f1c77f4c77b3f4f3e07f | 23eaa331861eca4743080d11b5c90ca5958e3273 |
| coverage-report.md | 2113 | b442a0521991c4c2f12d89aa349bce64247f38b51141d510235b8f323827ff94 | bfce1e643333ec572a3743a099e28c78502ec2e7 |
| quality-audit-report.md | 4312 | 81969b21c6f97ae4d54ddc3c99d1291b46e750440f1af44c8428523d64740fbf | 73c95fe9a7f203453e9d1d45856057d409b40c7e |
| publish-guard-report.md | 1489 | f5f357a63c4918962d80332c93e60a742b32fa46b08fea5ec342f9dad641753c | 25f548e7dd9716eef0dc79cd30374e8f2cc286f3 |
| published-recheck-report.md | 26737 | 263e4c87221f9a07caea369a612495f391cc469d2ab897cd3d919948ff129d3b | aa461f6179df69cad89a876f06aa6001386a3a80 |
| source-report.md | 8106 | 1b228c34339cfd974d79cf87107ce4975b372559cf9cf1fb5b0a4fd0cd14d78a | 1eae4ca3e8d3639edc1d6cfa808b8cf196c6609f |
| check-report.md | 8106 | 1b228c34339cfd974d79cf87107ce4975b372559cf9cf1fb5b0a4fd0cd14d78a | 1eae4ca3e8d3639edc1d6cfa808b8cf196c6609f |
| curated-report.md | 2064 | e662ce8e07abd015f8a945b227246eadb241c4e61b86de471fcd5a7d3ba08650 | db73223821af77dab1c24558b694e26ebc9d5e0e |
| sources_status.csv | 4265 | 158aaae95de934130285e04de3837346f737f59a2dd91937ad9314279ad65321 | 84e3de5968349b13a0c2a9cda3bc1b126d7fee7a |
| tv-coverage.m3u | 57845 | c9a8628ecee8313de963adc58eb057003b6806937b765692200f29d3cd80d345 | 1feffbef3fb865e0cef1cec53921a27c098c4f3b |
| tv-review-report.json | 633 | f71295f19b2249deb99a87ffc496107e1b9ca22dada5f575881bc05cb083b970 | 62cd1d192aa3d1fa8fc664077b63e2036964861e |
| tv-review-report.md | 695 | b09094a29def397c8788fec4bb8c5dc38fb0f59fb6482ac0c26c5a7e7ad2e5b5 | cd5d3dc471d6c0f86b0fc70ac0d22a6a7c273621 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
