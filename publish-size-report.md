# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 322188
Unique payload blob bytes: 258841
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 37020

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 18510 | 46520d74ae1d02508134bf587a9c2d86f35873627ee041b5086ddf1ab7b20728 | 5368c2b0c1fd626b4d34dac9237f7baab53350b7 |
| live.txt | 18510 | 46520d74ae1d02508134bf587a9c2d86f35873627ee041b5086ddf1ab7b20728 | 5368c2b0c1fd626b4d34dac9237f7baab53350b7 |
| live-verified.txt | 18510 | 46520d74ae1d02508134bf587a9c2d86f35873627ee041b5086ddf1ab7b20728 | 5368c2b0c1fd626b4d34dac9237f7baab53350b7 |
| ku9-live.txt | 21491 | afd776697a104ddf40efcf5faad62947b335c57b34087ea756db311bf6fc287e | 1436dce7bde90432893c737574e8ac2883118b51 |
| live.m3u | 35627 | 079f181e69a28a46a586e550013304f8ac55f16c5c77e05a1ca03462a2b5a7d9 | 82a6414e74cb0e95eb51eb78543cc3c6d383936f |
| ku9-family.txt | 18177 | c245ec392e1993300d0edfc1b9ac22d6459829b5d47f1ad9676c2edc35aac496 | 0f5fe03d895d28e1cef026cf39b0c1c28970f1db |
| live-family.txt | 18177 | c245ec392e1993300d0edfc1b9ac22d6459829b5d47f1ad9676c2edc35aac496 | 0f5fe03d895d28e1cef026cf39b0c1c28970f1db |
| family.m3u | 34987 | 89dbd707c13b258fb266aca98bbe0f44db879ce6c3fd96fe20f374e9dc8f3cf4 | 2e844fd2827eae002a30690cc44bff57fdb878b5 |
| final-publish-report.md | 11018 | 46abe35d204c9d84105b9bf2caa39a500060f231039c2375d56be95baaede5ce | bd3c1b4cbac153b86ff1e9783efe17728c62b631 |
| coverage-report.md | 2185 | 61d1eb3f5268462c7c198e0e7f307ce0b66156fb8bb571ef33f1fff34a9a4ef1 | 096154f7abbbb933f4a8e7b918d66e12dcff3688 |
| quality-audit-report.md | 4697 | 9ffd3840ba065bf79d764465b4383f9aba830e40f831c8469e3beddbd56badb6 | 649fd107a5c3a130e27d3ced65ed21cb5786c444 |
| publish-guard-report.md | 1517 | 2da871212be9227ac237f2b02911e885ba081581385e77c7883df52dd11e70af | 58482361557c6700a522e9d4b2aad42221c7c964 |
| published-recheck-report.md | 25986 | 6fa82aec680f0649608c3d2c6ecc7be82fc11fe01030d872f3c91845d88c9787 | 955831a1152d5a23e6bacc897627f86d7892f2ba |
| source-report.md | 8150 | 47c486089b3ad8b3633040d3a3f325f6dec4a3a331ce5aef1fc81e35aeaace2f | 461de201c3643fb518938e928e6cd7982f918ed3 |
| check-report.md | 8150 | 47c486089b3ad8b3633040d3a3f325f6dec4a3a331ce5aef1fc81e35aeaace2f | 461de201c3643fb518938e928e6cd7982f918ed3 |
| curated-report.md | 1834 | e1bac5d6da80df42bd6340f5be7999eff54045153317577ae9db00f4e629deee | 7cca9d6af9cb7ac58dfa8bbffac3dcf398f4d780 |
| sources_status.csv | 4182 | 7c4c6f7dfe956584a656612acf3450f4f157ff59be1674ecc726baf80d688761 | 222cbd231629c9614769e8d308d1f497ccfee799 |
| tv-coverage.m3u | 48648 | 6543c054af26663447e8dcaa55760d5c06d29074d36845127fd2374dac0ef2b8 | 483d8e60f0b2bd7d934815fa835077957f1a44d0 |
| tv-review-report.json | 13811 | 487d7792d82d864c6dff53c6e69ce5fd70ff2ed041c32b8ff6739b65d8b7028a | b4cf2ac42ec206eb9bb02b8da40cf72ad297e618 |
| tv-review-report.md | 8021 | 328348c92f46e3368694ee020f8ea7dd4cf4a20dfd09bb8ee0278e5ecd4befb2 | 65e1a88652a7a1fc6419d3fb7421c6468c442491 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
