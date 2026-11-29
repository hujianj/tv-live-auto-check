# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 294797
Unique payload blob bytes: 240741
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 30838

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 15419 | d446c29714cfb8b86edb4bcf11739b9cfe4f8a5d24914f89364e7d1941f89b7d | 9f48913e2be07c7a31c546de1f9bf30203bddf1a |
| live.txt | 15419 | d446c29714cfb8b86edb4bcf11739b9cfe4f8a5d24914f89364e7d1941f89b7d | 9f48913e2be07c7a31c546de1f9bf30203bddf1a |
| live-verified.txt | 15419 | d446c29714cfb8b86edb4bcf11739b9cfe4f8a5d24914f89364e7d1941f89b7d | 9f48913e2be07c7a31c546de1f9bf30203bddf1a |
| ku9-live.txt | 19260 | 3cbcd1f6bdf25ad134e873cf75f3f4987e94771612ae0729ebd37476848fd699 | b82bcb142d457a2347a4ed24a52faa73c78a9272 |
| live.m3u | 29819 | 5b6c257107d76ed28443f5075ae6e032d88da8295f472532496732ce61646046 | 56a5e7c0e69f459119342a0e32291c00c457c209 |
| ku9-family.txt | 15092 | 8025f8bb4590eb94151a8fd090f0f602f7443863f755df4fbfd29921dbb3c838 | c6053139800d668ecabb659fe7e937d46511cb9e |
| live-family.txt | 15092 | 8025f8bb4590eb94151a8fd090f0f602f7443863f755df4fbfd29921dbb3c838 | c6053139800d668ecabb659fe7e937d46511cb9e |
| family.m3u | 29185 | 20ba49b71ef84425ec9ba8b80218c1d239305a706e5fb36a955bbf2f37b6ea3b | f6a173a0d47577779794cda563f2ebf0f9e19f5d |
| final-publish-report.md | 11526 | 8dd995fd9c417766260d93d3ab339a779b7f8a06f24cba5734f98dfd1d9a25ba | 5b968c85d43913155d5ba26595aaf188544b9f3c |
| coverage-report.md | 2205 | 83319036bb1162b69aa597eea189de873a59aa4169d5b2e4bd15deb6b1ad883f | 5af1a73c6d8d06898e6d3c57db1db1ea76465e2d |
| quality-audit-report.md | 4744 | 454af0cd089221cfc2983729a270b9673fe474136420fafdcb51b9fcaf58b54e | 9f7571a70b5081fc836b3258a00a0a364690114e |
| publish-guard-report.md | 1586 | 7bea44dc4316f6852b5683c6703c7c60d160bba16e808a92a08ecc9fa868afa4 | f2ffe772e53293a83a7ed5a9ba0f22eca4436ed1 |
| published-recheck-report.md | 25796 | dfa214d1e6931da308f1f44d73ef51b35c447207940d2bf3094f68f903f2fdb2 | 06c36856532b9ccd2bddda2130617665bb80b711 |
| source-report.md | 8126 | 792ad524fe143773a5389e6ca6b088e856a8ad4232ab122dff8e8eecde72c4d2 | 4d7ffd165fe5c93327695a8fe79d1b2d2365da0f |
| check-report.md | 8126 | 792ad524fe143773a5389e6ca6b088e856a8ad4232ab122dff8e8eecde72c4d2 | 4d7ffd165fe5c93327695a8fe79d1b2d2365da0f |
| curated-report.md | 1831 | deb251dfd3945ded9852fba57625177bbe3112a11ecfffa4a59509a0e1aff3c2 | 95b245db0689750b988e7bea4382064cea573c55 |
| sources_status.csv | 4180 | 9f2fe457427ba94d022fac69fab62ad01e61b8c18b681b304b414772d0da008a | 06427aafaad19b0d1b77b2c2f1c6eed38bac8c89 |
| tv-coverage.m3u | 43512 | a003bd4de5ea946171a75216f04ca8d0e6091d435b44014bd00e3cf984087a85 | 1ecc93269481c635c2412249f0e957eb2ca7ea9c |
| tv-review-report.json | 18100 | 4caa8ed28579791d02fc4b0b60ea72c67b64676e0f5bdeb02889c181679f82d7 | 0b940da2ccd2ac17907dcfbe86bc598c40cc8a42 |
| tv-review-report.md | 10360 | 39469b74340eb79a4fb0cbb346f871eaca0351ad37c5b8272b36c18f251bedce | d81bf9031e83704be4e79d5e1a371c0b48889fb8 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
