# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 305577
Unique payload blob bytes: 248680
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 32664

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 16332 | cf768c697dd645301f791e9dfc4b5ffd790d88029f1a5f1dedb790221ef66e2d | 1db9c4124c50d6ee23bb469d28252c663dab0724 |
| live.txt | 16332 | cf768c697dd645301f791e9dfc4b5ffd790d88029f1a5f1dedb790221ef66e2d | 1db9c4124c50d6ee23bb469d28252c663dab0724 |
| live-verified.txt | 16332 | cf768c697dd645301f791e9dfc4b5ffd790d88029f1a5f1dedb790221ef66e2d | 1db9c4124c50d6ee23bb469d28252c663dab0724 |
| ku9-live.txt | 20084 | 35163331831fa36aeb0197fd2a8f506cbee9a091b5d7fd28edcb46935cab4f7d | 7196180a86d4ae82ea3350b397384d136ef381d5 |
| live.m3u | 31531 | 7b9b62c9c86491006d3a179348cd48c3a3a0dedba1c33b16a7b24878e800d422 | 03ca64618c62313764f2b392138ccc7bbd6e9592 |
| ku9-family.txt | 16011 | d8635f31f41c077b166522874cf57a4ec03a0e2bfd96b1bbeff8da5ce83d42ee | 8ceaefa25907874c91d68959eee05a673c297954 |
| live-family.txt | 16011 | d8635f31f41c077b166522874cf57a4ec03a0e2bfd96b1bbeff8da5ce83d42ee | 8ceaefa25907874c91d68959eee05a673c297954 |
| family.m3u | 30903 | 4551ae6a0670dcffccc68a55bead6229ccbd01d232e77d578c20a7e279b7aacf | 3850a346f5a3b925befa424b9bcdb644e2b2b541 |
| final-publish-report.md | 11428 | 449e34d918bbc1bbb748626fa345c503aef10ed10f01f2b5d59f8e9a570d67dd | a9898af67cd7b68d416ae7cd37dd9b1da4648ec1 |
| coverage-report.md | 2210 | 36c0bb878385108ec965689beb1dcdaf2e7557c771780923a5c0767a92238b27 | 8faebc18bec8b17e9cec9524c368026f1002617c |
| quality-audit-report.md | 4705 | 4ece2eb05235c89e421aefcdc46dd8d4502e17dda4ff38e0d1c803592b108a09 | 7f9f8ecdfc481195350337648ac3b4d3995eabe8 |
| publish-guard-report.md | 1585 | 14b35146499f2955e094b7b4aeb9fb5d68c0ddd5c5a12d1a3002a4c701b9a1dc | da0237bbe0dd0bb0cf4b9141b5735736c86916f7 |
| published-recheck-report.md | 27078 | aebe442d81f1414205919e2c9006361dbd42d933d6550a638a4cb338a1a2d58b | 500d86dd478b8e4d2bd03dab6ae233cd5bdda5ab |
| source-report.md | 8222 | 90b319754d95cc253f0d558e777b9ad85c6710cc8bd88cc4868b2741eb3d8750 | 8c0805ffd1c2a0491b687997cf03b3ed6f9c13bb |
| check-report.md | 8222 | 90b319754d95cc253f0d558e777b9ad85c6710cc8bd88cc4868b2741eb3d8750 | 8c0805ffd1c2a0491b687997cf03b3ed6f9c13bb |
| curated-report.md | 1834 | be0e6a8782e4fe885fd15985dbd9aa7dcc9403255b3bb7c1bd5565f55685ade5 | 68cef84a884280232816dce9b2c609318a44fcbd |
| sources_status.csv | 4232 | 859ac649576887ec7f4259cc43c7b8d6bdd236756538d6446707036259296fbe | f0b6dd5625dc91fca323aa0e16020ea01b342ad9 |
| tv-coverage.m3u | 45416 | 64bcce0cdbf77add4608f00c6c21bb9de8ef55567985fe51158d4635f5092a80 | d7184ac8347f68e8f25c3669c6e81d459317f248 |
| tv-review-report.json | 17327 | deaae033e44e37a33fe1f70f0f3fbac8b482c9156bba774094b91635c4c06f79 | 9f8a5027197057faae44797d3c77e7f1f25e8cc8 |
| tv-review-report.md | 9782 | 8ca14b6edb86d96e40816775831de25048863f5effb141f63aab03f12974da18 | bace7c02510a39035782c1580f6003a22c8e3eec |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
