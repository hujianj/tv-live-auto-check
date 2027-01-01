# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 393733
Unique payload blob bytes: 306278
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 53148

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 26574 | f63e843e0af098312d01d75d212b88c8d7a3580e92d98920f9bdf829be3194a0 | 3bc0bfd0947314d06e82f6bc4106cecccd7810c5 |
| live.txt | 26574 | f63e843e0af098312d01d75d212b88c8d7a3580e92d98920f9bdf829be3194a0 | 3bc0bfd0947314d06e82f6bc4106cecccd7810c5 |
| live-verified.txt | 26574 | f63e843e0af098312d01d75d212b88c8d7a3580e92d98920f9bdf829be3194a0 | 3bc0bfd0947314d06e82f6bc4106cecccd7810c5 |
| ku9-live.txt | 26633 | ee78f46dbb8615ac533bb99939e8814b7161c7a4db92884f780259885cf15a8f | 53c814f6204ea82edddce21c92dee5910cc5d6d5 |
| live.m3u | 50209 | ff27b96cafdd78698cf92c19dc87c50d4c8e6baf5ec5cdbf71e983d8151b92c1 | 40469e12a17415e65e80341519979ea884081f99 |
| ku9-family.txt | 26089 | ccf3b2ab20d5b160ba0d8636a44c66412fd477726790f73698f4d9b5e070ee17 | b68a60f0f727552f2b1b718cb58cbedd1315409c |
| live-family.txt | 26089 | ccf3b2ab20d5b160ba0d8636a44c66412fd477726790f73698f4d9b5e070ee17 | b68a60f0f727552f2b1b718cb58cbedd1315409c |
| family.m3u | 49293 | 937555862480de6c9ea5e9fc8ab5116eea487697e68f85ec2ac465db8e344075 | 2526b235773acebc9789feb10e65f904772e110f |
| final-publish-report.md | 11981 | 50d351e1c47b4688b58552115b6af792537814a161e110c54aac00d7b4777127 | 7b4869caa7ba0cdff0e675a74e40382498e1c7e0 |
| coverage-report.md | 2113 | 817e7bbb496f6fc46005100274f0ca0a5db9cbaddc5b9375005214456b9f5279 | caa0f6fa84dcac20f30879d9fd7d5a43c598041e |
| quality-audit-report.md | 4364 | 114c51ddb0289b6361a5e28f992c3e1c6c7c490a4c41869fb8f23496369aaf5d | bbadcf0c0bdc7ac911c8cdabf139d42f889a94b8 |
| publish-guard-report.md | 1536 | d026b22a8944b4975975f4503b65e43542d5929c70ccecdcc8130308f3966ee3 | 8e08ca4cfe95026c553eac4c8ee6ce359e10fc45 |
| published-recheck-report.md | 30525 | 564420086072d850165f61a9d4db0317747a232819ce2e22aed4d18d7f24433d | f958fb6af7c8c164c6e170209384ba840416357b |
| source-report.md | 8218 | f6811f53e3cb02445a24e61b7be997d58887fbf1c83776b76fad718ca7d43e7f | fd32bc0aa398be263aa0c7327b759a4c7ae378e2 |
| check-report.md | 8218 | f6811f53e3cb02445a24e61b7be997d58887fbf1c83776b76fad718ca7d43e7f | fd32bc0aa398be263aa0c7327b759a4c7ae378e2 |
| curated-report.md | 2064 | 404875c0e1f6b3fc93f77373611459c3befa93a8bcfcf34bbc39628fc563aeaf | 325750dac7c5a5536a56a3f45d7b701cbe5b61f3 |
| sources_status.csv | 4385 | 2351c994bd63bd44b37581e10c914c7f8d676e7fb6b259a38f6573b04438a116 | ad28e46092b490a3bfd2e31175c76c4f4ded4d29 |
| tv-coverage.m3u | 60195 | 8c0913915b7d755b04e6b170b9ec7ba1f47d1ab2cd3be7407cd0ca12366de7ba | 0f31ddf8c0ab09cb8066ff1cc532a8634deba4b5 |
| tv-review-report.json | 1117 | 752f7aeb2c8487bb5d71173d26c9c2dedb8d9aa35f89ca0d84b8770e56a07684 | f871fbc9554db9281d57f987555bb904e95e7427 |
| tv-review-report.md | 982 | c87fe6042ffb14c4d1deaa895d32fd1e8fcbc9c49be0781e25c86e9f9f961080 | f2cc8b2275074bc2f68d645f28a40c5fc25b840b |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
