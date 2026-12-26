# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 298056
Unique payload blob bytes: 239766
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 33752

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 16876 | 0071ad6940c015a22711eb91238862e939d0043e543cce202612adf34de9b0f3 | bced0c4eb9f9a8c8199271ca81c4db8c0b8b6107 |
| live.txt | 16876 | 0071ad6940c015a22711eb91238862e939d0043e543cce202612adf34de9b0f3 | bced0c4eb9f9a8c8199271ca81c4db8c0b8b6107 |
| live-verified.txt | 16876 | 0071ad6940c015a22711eb91238862e939d0043e543cce202612adf34de9b0f3 | bced0c4eb9f9a8c8199271ca81c4db8c0b8b6107 |
| ku9-live.txt | 19135 | 813ac1bd785ed7fcbe8d7a79eaf171bab2be98510ecade39da010564b5ce5461 | 063086230e6b0a47e38733f95630607473a7b13d |
| live.m3u | 32594 | 273a0e2741b481d756dddc7bf607e938d59ef4287bbdb89ea38908082f2c8c3c | 968bc60d7b9b489017df1e8702535fbe7f704d96 |
| ku9-family.txt | 16391 | 1392fa8ec8d6fec9f061d55faff57d6351198468d23ab99d1482fbf9ed4a08e2 | 3ccdd010035906d04c5f768dfd8e75fcc4ca00a7 |
| live-family.txt | 16391 | 1392fa8ec8d6fec9f061d55faff57d6351198468d23ab99d1482fbf9ed4a08e2 | 3ccdd010035906d04c5f768dfd8e75fcc4ca00a7 |
| family.m3u | 31678 | 49897f97e4e7e5eeac353775af2be1aac72e701a13d936ce2088b6b715cb43a9 | f6841f338d84157c237ba0d486f31f562b1ea9f5 |
| final-publish-report.md | 11420 | 35e6a93878af64b45e54767274f8102ee6c3d491b93941f217b1fc55737332e9 | 7790650961cf8bf4783a12d351aef6aff06d892b |
| coverage-report.md | 2205 | aadb6e2d0c81e9891805799fa1ea5312ef6ba9a3b1844732a40d6009598d62ce | 68291ce52ed449743d1687a4dc5b44b0c004b27e |
| quality-audit-report.md | 4727 | a470994c920852d586f92907ff652f7763f0059f46b097488304ed44a119f92e | 12307a27f611cde836cced786af7891e96272f91 |
| publish-guard-report.md | 1542 | 6ce8eb35157d1ca6b2349a063c1242b68e502aef146523cd7de968bfc610f95c | 81e22319680f113d73b844932053459aa0d66086 |
| published-recheck-report.md | 26746 | 81203ed1cc40ec6abcd04e838d2038d153b32f1114101af36d959f01e020b96a | 600193dec5b81b3c96de2cb9b781a58f7705ef03 |
| source-report.md | 8147 | 08b677579e83fb26b96d0ded33ffce3f63bd54d5c1850f4d3d5fa93fb4c8d62e | c5a08676e3cbfac105710a754d732982266a1ff6 |
| check-report.md | 8147 | 08b677579e83fb26b96d0ded33ffce3f63bd54d5c1850f4d3d5fa93fb4c8d62e | c5a08676e3cbfac105710a754d732982266a1ff6 |
| curated-report.md | 1834 | f39c9d6ce64699a1d8462fb2805744b3c2b60ae13cb801263fb1f41b0733384f | fbf8d3a0e762e4060f3a56b257fd7921b80ac6ca |
| sources_status.csv | 4172 | 15877fd44db8ab11e2f2f010665f0e3630d2e020e5dd7477c8f3bf7dbfeda44b | ab5cba5638e579ec26c7954b4d98b1e26af2da2b |
| tv-coverage.m3u | 44197 | c781eacf3cec267265973417e8ba388769ed67fefdac59689d07fb2d1a2b5e76 | aefa89db87bd24f1256829f2ba749151a431dd0a |
| tv-review-report.json | 11870 | 388a9ec4f5f14b1a84f11db9ce624ff758ed39bf915b937fc95c019138cbf658 | a39559607d2c29c196e249ff07efecd23c5bfc4b |
| tv-review-report.md | 6232 | 0c80590dc172cf449fec86ed50911b81f207b6f41652ac9651ef98510626a7a2 | e4a6dfffcb4066d15875f8b1021fbc12958c36b2 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
