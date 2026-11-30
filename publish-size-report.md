# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 317362
Unique payload blob bytes: 257421
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 34776

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 17388 | 2f81ecf104b73e4516038814ade1803a9cbcc5baa5011f2c49818f7125002f30 | 3f1cc109d9be9e11f78c75617cc0614aabbec5d6 |
| live.txt | 17388 | 2f81ecf104b73e4516038814ade1803a9cbcc5baa5011f2c49818f7125002f30 | 3f1cc109d9be9e11f78c75617cc0614aabbec5d6 |
| live-verified.txt | 17388 | 2f81ecf104b73e4516038814ade1803a9cbcc5baa5011f2c49818f7125002f30 | 3f1cc109d9be9e11f78c75617cc0614aabbec5d6 |
| ku9-live.txt | 20831 | 1178e324d78e401fcd0c11e9a3de0f3e377b3f77a9fdb496553e507209684da4 | be07a12f32b174fd5fa46b5c9fd6188537373f21 |
| live.m3u | 33777 | 6de3f638d97f44ce7504b100f9af0ce4e756d27c9b3fe1e59947a66f8ad2b79b | 18df59b2a9d11f22470ea5515600e11640f55fa7 |
| ku9-family.txt | 17061 | 74e5b9f251a8925ae02a07941ae1c55f3e2718f4cd409c324ebfbe678d49d8d5 | 30ebd15c21ed5d18be07cb0ca44cc76dad234843 |
| live-family.txt | 17061 | 74e5b9f251a8925ae02a07941ae1c55f3e2718f4cd409c324ebfbe678d49d8d5 | 30ebd15c21ed5d18be07cb0ca44cc76dad234843 |
| family.m3u | 33143 | b21f51b3117589f8a813dd07e3f28d1ec6f131beb49964e04ac2d45afec5db2f | b2d2a5fe247ad42553286c32bd7cc9cd5e0bbd9d |
| final-publish-report.md | 11123 | 88cc50355feaa2cd74693ca8543dd939eef18b9d4736aa64079a61c686b75558 | 9d7ebdc3f1cf2ceb2dac2f4e9f6ebb093fadab65 |
| coverage-report.md | 2200 | bb4a76bf629058fbd5891688c5b639649fc4aa0c606f81c4bc67935e73bbe065 | df5c99ddf0b4805d7ba6a90d751e35e66ccd7394 |
| quality-audit-report.md | 4698 | 399b11385f78ab4f0f134a42202e638dfc0b7913586cfe9d20d2adf0d317ad46 | 48aadfa73f140f003f7f758dd0696f97db45af05 |
| publish-guard-report.md | 1567 | 72bb789baac3daee82c90f2158b45fba8e3dfa12de8474a25b6f8de4b70dd733 | 767640deaeb95bac4c47b0705163160641077533 |
| published-recheck-report.md | 28444 | 3b5c327e9c673938993e6430994de9917a79108fd79f097166e741d5d07aab59 | 1b7e4a99084cbc6cb06c6522ac045077bce19955 |
| source-report.md | 8104 | 105ea93398b29779ea4e8cead00b78a1da97ef4f2e16a150f7709d19c09d5ee0 | a874465d5441f4b3febb2044cd997a1e2e2faf00 |
| check-report.md | 8104 | 105ea93398b29779ea4e8cead00b78a1da97ef4f2e16a150f7709d19c09d5ee0 | a874465d5441f4b3febb2044cd997a1e2e2faf00 |
| curated-report.md | 1835 | 81b8e4ea89299af4a584d05336304935e50b2c8d77fbbcf1787f1bec7a5373b7 | a0efc3b6a645219e8d509db79a3c517c08650e74 |
| sources_status.csv | 4181 | 2beb294c3fcf5ebea7664e713702875f08981bee42508c281efc7c00a635321c | 592717f7a7f3508b081034e1712ebd9e9eb59e7a |
| tv-coverage.m3u | 47626 | 4c23f2df9be90b551ffd8f89adb1030aea330d52bbed2428899fda0d44699642 | f3cf48692ac414df9183b4670dbfbfcfa60ca03d |
| tv-review-report.json | 16299 | fbeb658392d4126a06acf087d1531ac09e8d817a061e4906cea74391b6c382b7 | d8dd274d539a5361e3faac230f920bc45a9c1be9 |
| tv-review-report.md | 9144 | 523ecc1f35b124de94253eff4f85bdb010a8eed3a0b2d592cd70d04b3a39029d | 2b8cc934310fa86b714d5d59435236b7c209b950 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
