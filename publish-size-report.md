# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 284890
Unique payload blob bytes: 231188
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 30684

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 15342 | 881a1df6ac67d5955c3e63f7a52f973d7b11c94f729e10c7ff3fbcb615059ef4 | 301f016e04153a0d6e776697522970a0d315e4b8 |
| live.txt | 15342 | 881a1df6ac67d5955c3e63f7a52f973d7b11c94f729e10c7ff3fbcb615059ef4 | 301f016e04153a0d6e776697522970a0d315e4b8 |
| live-verified.txt | 15342 | 881a1df6ac67d5955c3e63f7a52f973d7b11c94f729e10c7ff3fbcb615059ef4 | 301f016e04153a0d6e776697522970a0d315e4b8 |
| ku9-live.txt | 17709 | 4d7c8016a9233ae92cdb8cb4aee69c05d6e75f72f8a39643b5392034df8805b9 | f87eb9511ed89429ea890c1c1f16cd30dc58246b |
| live.m3u | 29528 | de77e7600ae7b8202abd7800e85b0f5139a86ebc9f4f2865de5c7b94f554042c | 0c3f0131d247328aba013a6b89004b7fec5dfd21 |
| ku9-family.txt | 14857 | d931c2195c8f90d2834821bd54a4c92992d170cd6aeaaac2bd5e1c3696a3d6ca | d0ea76cfaab62c144ad216e7ca5c07f9fc839d66 |
| live-family.txt | 14857 | d931c2195c8f90d2834821bd54a4c92992d170cd6aeaaac2bd5e1c3696a3d6ca | d0ea76cfaab62c144ad216e7ca5c07f9fc839d66 |
| family.m3u | 28612 | 985b5c043ebae812db17df68d736c7bd40fea9a64a91adb081c315f651607e6a | 30d41949581525aeceee203da0a872840236bf06 |
| final-publish-report.md | 11359 | 95fd176600847b5016a745fdbdf096c66d841820eab54d6d3db3b79c3a265402 | 4ed9c7292bbe5eaeb67a960167de4d08974b7d57 |
| coverage-report.md | 2210 | c84ba13e0d5592d374893ef38feba873ed3dd68deb8f06c7647b034faad97d87 | 60b45190959e20c69ff4d6fefd980f30e3f4b0fb |
| quality-audit-report.md | 4744 | 24f2c8b375e9f1641abfae9cfe81ba09679b1ff2ae239713980f27eba6f9817c | 5df29aa741182b537cc912ba7374175c70717727 |
| publish-guard-report.md | 1518 | e466155abe302ce2edfcc6291f412df3c1f98e413a5b157a95576de6b68323db | 448ae1ab11616593aa63974182461e8b47df9641 |
| published-recheck-report.md | 31810 | 31b46b93a26f853e413359f991f9e46dae9ba81badf23c8cb71aece789d2c5e0 | ac1b69bc5e5466f8630fd2c30c1393152e3540f6 |
| source-report.md | 8161 | 0ac20c8df2f1fc837b4d4ba9372dcef810fbda8d2db60a9aa5a596f6a539919d | 7e53f2c6119577619771be22ff56c6d72c904b46 |
| check-report.md | 8161 | 0ac20c8df2f1fc837b4d4ba9372dcef810fbda8d2db60a9aa5a596f6a539919d | 7e53f2c6119577619771be22ff56c6d72c904b46 |
| curated-report.md | 1832 | d87fe46900e4abba70be01730055ebe66b46a372e6fdf95e27d083a457fa8a7e | d0580a8f33292a03a71d42e75c8921fbd808428e |
| sources_status.csv | 4232 | 0398eae504653ebb308d5435be736b46acb2b8a940e9ea0c4a89b1db81ba82ca | 321e8b3aa33fcdf9e76e9487c1565d64f1621d10 |
| tv-coverage.m3u | 40704 | ba2d8314c112096b9d6c00123d858ff50eb64d4d4a3bb259de007058193fdcd3 | c245d830705c366bf6a506234acf47d58fee058a |
| tv-review-report.json | 12180 | f400c96774835394c30e61a2f7d68fb122427ea725535182d4a905e0f59bab3f | c602cf4445d5787ecc3c0437e22fb1c53c670a57 |
| tv-review-report.md | 6390 | 5da418ca0c5027d560fbf5aa70c4e41fe0f5d15034acff29c853212d5de241b0 | d296f72bd7848177e9a110e55471f9b795661b8b |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
