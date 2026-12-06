# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 325461
Unique payload blob bytes: 262483
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 36872

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 18436 | f00f7176ab2b407cbc3a815443dde5b972ccdb2e7ce8e4f724cbedc9989f2b4b | a71e091cca429c37231dd3aad00cd6af43b1a11a |
| live.txt | 18436 | f00f7176ab2b407cbc3a815443dde5b972ccdb2e7ce8e4f724cbedc9989f2b4b | a71e091cca429c37231dd3aad00cd6af43b1a11a |
| live-verified.txt | 18436 | f00f7176ab2b407cbc3a815443dde5b972ccdb2e7ce8e4f724cbedc9989f2b4b | a71e091cca429c37231dd3aad00cd6af43b1a11a |
| ku9-live.txt | 21731 | 90fad86a29c158470bf7686396e3d7c12a1787a55bafa92f9d13e7ac91c9f059 | 69b41bfccb7d9d06a44a7349751003948b194a13 |
| live.m3u | 35415 | 0dede353a4f32d8401ee3cdfb4d16f6b92438c5eb43cd6a4df5940ce3c2ba0f9 | 6f5516d2d9f1394f999aee56f6dc6d001c2681e4 |
| ku9-family.txt | 17951 | 77e614c3205bf86598a93a1aeafb5d2f9b897dd316fef5e82a3103e9a227c39b | c42b7b8ecce4b9511557900b03d0b563bd9c4068 |
| live-family.txt | 17951 | 77e614c3205bf86598a93a1aeafb5d2f9b897dd316fef5e82a3103e9a227c39b | c42b7b8ecce4b9511557900b03d0b563bd9c4068 |
| family.m3u | 34499 | dc0bbc916229e37fdbd2bf914bd6907095b1722b5c2dbaed578ae12f9503d63f | 9626b13ca262f367ee735bc8f51a14062a46fc0c |
| final-publish-report.md | 11434 | 698b3f340b9b668057d9c4c384a617594de284c366770ad59d2d5bc527be3c49 | 868b56186d67a4ca68fc6464d7b3cd757d99be82 |
| coverage-report.md | 2195 | 432ad31b2f244f6314ccba5def3084711077184d8bcf7bd9eee3bce7c858a5d4 | ebad3971be1370e5ae90e2f651101a14d0b8d675 |
| quality-audit-report.md | 4707 | f4751536f5a1fb488454a1733a7e237b821a15418ca7299535e1ee8d0b9a68fb | f5714fbf3ab826b0cc2dd018fa7fe29044424df5 |
| publish-guard-report.md | 1581 | c894b53a9ec5c6a2fb60d8a228595cec7fc6b4a7dcdb7a7dcb2fa8535007d295 | f0d76d54c73c5acbfc48467c02e65a4349c97b59 |
| published-recheck-report.md | 27029 | 277807c5de6bbd3787499315c65490da221a8a88bcd814df319e36f90f2b33b5 | 56a1ab56795f6a75510d622762bb60cf6bef9169 |
| source-report.md | 8155 | 5511b23ada7ef45199807f2c26f1a9fbef486a4eaf8462633d171a35ea44c6ea | f110237eec0beb1dfc3bfacfddb6700944df892c |
| check-report.md | 8155 | 5511b23ada7ef45199807f2c26f1a9fbef486a4eaf8462633d171a35ea44c6ea | f110237eec0beb1dfc3bfacfddb6700944df892c |
| curated-report.md | 1835 | b434f05416a113bc94d0fdc92b4dc41a51ebad7b62c634050f34cb2d21bbd545 | 4da99f7786c9f9c446e6a0a075b20de37d8b163d |
| sources_status.csv | 4183 | 4c95ed0c747653069df0e3bce079916c9c9735e526579e360b8c2af65d9e1ec8 | c87940c3fcf764c1e80bc8f1726c208177d104f1 |
| tv-coverage.m3u | 49157 | 50bebdde97abe96b1c28cb06aea96c46d30a8f13401982d9d47acd5cb401563e | 559ee5c5eb85da7584a0d91a1c0c09b8fc9b8923 |
| tv-review-report.json | 15470 | 4fdfa944145b904a695f6e73f88531f8e7e0e94f9a43feae865fd9e663e1a0c9 | 852179d6650cd11d4213d0166466ca75021f02dc |
| tv-review-report.md | 8705 | 8257afbccb7b175bbd8fb896e82297eed12bbb586ed66494286875cbf28f646e | 68c8c96094a9845b3ebccbe19672fce92723ef71 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
