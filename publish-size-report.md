# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 318525
Unique payload blob bytes: 255904
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 36636

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 18318 | 22e815d6a66c2c5286d6ef00c069bb8328189a265fe6e88579f029b09639c4ea | 0081a87d730001f9374fb737c333dd2964e1a675 |
| live.txt | 18318 | 22e815d6a66c2c5286d6ef00c069bb8328189a265fe6e88579f029b09639c4ea | 0081a87d730001f9374fb737c333dd2964e1a675 |
| live-verified.txt | 18318 | 22e815d6a66c2c5286d6ef00c069bb8328189a265fe6e88579f029b09639c4ea | 0081a87d730001f9374fb737c333dd2964e1a675 |
| ku9-live.txt | 20368 | cf3c5acc17292aa782da312a3acec1534b1b0ac80d048af7557af5862e85d7d8 | 6c452705ab0c576fdbccd6aa2ae46b968fb3303c |
| live.m3u | 35440 | 858a889789cf638b8d45e112929bc42fe74e8f4b4b51bed8c9effaa7612c1ceb | 2555b1373418f6303912cdf1c6639000a2c83525 |
| ku9-family.txt | 17840 | c9948cfa71b0cd2ac67dbb1f5b6cab87699e613d2cf728c6febeb5ccd405b060 | da8cc356cf54ec4befc69a33635ef3b024517ca3 |
| live-family.txt | 17840 | c9948cfa71b0cd2ac67dbb1f5b6cab87699e613d2cf728c6febeb5ccd405b060 | da8cc356cf54ec4befc69a33635ef3b024517ca3 |
| family.m3u | 34531 | 6934b0fe1da7b78d29831edbfeb82d27187ae7d730e6d8323c877d8785f93689 | 773518059a2d246df9d6c3598112deb81694f1ee |
| final-publish-report.md | 11272 | 6fa42df9f6b19f33e6275f61c7db78ed28480d34c508f5f977627cf0911b29d9 | 2e0de4fc25e316eed92c057e29d3769872a84ff7 |
| coverage-report.md | 2195 | 3c28004e84b9cf6846d476ba50b6b48d82dd655a3f72716ca142cba72e6df405 | 1bbcb747cb654c420717a38e90fc980290d0a0d3 |
| quality-audit-report.md | 4695 | 55b4557f575295656ca183448392a30b98bd09b72f8d84675cca58bb88498add | 6cc917212e07fa8dcd996893392ee03aa2239e56 |
| publish-guard-report.md | 1567 | a09e09a8c855e3983695be04964beb366a519adc5c0839d6b8d8ea069f8ae427 | 078fd734b42fc2c3ac8223a9df35d0c234c0e59b |
| published-recheck-report.md | 31972 | dd6a93921cd53434d9f3e469d0212b2202323fbfb9cd645328c103fd7e1e41d4 | 997b16471fde65396d4cbb68734ea10833c6d143 |
| source-report.md | 8145 | 3c8f07ba9806e6c8a3140d6dda914e3dfa94326dafdd5526eb1433dab392ac3a | d67206ae0889c857f10c9e0111d7353d06b2bbbf |
| check-report.md | 8145 | 3c8f07ba9806e6c8a3140d6dda914e3dfa94326dafdd5526eb1433dab392ac3a | d67206ae0889c857f10c9e0111d7353d06b2bbbf |
| curated-report.md | 1854 | a3f590ef200b909389573f064f0317b10cdc03e9e36a725fc8b6c662d7682792 | 4c1eabb38abc656b01ff2210391ae29674602924 |
| sources_status.csv | 4181 | 222c96645625723cf8b88192cc48375be2eff2860c12d8152b4f3edfeb6f96b5 | 7c2a2e55df1bb45168c6ae83789e8592980a60f2 |
| tv-coverage.m3u | 47112 | e963af420c6405d840bc0148ebbf5a2175ca40dde7edf80ce21b536d1b58bf74 | 622707a1ca52d2f790b61efb792195ce7c36d0b7 |
| tv-review-report.json | 10712 | d941dfeb2dedd10fd42c30d68b65c301ee52b43f8748935b408b9652b3e179a5 | fb07da2b3ba51503311e3fa2d8ab8fa89712f969 |
| tv-review-report.md | 5702 | b8f7b92176143666d9511f0de4e5257aee8ed1d18b82d5aada722d9462c9ae11 | 2b210af8a9c95aa6fa0395c0e9cedfa6113ba595 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
