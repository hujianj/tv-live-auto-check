# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 320402
Unique payload blob bytes: 257384
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 36914

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 18457 | ca014ac94827bcce39c1dcd5e02c7060f0a04df499c9f3c5b1ae9566d4895782 | ca734fce56fdb2fa8cf81283c643fe30e5838ca7 |
| live.txt | 18457 | ca014ac94827bcce39c1dcd5e02c7060f0a04df499c9f3c5b1ae9566d4895782 | ca734fce56fdb2fa8cf81283c643fe30e5838ca7 |
| live-verified.txt | 18457 | ca014ac94827bcce39c1dcd5e02c7060f0a04df499c9f3c5b1ae9566d4895782 | ca734fce56fdb2fa8cf81283c643fe30e5838ca7 |
| ku9-live.txt | 21375 | 5488f92ab70de0c19077c3281c3c11f0c19543e425ea8cfc80757bd83a094c8b | 673c4da46d7461b8429bd2f5940b020e671cc0f6 |
| live.m3u | 35514 | 2709f0a7e57241aeac1b3c6be24e28456af0e116ed0d41a07d39a0948b4bab23 | 5e363ee539e50b69f110aa6e4bdce7878603d68e |
| ku9-family.txt | 17972 | 786b38a0e6876b2d7c481d5fd8685bd1b6e7bca18e826c2be0f0c1fdd1217df5 | 4b9e302ed2788741768c38cf7915acc8bd9376fa |
| live-family.txt | 17972 | 786b38a0e6876b2d7c481d5fd8685bd1b6e7bca18e826c2be0f0c1fdd1217df5 | 4b9e302ed2788741768c38cf7915acc8bd9376fa |
| family.m3u | 34598 | 2be6c03864249a24a68241215f0991afeaeab6720366f42f48994c1b4e3a4c6c | 40e736aea9b31796948c54dedfd5ad2dae4399f2 |
| final-publish-report.md | 10933 | 5749039151e031950b1029e803f53ad504996d8f76a0d9d6edc74bf297439743 | 127808f738c7ea8da10a88be799109b9886dca9a |
| coverage-report.md | 2185 | 50cd2bd66127932a2c4aba2f13e92bf6bbfe70ae2ac32c698f8aedd8fe2c5097 | ad7818abe724c7a8b7f8c113e9617ea4353cae0b |
| quality-audit-report.md | 4696 | 38a9cbecd0f765e74d10bbb54ac9b96c6d4cfe625696501750d1a54309506cf6 | aa8dd27aa9a555d72245f959da7bd76f09951c15 |
| publish-guard-report.md | 1513 | 65ee70c23afdeb7e3cb54161a94da51ced45650e3da0a402de2ed3bb498d0eb6 | e8ac94b2287a1c6e4ac8a7c223075e8a46c9665a |
| published-recheck-report.md | 26549 | 3a17950b17caf7f5da8f017b031e4f2d9fa4a47ce76490c306bc6a6fce1e4bf9 | 681fa4b0255cfa9fa93aef539210caf4e8924039 |
| source-report.md | 8132 | fbe2132c870e7d9713da12e531023afe7488fa3931fda045c7f14f4527f0e45a | cd266e93dc4b896921f4aa42de66ba7dd8c14b5d |
| check-report.md | 8132 | fbe2132c870e7d9713da12e531023afe7488fa3931fda045c7f14f4527f0e45a | cd266e93dc4b896921f4aa42de66ba7dd8c14b5d |
| curated-report.md | 1834 | b436739ccf0eab91ec65b355a5cf21046620dbf4dc61233dc379f5f2d16c38a6 | a311ef174d9e22ce3e4ea638a160e599e69d1582 |
| sources_status.csv | 4182 | 12794c7961edd9a117af6a3fd8e134b9aac591a7d67f59f20a9ad4e98490174d | f44f0291e9b47ca12beca2f05ba15c9ec8e2bfcb |
| tv-coverage.m3u | 48375 | bc310c26d464f72486d1576784f7caa13d3214f23a559d51aa6a42367f049a8d | 328aab38470827575c45081c0a4c83c79e7e3fd2 |
| tv-review-report.json | 13332 | fc23c561c2693110695515ec832f86d7099798397fcf450f89c259899f3c8f28 | 94a0cf39d127b91b18f7e475399f0573a933038f |
| tv-review-report.md | 7737 | b8a9c3f87e6e373d194b985936214f3ed429485eaa0dcef68cad2fec6f017e6d | f3965a711ce4b3f183a2e1a3050c13a46af84e4c |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
