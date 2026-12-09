# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 323391
Unique payload blob bytes: 261430
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 36198

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 18099 | dc628ee8753b9b8ff9693b61ee5624b9f47240544a27bb7ec25cf9033081046d | a43637533257c85a74a2c885a74787a94b43c725 |
| live.txt | 18099 | dc628ee8753b9b8ff9693b61ee5624b9f47240544a27bb7ec25cf9033081046d | a43637533257c85a74a2c885a74787a94b43c725 |
| live-verified.txt | 18099 | dc628ee8753b9b8ff9693b61ee5624b9f47240544a27bb7ec25cf9033081046d | a43637533257c85a74a2c885a74787a94b43c725 |
| ku9-live.txt | 21075 | bb09f3e9bb68940ed85a4fa7c8ede93e77e2ec5c5a07a3543705a24109ce3e48 | 627d3d1ee27420f399fc8ded0e6ecdd271a39d31 |
| live.m3u | 34822 | 11eda695a9f4dc8ed19b95f2542f35e17472fda8698269466027fc4fe0e4fe4c | 7a4f81e35ee163c9e1aa9bc6ba6af6f4570366d5 |
| ku9-family.txt | 17614 | b5b6959bcaa53942d62e241afc6044ae87b98f14db7b4b95db9e290bb232bb80 | 1404d8bd0474f96bb91419bb527ba28abcad9de4 |
| live-family.txt | 17614 | b5b6959bcaa53942d62e241afc6044ae87b98f14db7b4b95db9e290bb232bb80 | 1404d8bd0474f96bb91419bb527ba28abcad9de4 |
| family.m3u | 33906 | 7e45e947289fa6a09b17b679c6641a4db35c9ca1cf52ae73e02330a0de3f7a5f | 90477eddffa5fd6bb77c81a284873c5afbbbb610 |
| final-publish-report.md | 11331 | 5f982e5b8b7ab8a3e97a7c8a7c47453b4b1aa1227f568acfd5410da3d5749b6c | f88c2b145489bf0b630458060719a8365699066e |
| coverage-report.md | 2190 | a7c5cc9b50b1d09a95c9d90ae00f7b1c17c6e07d61fa2ae9c5ccb3719deef1ea | ad08aff406c31d7cf4c2936ed191254f2214a806 |
| quality-audit-report.md | 4724 | f6fa456048bda6f33dca53dbb4d0ed1c49b3171b98015b9a8866be7231590f2e | 1db07ec340210fd5d2d33543b6085ea43d5d399e |
| publish-guard-report.md | 1580 | 9a72eaff7d21f710825412a77e870d47d013c553ac121f733958552db3aee86e | 7a2d346648eff08a9a93d48527fb901f974c2a24 |
| published-recheck-report.md | 31847 | 23cb5c7ae71e6feb69c22915f555c4d5c61f3e7521b13086abea2b51cdd1f991 | b07f7a34e44ce1bb0343cc924b8eb8fd4ba3a32b |
| source-report.md | 8149 | 72704fa121e34e8aa2d2c3073009dbe83f1008011d621c09564c52575ec52c68 | a0a22ed9879a2daf9717bcddf6bdc5af3f383703 |
| check-report.md | 8149 | 72704fa121e34e8aa2d2c3073009dbe83f1008011d621c09564c52575ec52c68 | a0a22ed9879a2daf9717bcddf6bdc5af3f383703 |
| curated-report.md | 1836 | 7fc51191be591c84fb0fc6c8ba7701b5fdd20a94d203a8a32ef9f0d35378f9d7 | 99cd8ae0c180accf94b85a89042f7e5797a09406 |
| sources_status.csv | 4183 | 2d3d5e05fe0ed01cf39341a96d1cd4ecb9f86e1ab173157f9b4d66c07f14ad17 | 329ac4651e6d46a15d44aa15951f8f981d137f1c |
| tv-coverage.m3u | 47850 | d16d9a78f3590198d4777d8976a13896ddc42917fda65e9e115394159987290e | f063709826de052d2bcf360d1e13f0610259f82a |
| tv-review-report.json | 14202 | 99cac95f249288b8ef475e9ef462f5231d4739f8bcbdaf7d7b420f26a1c71b8f | 0bbb3dc0fbcd7715b5d7e465ba221f783dbb5af3 |
| tv-review-report.md | 8022 | 438ea67659efc4868b4de9967269210c9b2dafb10faa50c66620ed0a6bce7624 | cd772932b4afd46509642ecff72b4a80cdadd505 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
