# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 302495
Unique payload blob bytes: 245712
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 32606

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 16303 | c7196d1bd30092d02b6450890435c4ae3736303ed310793461f42349679ddc1d | 317eb53847885d885a90c9708949cd252c265476 |
| live.txt | 16303 | c7196d1bd30092d02b6450890435c4ae3736303ed310793461f42349679ddc1d | 317eb53847885d885a90c9708949cd252c265476 |
| live-verified.txt | 16303 | c7196d1bd30092d02b6450890435c4ae3736303ed310793461f42349679ddc1d | 317eb53847885d885a90c9708949cd252c265476 |
| ku9-live.txt | 19554 | f59522c98a53ee146edbc3ee826055a0112fc832e18d4b8133939877d7495048 | 31bf64be648a9fe11b17adc43529871b1f93a757 |
| live.m3u | 31642 | 6c7f6dc3fdd90ddcffaa85f9fcfca65af9301e1cf5e0189e1dd3b6914cc0b4a6 | c9f39ca5b199fb630de5d7738b5fc0f533aead95 |
| ku9-family.txt | 15976 | ab04753f230db33b3b65c65f2356ac70741a10bcc56e3e5974e0e70a69060bfe | 0a3fc260db55e907b51d0c44617538e3efcff076 |
| live-family.txt | 15976 | ab04753f230db33b3b65c65f2356ac70741a10bcc56e3e5974e0e70a69060bfe | 0a3fc260db55e907b51d0c44617538e3efcff076 |
| family.m3u | 31008 | f2db0c58f8da5c8782793da39cd7155572ef2bcb28464ae5dd7ccdd0ff258655 | 96250f11b535c798cee2ada0085c1919f4c9c0cc |
| final-publish-report.md | 11239 | ffe56125179a78205d2790bc1a7c3d8b02ecda60c590b2a18d98dbd54caded38 | ec3d2556cf5e8846247fe18cfa0069118e11e493 |
| coverage-report.md | 2195 | 99728c506d9cd8f3a6a4d3ac6d82f857230a894917a03c1f8bc4156ff5cc49d8 | c6d18f32cc07ff8d3491ab4f02797a47eb4f3cdb |
| quality-audit-report.md | 4694 | 45911955d23a2bea6485b22af54cd71ebd64d7befd270928e305eb1161194e57 | aad39cf165ef6b057c8455cb206720729370de14 |
| publish-guard-report.md | 1510 | 64f142dc5d42026ba9eeef88d34ff8d0b82801b24aa605e448c7a2cda0dc7e63 | 84103630fc13622eacca995e731f24425f4f31e9 |
| published-recheck-report.md | 29073 | 167d883816486ca6c78132354ca66431373a086c1a7e65de29e1654d57c502aa | ca23e9905d25e35a05dfea27eedaf59eb1d64474 |
| source-report.md | 8201 | 8c0ebb1926bb9f1d8c38fb6f2c2cc29fefda56a52b3febbefb064f4e69634760 | 255180ce61117bda87bf0f6112db82e4472e79d2 |
| check-report.md | 8201 | 8c0ebb1926bb9f1d8c38fb6f2c2cc29fefda56a52b3febbefb064f4e69634760 | 255180ce61117bda87bf0f6112db82e4472e79d2 |
| curated-report.md | 1833 | 6d0b26f0c1f52e314ca6d0d950b6bcd1fd46f06e9bdd94d0bfc68ec2b2fe1b0b | f36a876c92e2045bc2189fb34c23bbda1995998f |
| sources_status.csv | 4242 | 44805b31f72e725c928e671c49ca8f965eb02fc5348cf2f15736b0f465772445 | 262455805b051a63087290866f370d8b554e587e |
| tv-coverage.m3u | 44604 | 45943f36e742962b2955c118e90befd84fecd629ecab6383481693f0a836b9ad | f598f6163bce71e0363f54c3c491002a3db36d3e |
| tv-review-report.json | 15104 | dc0be60eb2484311ff2e3ede63d2f26b6a487518d9f8f67b712416a397855104 | 24cb1d9e349f6bab7b40bccae1796dbf828f02f2 |
| tv-review-report.md | 8534 | e79b2eb0a1a8d2cd2c74b871b64bd71c785d008b0259efcbe576a166d62f4712 | 8a4d417c2c1d86ed3de33a510195143351b155f3 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
