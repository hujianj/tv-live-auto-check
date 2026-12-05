# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 321847
Unique payload blob bytes: 258440
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 37150

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 18575 | 412bde5686fb7d8dc2ac8ac964d733b66f2a9e66b921adf9daa5f964b376fab5 | 42085fadf64a3ce467781f9859cd2342590b1392 |
| live.txt | 18575 | 412bde5686fb7d8dc2ac8ac964d733b66f2a9e66b921adf9daa5f964b376fab5 | 42085fadf64a3ce467781f9859cd2342590b1392 |
| live-verified.txt | 18575 | 412bde5686fb7d8dc2ac8ac964d733b66f2a9e66b921adf9daa5f964b376fab5 | 42085fadf64a3ce467781f9859cd2342590b1392 |
| ku9-live.txt | 20779 | 2857eab41378b56aa2cebf7b8680668b25c359896ca9d3716ba4f5c7f23fa875 | a5b2151366ee8ec40cf8bb049c49ec6d2a281073 |
| live.m3u | 35893 | f39bc2bf813f15f1ec96c97de5998970aec63b6afcf04d3cb63e6d29f308a7f6 | cbfec7d1e929431191f9d835f0f9a67624e6c0a5 |
| ku9-family.txt | 18090 | 249b1aa1c3d3efaacc958ec3e3185cffdcadba2e36a40bdde53373b4d17d98a9 | bc2bbbbd45a44c662653936162e364120d31910c |
| live-family.txt | 18090 | 249b1aa1c3d3efaacc958ec3e3185cffdcadba2e36a40bdde53373b4d17d98a9 | bc2bbbbd45a44c662653936162e364120d31910c |
| family.m3u | 34977 | eccacb2643f2a1c2e861c4f8b20f4422170ff24d5321008f1af71c738920246c | e39fdce7aecbf224010120f1bb27b31f4c1db84e |
| final-publish-report.md | 11278 | 69ab44fb5d2d96365f3f649d4c88b1198523750e091ae08317e11da9ffb9360f | 3ce6a7631408ae122673322fbbca20b133a567be |
| coverage-report.md | 2200 | 744078f3e02bfec2712ca5379b4b9b74247324f0a80718ad2c92fd81a9601523 | aded59d9131c6d79cd2635095c5d210df644e738 |
| quality-audit-report.md | 4710 | 2844c1770ccfbf06f0f405ec29d314f5f0beca3debd3ebe5bf13c3c35ac00983 | ab3a6190a546d124313e444c14052cae19a68de5 |
| publish-guard-report.md | 1566 | 774ddbeb2dc2669fff38072058f38ea88d8af6d0410d7f64098a892e8e67e9be | d40cc1dc2892ff678b199c4c7346fd0d67b4e788 |
| published-recheck-report.md | 30441 | 327ecf56768310260c886437bdb9216d0c0dedb5c53612cfa37d76e4e6acf463 | e2e004813d5decd0d3848ea1cdae08c11e10cd6b |
| source-report.md | 8167 | c02f945949c797908f76cb167f08ab2d001f91265faa8708a3147f452264a095 | 96aceaa6829e55c4c86557475fd838b885741c22 |
| check-report.md | 8167 | c02f945949c797908f76cb167f08ab2d001f91265faa8708a3147f452264a095 | 96aceaa6829e55c4c86557475fd838b885741c22 |
| curated-report.md | 1836 | 2d83c2480e47ed67f8d616db83512d35f0d0d4898b5c6000656bfb9cd6125e27 | c8fb902f2eb3aa47f01eccf5851344130ff157d7 |
| sources_status.csv | 4184 | 248ad5d6bc58b0cbc960429c1b7c0cb34b75960f320465ca5aee1cfcf1332148 | 3a17251bcd46b8c4f9d3af39994e1e2852a3f052 |
| tv-coverage.m3u | 47994 | 5cb932e03d4013c86812cfbe9d7dc09a51b26f73c57e581eba6c438298017a5d | 93158a9a8a7172b6962f158a98b6cbf78cd9dff9 |
| tv-review-report.json | 11575 | 2f5893dc0b673aa460134cab2c9d0139e1ab5edf2a52eea3dc11b6e38fd12bbc | 7c6e206085c4070391339614fdc7cde89eb16c40 |
| tv-review-report.md | 6175 | 1e5da856666022cbf95c9e501e2270f5d1a7bbae5b0934d08461029125575186 | ba1b6d76aa74dd270ad2f0b6141969ac466852ba |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
