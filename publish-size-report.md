# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 320984
Unique payload blob bytes: 258878
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 36300

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 18150 | eca22e2cd7a70140a2f487ecfeeae8021572bd1aaa5c93025591498a0cbb0934 | e3da00b92bb3d913b2bf259da00613ca9d4cbcc4 |
| live.txt | 18150 | eca22e2cd7a70140a2f487ecfeeae8021572bd1aaa5c93025591498a0cbb0934 | e3da00b92bb3d913b2bf259da00613ca9d4cbcc4 |
| live-verified.txt | 18150 | eca22e2cd7a70140a2f487ecfeeae8021572bd1aaa5c93025591498a0cbb0934 | e3da00b92bb3d913b2bf259da00613ca9d4cbcc4 |
| ku9-live.txt | 20840 | 701510f494cf62ed29d4e3a89e4103e04dd3a67bf8cf70c0392a247663a31a42 | fc9506924ecc1869891341a3d6a7c697b156dbfd |
| live.m3u | 35225 | 4ac94e8df5935fea2882739edf1dc85992960f1aef798dc906a8c077865367b9 | 874a50ac3a078a97d2a2ab8e9410dc0627782b51 |
| ku9-family.txt | 17666 | 004f78031b54efdf1dbd2b25cd3fdd7ac828efc0e7449502c22a8e544bf118ab | e52c0a4f34be296f87173b1603fedc50680c6682 |
| live-family.txt | 17666 | 004f78031b54efdf1dbd2b25cd3fdd7ac828efc0e7449502c22a8e544bf118ab | e52c0a4f34be296f87173b1603fedc50680c6682 |
| family.m3u | 34310 | 3d30e73d8160d316ddf0be4f1db7a4535ed9fb273dff947a824e8dc0edad71ff | 5961edc05a380c81db3ce41f8d84e7bd4e54c643 |
| final-publish-report.md | 10853 | f6c18939aa51b7f0f396a44c19e61c5b3dc751f01f2be19650c6897c32c62e3a | 2f161c7b816fa2a971a22b8fd33b30bfa16078b2 |
| coverage-report.md | 2175 | 4bdac98ac258b12345ada72cabf5de67308d0b48e7918d6b096222e9e5a1aee8 | ee168bcdab455601931dbf98186e8140ff3b1678 |
| quality-audit-report.md | 4695 | c31fba526acb1302233a28735351c33f8e0634656ff8abcf9a9a6d34a3475eb1 | 6175a21970a29f534c2390a76d9f671b664e1857 |
| publish-guard-report.md | 1516 | 9660e5f4658364cbc24e753db4b21640a6e5515967568d48a885510981dc8539 | 6bb1f541d462e911d343a9149c357d1291ab73d7 |
| published-recheck-report.md | 32377 | 9426f4331d98f4b71cc65dc25bfdeb107aacd3814673031a8b0a942c01569ee6 | b350bf69ac0ee31660cc7ebc9b42c23aeb0e4b4e |
| source-report.md | 8140 | 3923e89e29a6b41a6f3d802fb4d7c10f38450d9008efdeba5b1016ecc2291bf6 | 0b63b6d9a58db170d91d0f315815c394290b26d7 |
| check-report.md | 8140 | 3923e89e29a6b41a6f3d802fb4d7c10f38450d9008efdeba5b1016ecc2291bf6 | 0b63b6d9a58db170d91d0f315815c394290b26d7 |
| curated-report.md | 1834 | 26239c2bb8ad17afb7a75a990e842da4dca8adca99ee67ba016f5215b1afedf5 | da019523912a0ebbafea8365e11aa4e11bbe299a |
| sources_status.csv | 4182 | cfe991eeff597ab9bd80d66d11f91f4135c2d1fc9477f8bbf85a8e2e4c4fb825 | b97ce7b185152ddcde09527f8d10dd912d8c579b |
| tv-coverage.m3u | 47567 | 65b40ba117ef08d01a769ee570cece9f6358de9e9a58783151dd429bdeafe082 | d93a9ffe2e8d63935f1eb021f77a070d8b331859 |
| tv-review-report.json | 12179 | 98fcfcb748c5fe997a797d0bcb1e5fb527662e2e42e8a616062daa3ab67611f6 | 9af39ec19af570b8e3f97c802d56b690ce20ae6c |
| tv-review-report.md | 7169 | 21acee321b0ad0ec8c1cd08dd23d4a70e4edf30591981cdae17abf6daa74a8b3 | 8661cbc9fb1955b8a6903f0a494091c7da527365 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
