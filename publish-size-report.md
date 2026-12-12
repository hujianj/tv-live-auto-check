# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 312256
Unique payload blob bytes: 251443
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 35430

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 17715 | d03cfee259fe4d815d30e62d00fe26b8d05f036acc9ce8fb87d0272d3caacad9 | ba8272494859e83b05c4ea3d1c4844ddeeff9647 |
| live.txt | 17715 | d03cfee259fe4d815d30e62d00fe26b8d05f036acc9ce8fb87d0272d3caacad9 | ba8272494859e83b05c4ea3d1c4844ddeeff9647 |
| live-verified.txt | 17715 | d03cfee259fe4d815d30e62d00fe26b8d05f036acc9ce8fb87d0272d3caacad9 | ba8272494859e83b05c4ea3d1c4844ddeeff9647 |
| ku9-live.txt | 20534 | d47847e2ebd5f8decc4e6aa5f1ea6457b6588380c1dabce296b4fc33b262f94e | 986349b9b6ced3e61b049cc6979ed8487179234d |
| live.m3u | 34173 | 3bf5bc2cf9d8c8218ccf5e300e38a7bdccee8306d99eeadea51d6b15b3c2caaa | a11bacf9921e60bc107bd4d0847182ca34423b29 |
| ku9-family.txt | 17230 | 781200797e9ddd53619e341c9891323cc8d3a5432104b7f54ddfea31d9ef577a | 9590b3eedbb4de0664f19d48af4f19d4ec282013 |
| live-family.txt | 17230 | 781200797e9ddd53619e341c9891323cc8d3a5432104b7f54ddfea31d9ef577a | 9590b3eedbb4de0664f19d48af4f19d4ec282013 |
| family.m3u | 33257 | 96cd96858be484b9665df67c9122400e07ce2f191cdce1c105acc57d176b7dbd | 22044debb4703e134a90dfdedf007f3340a7b19c |
| final-publish-report.md | 11228 | e3d492dbeb5d2f8a382bbcfd1619c2d0044de72cd4dc8f69843512a313e0421e | f84c56b5a6734b7424ae1cb8cd3ac979e12df3cb |
| coverage-report.md | 2185 | 16aac93d9c12ed2ed8e24aeac55ffe1186c9a64989febf3e7978dab245aaf5d4 | 04a16a50ce73f51ac13a30f73ae08d737b662aed |
| quality-audit-report.md | 4716 | 8b7124561139cfe2b15db40340c050275787b30c294c882c8d828d621d6c9482 | ff42254d667e50cf4a397d61c712a128fe9b5759 |
| publish-guard-report.md | 1537 | f10df50d8d0743b9b29bd5e0e5c532868c747f42e6b857822f3f537184a1e693 | 53d886af3f993435ea5cad400ab09e108383397d |
| published-recheck-report.md | 27282 | 6471c885033516a8fce34364fb9776057f68a765c846d260a2d6737570ac9889 | cad46b563b5a5dd55f62014f057f84ad77026e48 |
| source-report.md | 8153 | 32792d4cbf2d459e528c36913dcaf45dd094d82010dae2d6a53341f21ce9ff31 | 88a0a5c0fbc04bca1ee48bcc14f3e34a31f7bcb2 |
| check-report.md | 8153 | 32792d4cbf2d459e528c36913dcaf45dd094d82010dae2d6a53341f21ce9ff31 | 88a0a5c0fbc04bca1ee48bcc14f3e34a31f7bcb2 |
| curated-report.md | 1834 | b62f4313aa969bf407d935f4e43edc389864b1b1763a21651f9209ce48c72033 | b728446f2109cda18f437dc920923c4ea9f784ac |
| sources_status.csv | 4183 | f002d31969e9791b5c99276a41cd6dec5b18f41896665687c825de11517da7ef | 73c30193dd6f7b3d64baad389dcfaeaf12a18034 |
| tv-coverage.m3u | 46687 | 193befa4be0531224a898f6f6408a4c44e46b426802d0c15614ba418db3d3eae | bced34d2ce0ffe1b2ac1128cc0a58c479d2590f3 |
| tv-review-report.json | 13162 | 796e6a68a791be9e6992c5c3769e10109aafa2a6c2c33c098c44bedc9cafeb7a | 840a138d580c2f50bbd67dec0ee076d8f1de218e |
| tv-review-report.md | 7567 | ba04abb63826f0fe776787a0613ebfba5ce51536e838d4d85caaa0afb51fc071 | 291e866a2a6cac73ae1fe4bafdb14560854143f0 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
