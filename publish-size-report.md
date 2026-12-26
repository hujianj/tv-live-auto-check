# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 293950
Unique payload blob bytes: 232889
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 35254

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 17627 | 4d3d593fb22ae5a199d89e2acc9c329cb7f5bac32c706f27e4bedd5f0c2b96e2 | 105f81b99aee882f7a3736f86792cae4bf03236c |
| live.txt | 17627 | 4d3d593fb22ae5a199d89e2acc9c329cb7f5bac32c706f27e4bedd5f0c2b96e2 | 105f81b99aee882f7a3736f86792cae4bf03236c |
| live-verified.txt | 17627 | 4d3d593fb22ae5a199d89e2acc9c329cb7f5bac32c706f27e4bedd5f0c2b96e2 | 105f81b99aee882f7a3736f86792cae4bf03236c |
| ku9-live.txt | 17904 | 82218d7c8693d05c6836c94eacbabb0fd7d7d55d9a6c4a33885393acfaad2efe | c66d4bae4e026824028c27a0bb6dedccd5fd546f |
| live.m3u | 33854 | b3a3868c8ea8fd294ebea4a7de2840567514e3fd3fb192df0b3a4b250044b7d7 | 43b000ab26b3961f7dca620b556df1d92f2141e3 |
| ku9-family.txt | 17142 | 61b97387c3cb48da11a68053d533dc36eee3ac40952e62e03655fe4865f85687 | 1c269bbb6dac0710da6fbd0977f2379082e3d467 |
| live-family.txt | 17142 | 61b97387c3cb48da11a68053d533dc36eee3ac40952e62e03655fe4865f85687 | 1c269bbb6dac0710da6fbd0977f2379082e3d467 |
| family.m3u | 32938 | d57c68f486ff048dd8f5e676cdf7d5ca7349549549162f7ca88fedffe2aaa387 | f769b41fbee679fa3e571805b4b3883e1951cec9 |
| final-publish-report.md | 11435 | 538f3ae943f3e179c93bd3a18133bcbade9efbc7e12dbfa1e5e998ed45d7150c | a644cd2f0b8f438e698cbebd55367d4f7b326949 |
| coverage-report.md | 2205 | 76ee7283f694e8ac1bd1b4b98d1b025292aea843d80505102ae99d33d8d02dc4 | bf4ceed383a3ab74a5258e9b1f93a87092ded123 |
| quality-audit-report.md | 4716 | 05ead6450eaf8acccbf51f60dee8000f29c53f43a7168884588a48c56bd0ce61 | a7c2859ec0c8d03cfce890b8b22c0b501e5b1847 |
| publish-guard-report.md | 2037 | c736bb07a298917399baf8f6985d8217009ad2409c180d73c795269829eb7e42 | 3c0ecf150c9bf5bbabc204b2d33ec70f8f2b46a7 |
| published-recheck-report.md | 31878 | b6463c60ca0d2494c6a09aba15a3f931587df5a02e787363f891cc8f82610010 | 45f1eb6946c762eeae3a773a46640100bd4355f5 |
| source-report.md | 8665 | 993c721177530033c0a7278bd1803d2b033bac9327e126adf9b5d842a59d13e0 | eff1464beae7a0d4f179652b84898804a5d7c2d8 |
| check-report.md | 8665 | 993c721177530033c0a7278bd1803d2b033bac9327e126adf9b5d842a59d13e0 | eff1464beae7a0d4f179652b84898804a5d7c2d8 |
| curated-report.md | 1793 | a1be5b0a8f1d18af59a3358ca451fd6a008cd3ddb178b8dc6c0c25892bd2e396 | b105f6c0ead3e2e96fa630eff510872aad262320 |
| sources_status.csv | 4691 | 008bd3c8df6b1e02eb75a584fe3871e957334dc046c115014ec5272045874bae | 259335b32176b0806ad2e80f562b36aa3d5277e8 |
| tv-coverage.m3u | 41396 | 4dd67a75a849ab000ee754d18725a96d71d6d318034243467e7dc0e9c309e09c | 08d591559fbea5328178c376e45899390e166d71 |
| tv-review-report.json | 2819 | 313afc33316790043f9dd00fb76bf695de40870cdf7280f18e7db847c03bf1f6 | 31364564941778f0b978aa134f4144d0e4e24316 |
| tv-review-report.md | 1789 | 38576a1d64e6285aa30cfd49d3b927e0373ac4e34ec6f1f798a5b5026693c0cb | b96a69d79a6d16b71ff9f25ea53c9b1212bec1fc |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
