# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 312540
Unique payload blob bytes: 251982
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 35174

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 17587 | 0f57c626b97c24ab051a4a82327d794aa771ad035e170582d0eff22b0c8679e8 | 6e60932d338f1f3e513566df288ee49ffab49e28 |
| live.txt | 17587 | 0f57c626b97c24ab051a4a82327d794aa771ad035e170582d0eff22b0c8679e8 | 6e60932d338f1f3e513566df288ee49ffab49e28 |
| live-verified.txt | 17587 | 0f57c626b97c24ab051a4a82327d794aa771ad035e170582d0eff22b0c8679e8 | 6e60932d338f1f3e513566df288ee49ffab49e28 |
| ku9-live.txt | 20610 | e712fe950787b9e4e7b5428b3600b769b0852c567eb919c3b4376b7facdcf6d6 | 174e0a6569dc562742638b2c9913c2bb00690442 |
| live.m3u | 34219 | 042826731bd3ddc235b5fee2a4e0a66ff023c644d3c3065cfe8730866e2d69c2 | b12c27393e58fa291ff7826b656485f36a3d1f73 |
| ku9-family.txt | 17260 | eae7ba559f2c53acffe07587dbed7804c6fcba74f29ff459d407cca8721f224c | 2e38e05b802746a7a71db64d977623e1452cd095 |
| live-family.txt | 17260 | eae7ba559f2c53acffe07587dbed7804c6fcba74f29ff459d407cca8721f224c | 2e38e05b802746a7a71db64d977623e1452cd095 |
| family.m3u | 33585 | fb6cf1d14cca4bf6c32c5a00cc5e804b6c21e7e71b6e3cd85c72ce3542914dd5 | ce79ab452341050b35189383b5af7abe362df9f7 |
| final-publish-report.md | 10821 | 343c4ebe625dd2cf0a519a72d234070b080d1386cc755da961ec905f3be79f9d | 04656163ac307314e8876ef6e514aeaa484326fe |
| coverage-report.md | 2185 | cac9a0ceb4c1dc5dcf3ecfa6f924ca5c228d1e8947daf15a5ad4676f412c2d3a | 4a47eb43115141b3a736ba73ab5b6f08b67d1c4e |
| quality-audit-report.md | 4682 | 33bb6b1d24545e8cb6a568ab052b65f09dca1ea0f4c9ef7715ba0e80632e40c7 | f9931a42d243f00706327e633350c938f6bf0c36 |
| publish-guard-report.md | 1517 | cb28000cda0c0c3c086a7bf46c9b6f65212bf328d3a5152e34a5d79a3c3cee34 | e20f5d7fdf34555045dce336d28104bff66c93de |
| published-recheck-report.md | 25649 | 2c60360ecf072dc97b44b819ab06049ed7b63c4683cb568ba4a6c57a46755a0d | 6a350d21377cf456cd11193351b8a8ad999670fb |
| source-report.md | 8124 | d3dad4b6376c83b6784a0a936271c42283cbb4d2f40dc0f6182cd7ced2bed9ac | 8ffe55e1630d9b04b609b5398c955c2ce7d6f936 |
| check-report.md | 8124 | d3dad4b6376c83b6784a0a936271c42283cbb4d2f40dc0f6182cd7ced2bed9ac | 8ffe55e1630d9b04b609b5398c955c2ce7d6f936 |
| curated-report.md | 1834 | 5d9798c643bf56c0630c28c9ca5debb35aa9c27a1adf81f38263d533128dba33 | 9e5037c2d46c5eb2b243ee933cf08f65e5720cac |
| sources_status.csv | 4182 | f4d5ed18d4375e22b29ed0807ae41d2d8457224100bf5a58e5367efc9e9fce2d | bd968d497ba4b3396655144e619b9899a4cd809a |
| tv-coverage.m3u | 47182 | 44d9e4c02b12a20202c27d68beadb3c56834a5f919babdf4fc962d0c555dcb4d | 3e81477618c5c4f42ec53b2dde65d6a2f02e8a17 |
| tv-review-report.json | 14265 | 69dc298629cbc3d14f7a14e3a8a8ddbbbe5c5f0f2e763ca7f4b0d57726a5a67c | c70dda93478fc62243ab2a40dc201ec55483c350 |
| tv-review-report.md | 8280 | cb78cf7f6e365a33a6676a42579c59c37ede0723426cf487d291529eecba5d1f | 7ce23338870c02db07134f437380e9cfaa688e90 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
