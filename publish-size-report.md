# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 296732
Unique payload blob bytes: 239686
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 32786

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 16393 | ca21d850b3a3f3519901af66d1eebda7bb8d98b98c651be0cb2f59c072fe253a | 51088da049b860cbd15dbed94b8a8811b1bbcfa0 |
| live.txt | 16393 | ca21d850b3a3f3519901af66d1eebda7bb8d98b98c651be0cb2f59c072fe253a | 51088da049b860cbd15dbed94b8a8811b1bbcfa0 |
| live-verified.txt | 16393 | ca21d850b3a3f3519901af66d1eebda7bb8d98b98c651be0cb2f59c072fe253a | 51088da049b860cbd15dbed94b8a8811b1bbcfa0 |
| ku9-live.txt | 19416 | 46b1eab307c9335a185cb848a4f8720993b163b3a9f57175721fbc1ec13d9682 | 61d706f446c7dd4d3a52f13bca7f655dfd0d87e9 |
| live.m3u | 31936 | 74c5feae64285b49cd40e941906fae27ad0644374495d29cecd312f9da457a98 | c889bc5b07a3b12bc6eaee90ad32d55dcedd2cb2 |
| ku9-family.txt | 16066 | 7e7249d57b046278628fcc260bca58e9da1434b2bc143ca4dd2455494bcca36a | d35d2140bcef3c8b1804cad68ce1eaf5047bcbd6 |
| live-family.txt | 16066 | 7e7249d57b046278628fcc260bca58e9da1434b2bc143ca4dd2455494bcca36a | d35d2140bcef3c8b1804cad68ce1eaf5047bcbd6 |
| family.m3u | 31302 | a0fab09190e9aa340534091f9fef66625399ae57e7ad34526bbfe28c5f8ab9a6 | aef87c4779b6cc14be6de2a1dbea34380b2c6c46 |
| final-publish-report.md | 10970 | a4337adf628b379cf6c6012ed9766817a15e62b2640ca9f93c04b55471e9f85a | 6f6f8b83db78ca9e36af77121ccaec722af71c9c |
| coverage-report.md | 2185 | 2dbe55eeea4d98cf3bc3e29a3d05d27e355b2dde371a36581c4798c09523d21e | 498ad75ca3bb08e433a59718b0476dc7148426fb |
| quality-audit-report.md | 4682 | 410380a48215d294216a16a6fb65787b812b2beb0b50f5d4c56ed951059766e5 | 890c0a6a70232b28ac178d949020c47dc1b188dd |
| publish-guard-report.md | 1519 | 309bdfb68705277b2c4ad284a7e6df1ebe6ffbb9982146f43370a30f1390a22b | a22f3a6a46a0c4caa6fb0cf1017986f64174c0d7 |
| published-recheck-report.md | 23210 | ca5324b1328c85633a19b03f3a8f9d193bb5996127efa46c912055151cf0d2a0 | 1d43e6d2b613bcb1598baffa6afb6bb4b4bc1901 |
| source-report.md | 8194 | d4e08e4292fad41572b78dcf492808545c40c88dcded5ddb8f29d19b3c36fd4e | 67f8b3515ae41790f52555deb2dfc499d88cc8f8 |
| check-report.md | 8194 | d4e08e4292fad41572b78dcf492808545c40c88dcded5ddb8f29d19b3c36fd4e | 67f8b3515ae41790f52555deb2dfc499d88cc8f8 |
| curated-report.md | 1834 | e29be898effaf9eb6d0ae7f187af7aff58773ca62249c65ecd1b4c8cd3d72bcb | 608b81cd8cfcec422143a4cee0adaa34570949d0 |
| sources_status.csv | 4243 | 07bfbf9f3e7f50d2cd4d785441ce45264d48334d393802660efb95da97f2ae2f | 77ccad609c93d427bac88013c3ee5b3b271bfda2 |
| tv-coverage.m3u | 44483 | a95c456b8cc92cc651faea44b058f74dfc76f0a69ee7b74f1cd4b82b2dadd7b8 | 4a1777c5e6f36ce45597d2a257c30a173ae4446c |
| tv-review-report.json | 14619 | 72b7d2764a9a397a5512daa37013c736d8e90e3cc9452a57313c5da4704d4e7d | cfe5e9b10316aa432334f6ed3cc4412e8b1db9f5 |
| tv-review-report.md | 8634 | a053e39c49e0a0d32ffa130929fd08575ddeaab22e3c2ef9ddc6d4507f18edd6 | 0afac86036dce674b4f9426176618ba67d65cacc |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
