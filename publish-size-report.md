# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 312227
Unique payload blob bytes: 253257
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 34194

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 17097 | ea37103bc824121256d416d617a397eb1e7fd2b0a5a8e8fa73a2b8287a3a8258 | 6059cb2562df6d5c37efd3df386ff788a02128b7 |
| live.txt | 17097 | ea37103bc824121256d416d617a397eb1e7fd2b0a5a8e8fa73a2b8287a3a8258 | 6059cb2562df6d5c37efd3df386ff788a02128b7 |
| live-verified.txt | 17097 | ea37103bc824121256d416d617a397eb1e7fd2b0a5a8e8fa73a2b8287a3a8258 | 6059cb2562df6d5c37efd3df386ff788a02128b7 |
| ku9-live.txt | 20367 | 2c19686e8ac03418a136394aaf789c5e8d3548517f827ab7a8364647cf3e900e | 5a5f4ee4b245e55505c134983be3d6c85d15faeb |
| live.m3u | 32953 | ca3f4599f0d58070f6a48141a60a8266f19dc47cd6ad919f9a48773cb4205ad0 | aa7a08da1903796bc681cc64be140b105d9ee721 |
| ku9-family.txt | 16618 | 3fe59d0c6ebd9171943553679b13ee6a6a1ecb6bc388811cca11adf704086fb9 | 94a6415b5a99bce362ff22fb1c44235e037dfc10 |
| live-family.txt | 16618 | 3fe59d0c6ebd9171943553679b13ee6a6a1ecb6bc388811cca11adf704086fb9 | 94a6415b5a99bce362ff22fb1c44235e037dfc10 |
| family.m3u | 32043 | 9ace53bdf85ff456ab5f1fb0ae63da1166bbf521537a8e056b3aa796555344cc | 93cd8aedf81bf2939da30da6cedd620450b8a8e6 |
| final-publish-report.md | 11405 | dd014b68b417fd659d52ffc086a35943dad9d2b2b68a9f27bd9aac2fc08c6fca | a16769a1b14b11248decfa8836aca4fd4b869f9a |
| coverage-report.md | 2200 | 2df1428701bb648919c84b790a9770f04978c98c41eac2eabd1ac8e07c32ed46 | a251ac6e14afed3b99300527dccb9d4b20c36131 |
| quality-audit-report.md | 4706 | c2c272f17b692c66489bcf7b326c11d4df874d50cdb6e5d9709839eac5167912 | 6d8d8bfff336d0f68416917a88a7dd65206ee396 |
| publish-guard-report.md | 1488 | c3c5d0ddc5c81281b63b36a1a1ed0f1184d4cf54f51ee6b88d29ec05c0794d5a | df38342c7cd6893bc78fd40101c314cbec9245d6 |
| published-recheck-report.md | 30254 | 1172d146def4bd5219f79bd630d468eb20d898e113993931abf6afc926c30a7a | 134d432fd5c05709888beb3dd8d468a873ade768 |
| source-report.md | 8158 | 001ab196bd7009c40cf685fcbc02bb876e5ef33ece169d275f17f6e0fc415801 | 835f19eb7eff560807259077b403ce50aa2136bf |
| check-report.md | 8158 | 001ab196bd7009c40cf685fcbc02bb876e5ef33ece169d275f17f6e0fc415801 | 835f19eb7eff560807259077b403ce50aa2136bf |
| curated-report.md | 1834 | 3600e29e7f4c3c7b118e73dc3c34de5f2b97727928e49a83346242e2910f1461 | d4d0502c10390e203527b40469f9e77811a19348 |
| sources_status.csv | 4173 | 04c44d9cdba938899e998c736685def34521cb94ba0b68348063599f858bdd2d | 48efd98e6fc69cbc71da440371e3fecbf3df4512 |
| tv-coverage.m3u | 46113 | 53cd39b433f853d21cf0df87e83cd305eb7f4d72583a7f7404806847dfb0b879 | 9e8ea786ac51d9f60175504d1f8f8314215cb35e |
| tv-review-report.json | 15209 | 4dc32219ca0507156871d7c76ed091ae7941fe29df15ea71c22b9b3bcee4d00d | e69440e63396d010eb075a875b40e078b8a61fa0 |
| tv-review-report.md | 8639 | 1f6b1e0fe367b74aee5c661641dd2a8844317efb430b37b8fbe42c305d49740f | fa9054d2578e8a2e7fabd2573858c79a527bf479 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
