# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 296909
Unique payload blob bytes: 237415
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 34510

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 17255 | 785f71c3015fae997001a672859bd8a8b1bc8c4e37583edcc3d4ac31005b454f | 4da8e38568aef990e5603c255952ba4111414335 |
| live.txt | 17255 | 785f71c3015fae997001a672859bd8a8b1bc8c4e37583edcc3d4ac31005b454f | 4da8e38568aef990e5603c255952ba4111414335 |
| live-verified.txt | 17255 | 785f71c3015fae997001a672859bd8a8b1bc8c4e37583edcc3d4ac31005b454f | 4da8e38568aef990e5603c255952ba4111414335 |
| ku9-live.txt | 19001 | 7287500e3bc2c5c91df98e9720df9cb2083d7a8a56189942b168179cf9a0e199 | a97d5bbbe1aa51136ae94868d4d5af6926f72a90 |
| live.m3u | 33337 | 156bfe758892caf18cc65b87d0039363929a35173fe1077d2841723addaa7abc | a026c68036a399785cb5dfe935b18751d632b2ca |
| ku9-family.txt | 16770 | fcd31995324ddbaf3d93d9125ec0a7a2f2f6500e4b766f31a2a7ea95b795e46f | 4f0c408206255d1a835e0ed00367b067d55efc10 |
| live-family.txt | 16770 | fcd31995324ddbaf3d93d9125ec0a7a2f2f6500e4b766f31a2a7ea95b795e46f | 4f0c408206255d1a835e0ed00367b067d55efc10 |
| family.m3u | 32421 | ed7136cda2513804ff4059e1734cac0e169915772572c2f4356a7c44407ea468 | 3f49df81bd7d1ba26019bae024ecb230861661eb |
| final-publish-report.md | 10853 | 4e2117b00e579dd2f8527fd1f87f9ad20888d0fdf5adaefc635f839157d174db | a1614fc1e1d3ab029c5056caebd781d6b06e1e08 |
| coverage-report.md | 2185 | a532d55dd567e0940c7953a40f1b5d1981471f82223672170160321e9ba8270e | 338b63d5f575c7422c5fc34304bed926f0a2be5b |
| quality-audit-report.md | 4684 | 7f12f095bcacf20fe746e8f4b42fde7c3b9d66862d6be92da264fb85eaa14d53 | b6bce8458da469d15672488350f80fd49171c88d |
| publish-guard-report.md | 1522 | d1bc22f0d8e0398a3b4c3c4b4d5d64d9b659d26cc7d4b4534d25a4cbb479d8c9 | 9119e706446c8335aa686bab8a3e0afe0970710c |
| published-recheck-report.md | 27356 | bd39bd950cf19d7a8e142f3237dfd1a0a28444a2286eeb0289b592c692a086e7 | 09273d4641cdbf746e69d81013ee46432b15f373 |
| source-report.md | 8214 | 98c28aa1bf4b7702dccd0432086d00014e8c2de16d9812b008d75c3fe4855dc7 | b318bd74a2e4fe99a5164fb0a939fc69537e4f3e |
| check-report.md | 8214 | 98c28aa1bf4b7702dccd0432086d00014e8c2de16d9812b008d75c3fe4855dc7 | b318bd74a2e4fe99a5164fb0a939fc69537e4f3e |
| curated-report.md | 1834 | 950e075a762c9629f97ce627d723d758751c9ed3e9e196fe632c9b9fc984cd12 | 20508111bce492b75dd924627a3b8d11919fd62e |
| sources_status.csv | 4240 | 61d60054517c906c177a5ba98a904818696f0def31665520e7d8c8d44ff9c434 | 10558182009be531750effb3fef0a7a4fbb2f1df |
| tv-coverage.m3u | 43860 | 08eef85d506a9e730e2a808bd1d0e8b7dc25b0b4249561726bebfe9415c16365 | 57dc74cb869c3c068d4cf8861b26509a0f0b3542 |
| tv-review-report.json | 8959 | 632d47b8bcfb3883c7dc5c2187af39077e4580265ce4161254fa5ea812730d12 | ae866b7fd32a947d73a9ce1b4f021bf23ffa48f0 |
| tv-review-report.md | 4924 | c0cdec6d6f9adb86d3e94976f2ddd1dc08384e3aefc408273ea5cebb9576cbad | e334ea44b18f43fa34d8c03929f89c07b0ddc3f7 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
