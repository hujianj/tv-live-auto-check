# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 297760
Unique payload blob bytes: 239809
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 33408

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 16704 | fefccc6d1aefba955ef1e90723b3ad1cbf01cfbc78e40724fc49fa1901b62d5b | 1d2fe7574b3217f9be786f08d04386e7ffb119fc |
| live.txt | 16704 | fefccc6d1aefba955ef1e90723b3ad1cbf01cfbc78e40724fc49fa1901b62d5b | 1d2fe7574b3217f9be786f08d04386e7ffb119fc |
| live-verified.txt | 16704 | fefccc6d1aefba955ef1e90723b3ad1cbf01cfbc78e40724fc49fa1901b62d5b | 1d2fe7574b3217f9be786f08d04386e7ffb119fc |
| ku9-live.txt | 18985 | ea496b8ca56c51b7490956949c75cd17c12e65a5f7cbfbb481b14af65577459c | 4791bdd7fcb918f424b4af4988eb61367a229493 |
| live.m3u | 32222 | 8ba495c3f89d7ed7f7d1aba9c54fcd92bb0907c3009e29efa99fc684df8713d4 | 1666d5268b9d3522ac5e4bbae5bef3e33b4ea46c |
| ku9-family.txt | 16377 | ccd02626345db441858a5d0c9d27fc4ce8ff6583d0572fc02bb3b117fc894843 | 4cd6209e23528fdf959c3decabda8ac7874a3027 |
| live-family.txt | 16377 | ccd02626345db441858a5d0c9d27fc4ce8ff6583d0572fc02bb3b117fc894843 | 4cd6209e23528fdf959c3decabda8ac7874a3027 |
| family.m3u | 31588 | d9892dbf440fe7f550c1543b7613743486f9c19a96380d49e740982ff219976b | b43dd9025a7ad963c7d00daea412a5c8a5a1da8f |
| final-publish-report.md | 11445 | 24955548eaacd441b0e0a10f1d927c423d8fb5648ffb0fb14dc2537c1b206c7d | d17fb89b76ecdf4bf6fcc3ac607c689742db00f4 |
| coverage-report.md | 2210 | f806f2d996d4ec554fc8910fbe697898def4372f9695222daebec4a6d100a080 | fcd826bcd2e0dea3e83fd5511f57dd8d6e73728c |
| quality-audit-report.md | 4716 | 88c2c52f9d0a06a70288c15e121438912f1ca5092b4101e9ffc22928d8783622 | 307edba805833335d42fa6db33a66f0e1cadf0f8 |
| publish-guard-report.md | 1556 | 5afd90c5ff651d076e556c5590c8ca9a352dd40094911c693dd20e9b5e65aa3a | 6f25fb28fd271c2fc9f79e5f2a1d325fa58c29f0 |
| published-recheck-report.md | 27949 | 95002dd0cf181487ce72607c36e373b7869a9bf1ad1cc407a115bb3eaa10c569 | a957013fbabffb5cc4d29433fa0066d4bcef3ec1 |
| source-report.md | 8166 | a654119f3a396806c9e6c4c44f38a3882de4ecc0437dadc4312e474bc752cd66 | a8eac7b95bc5e70d02021470ce4e40389294fef9 |
| check-report.md | 8166 | a654119f3a396806c9e6c4c44f38a3882de4ecc0437dadc4312e474bc752cd66 | a8eac7b95bc5e70d02021470ce4e40389294fef9 |
| curated-report.md | 1834 | e9fa5b5f1d0d1b37b2812bc15d0ff5d8b04fea9eef2e2258aa439a651af62366 | 1f38c4e95fbb17d13c4511ad9865b9b28ca350ff |
| sources_status.csv | 4172 | ba34ee3d2d6fd3e0ee1f4918fed890e3ca83056bcb21764cb7194c7cf06efcf9 | d13020be957cc16b34d17018086c3af800b8957c |
| tv-coverage.m3u | 43796 | e6124660346328279addcbbeda39791575b8e854c469f5e608ca30504e99f98d | 94831520de17b9aa903b134dc1d245146a78018b |
| tv-review-report.json | 11842 | b324b15c11a6d99aefede440462552b57bf3069b300e106132dfd92419a13a56 | 6ce6152084199c59056f72edbb26990b795cdcae |
| tv-review-report.md | 6247 | 41b1d80f23119b7d86bb1f9a6e833e2e6d8b05e90912ed1f3877507ddf192d66 | 737debd0c8b14afb72fe2dcfc59717676aa5909e |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
