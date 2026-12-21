# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 308581
Unique payload blob bytes: 250726
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 33334

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 16667 | 5a7cc1fb1ae4bc24d00b3ad3b462dd7e0cc8bec62d229ea903a16b9a14333fcd | 597e151cb9bd42c8f0384284a43222dd8ee6d326 |
| live.txt | 16667 | 5a7cc1fb1ae4bc24d00b3ad3b462dd7e0cc8bec62d229ea903a16b9a14333fcd | 597e151cb9bd42c8f0384284a43222dd8ee6d326 |
| live-verified.txt | 16667 | 5a7cc1fb1ae4bc24d00b3ad3b462dd7e0cc8bec62d229ea903a16b9a14333fcd | 597e151cb9bd42c8f0384284a43222dd8ee6d326 |
| ku9-live.txt | 20187 | 10068e6d46bda70a4676f1f2cab46c9b68f132feb333baf611de5046743f7398 | d1826b3c6dfc131ee3dce93283677886dae2ff0c |
| live.m3u | 32336 | d259ba24b7e40081685d0b67d6a0354ed1e904d417c36f608f26148e00792e9c | 63d45d3a2350ebc7836ac9f0d317894ed15cb888 |
| ku9-family.txt | 16397 | d1d0f9712f1106fd5f58d99c968b298685028ef85252d68996ea36bd5b8370b8 | bae9b5584635f10091ba49afff19ddf7f2750225 |
| live-family.txt | 16397 | d1d0f9712f1106fd5f58d99c968b298685028ef85252d68996ea36bd5b8370b8 | bae9b5584635f10091ba49afff19ddf7f2750225 |
| family.m3u | 31821 | 697536b1e0b123a24c1f0433c5e209ca78e286d3ae8f03d56a73e36b21be60a9 | 62a9ae5b8e01703d3e23eb8c012378d3dbd598ff |
| final-publish-report.md | 11386 | 7b32c1be5bf3cb841415ccd66bf446b95a17404446910679af237cdfa5b91b3d | d5125c18f54690897e0d078bdf0982aca87058d8 |
| coverage-report.md | 2200 | 2c422ce9df0788112f8837bc72b1fc92759f083c8edacd1235a88e559daafb47 | dcdc4ba10a5aabb8ad6619e3ef03f4625b36d7a7 |
| quality-audit-report.md | 4705 | 276639ea6b71871feeff5d84457cf751cef640ce0ea62f1219828e3d754feac3 | f1b1227d70a7b74a290eb0a61b2bc2e34eced2dd |
| publish-guard-report.md | 1484 | dbbc92ee52d4167a491225d5d9a5fe2a563d8a05df893a7bcac9e963dff5f20b | 7773429bc5f501f4a32ad37e0e0e61f410606a02 |
| published-recheck-report.md | 26884 | e05ae5e6370257bfba4348ec34126f7112e92160dfc7c6e7e11e43cfa393654b | 67f16dc8ba80c54e797f638c9777f6ab55be3c50 |
| source-report.md | 8124 | dcbe8e5d4b04c6d6c2cb2246dd6228346a828d986ed21702ca2359054f301401 | 635dc451be76b47a790d08b975eaf747ecdf2f84 |
| check-report.md | 8124 | dcbe8e5d4b04c6d6c2cb2246dd6228346a828d986ed21702ca2359054f301401 | 635dc451be76b47a790d08b975eaf747ecdf2f84 |
| curated-report.md | 1834 | eb8771043a7dfde786d86e7de02fb7f280d4f7714d8f99e3ca2c692e34671934 | fde3fc12a309cdd99a2ba8823fc9cc8809bca76e |
| sources_status.csv | 4183 | 27292a6b25023d0bdf2b2b68369c24b13c8d70f5761ed6d77fda09134c5514e9 | 7e2872272959a96881fd7d8a17b9c55dc019f786 |
| tv-coverage.m3u | 45983 | d8427b25a156b1ceb6311d859f6a164c05ed6a8109f05190e8125fb621878799 | 9dc03aabdf5de19e260c94ade6cc7c095dce8bd5 |
| tv-review-report.json | 16845 | 49f5c310eee37df425fc5fec3e9014cdff2cfef00da0c54bf5b4d9f63277a126 | c0ccb6717529a81f586a57751c91a69500f2320b |
| tv-review-report.md | 9690 | 23dfbad4cf60d31359d1ee4d7a62cd6de449fcce858f03745d3b502a9193f183 | fe44370ce840825c83b513e27f39c7a5e1f613e1 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
