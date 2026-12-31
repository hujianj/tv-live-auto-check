# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 268354
Unique payload blob bytes: 216677
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 29184

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 14592 | 08a4a56e65ebe543f4b6f8ce4c89dfe601dea23036d8030d21602f5cad0d4a9b | 6bb4fba0d46fd76def0576f559865f2c6a4b2092 |
| live.txt | 14592 | 08a4a56e65ebe543f4b6f8ce4c89dfe601dea23036d8030d21602f5cad0d4a9b | 6bb4fba0d46fd76def0576f559865f2c6a4b2092 |
| live-verified.txt | 14592 | 08a4a56e65ebe543f4b6f8ce4c89dfe601dea23036d8030d21602f5cad0d4a9b | 6bb4fba0d46fd76def0576f559865f2c6a4b2092 |
| ku9-live.txt | 16880 | 371b40aef5f1d71a979a75c5b50fc7a179b3e57f3a08577a1a95f0abebc7eafb | bbcfc1e73fdc34ce2df37388a165800dd6200704 |
| live.m3u | 28288 | b60afcdd77934d450264796425681e5ef351b5394b52fa07308292ec98aba2b8 | b31a3efe42a864c1aa2a26138b33fc9e69ff4021 |
| ku9-family.txt | 14265 | aa158e004dc1aa177b755f67dfea1a777c008df2f555428ae2d2b127c2e1d0a3 | 9e12d667291b860aaa85ee7bb934a9bd99a7273b |
| live-family.txt | 14265 | aa158e004dc1aa177b755f67dfea1a777c008df2f555428ae2d2b127c2e1d0a3 | 9e12d667291b860aaa85ee7bb934a9bd99a7273b |
| family.m3u | 27654 | 77aae27b5d65835eb4316ee4fb75995e7047d601afcc3914861cf0769635bf78 | e82d282a07fc3a311095afdfab5c1a7465f0e163 |
| final-publish-report.md | 11325 | 41c3569d779afea1aa98fb3cfbf01ced9efd66d27fcb591b2e0a1c93c0e21ff7 | ada5417f39f2acde486a87b660d72cf04e0f80b6 |
| coverage-report.md | 2205 | 30e0f05c808881d2d39f4f8147a90cf856e33177204e63292097f7fd885de46c | ba4de8f703789f2c3fe8704e3629a09dc42e8089 |
| quality-audit-report.md | 4713 | 4acd8c48e5fa02f5e6b4062f8cc9d5205c285d771e8d802b082f4c62d7256201 | 5e2ec0081c8dd648b527d7b39c043511f6a176d0 |
| publish-guard-report.md | 1584 | f0bdfb329a6b37ec3a3fcdb64a0cb29457222855877758a233899172ec44b230 | 65e88236f1652f05c6a90e38a1e041a7e709da45 |
| published-recheck-report.md | 23397 | 8d3f91e00c799379a6158d1666e5d4788645e4fa4cc861d0d3af47fc4d53008e | 79d3ea975561e717c13be700ea4d6d9fd2293cfb |
| source-report.md | 8228 | 32ec1d2bee2b4cdf6976944b3aedacfc6436b829aab8440eada9ceda117d465d | 8ead5aa6e3b27a2aa8366a0afff037fa28f034bd |
| check-report.md | 8228 | 32ec1d2bee2b4cdf6976944b3aedacfc6436b829aab8440eada9ceda117d465d | 8ead5aa6e3b27a2aa8366a0afff037fa28f034bd |
| curated-report.md | 1834 | 06041e8e08b168b06e219c1340c0f4ca707748e474de46b74f89a91a12ad3019 | e5b96c69a262a56949b0233287323b141c460605 |
| sources_status.csv | 4240 | d74f36f6e5e78b059fca38427dffa8f917995b78eaf210560d854d78eff59833 | 6c081ad1cdb39e584552754a906c458a9c857d1b |
| tv-coverage.m3u | 39141 | a2c831d0fdf30c563b9859d990ad67d625a434abb688778f2953a40a97d0331e | a4226aa2a9f8cd10e1862ed671f6c487bf068a92 |
| tv-review-report.json | 11963 | 60b12a9a3cc3e29f9f9b9d6e92536559087a62f1b0b6fbe0830f035fe03687fe | f2f09f661e6033e5b6d7dfb5885fb5d3b42c84dc |
| tv-review-report.md | 6368 | 64b8cddac7f291fa38a19eca2dbffdd70b2472bc73b9b4efba4754bdbc8cf803 | dadd4b956f3e2e40f8efd4b53840008768547c4f |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
