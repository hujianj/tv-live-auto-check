# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 328922
Unique payload blob bytes: 265448
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 37200

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 18600 | 1a472f9501488eee75844d478b7f4df0a2765b2462c3e579d0202fce0be61cbd | 87007b689e50799fcd8f626be20cdff7b524c2d8 |
| live.txt | 18600 | 1a472f9501488eee75844d478b7f4df0a2765b2462c3e579d0202fce0be61cbd | 87007b689e50799fcd8f626be20cdff7b524c2d8 |
| live-verified.txt | 18600 | 1a472f9501488eee75844d478b7f4df0a2765b2462c3e579d0202fce0be61cbd | 87007b689e50799fcd8f626be20cdff7b524c2d8 |
| ku9-live.txt | 21896 | fc84d2fbf179a920ae82dc1ea805a82a512f82be6064dea7c8652529838d79fd | 64796ee09fa99065c9ab713dca409dd56a0ed118 |
| live.m3u | 35752 | bb3ad33fb6213fd1865441cc545f0332415232a714601b2d729a8df74a721eff | 5788dee60167621f6c5302bab8ba64736b872cf8 |
| ku9-family.txt | 18115 | b7b4c8d068872eb67894bd0585bdbb0ad0c888ff63a6a87d2bdaceca3c08c66e | 403ef26b5c2a0b9a8eddbcab054be077755dd580 |
| live-family.txt | 18115 | b7b4c8d068872eb67894bd0585bdbb0ad0c888ff63a6a87d2bdaceca3c08c66e | 403ef26b5c2a0b9a8eddbcab054be077755dd580 |
| family.m3u | 34836 | eb91c57bea289bb9c621cc67b4d91f8563724e1398631bc4fe05c39a687bb337 | b7441d50dd7ea73e8827ca3a16e286a2c7a2a290 |
| final-publish-report.md | 11452 | 2c4e3222319c5b068d6943a86ea0e56bea393ecd5fb5c8e1b110bae42466cf78 | 36445912667007b70c96f3a7436d608e4c631f9f |
| coverage-report.md | 2195 | 9a27ec496707032aabe7a3d64351c002f41c5922aad2ff5a6e1d449389ee79ed | fb03448cc5a7b7b0aa69573aba7c5ba626b328a2 |
| quality-audit-report.md | 4718 | 5461dc3ea3cfa9252e38362837409c5d267d445baee8ac4325e82e3dff0de485 | add1383154ad7fdb8cf100d64a841b39b9c6a98c |
| publish-guard-report.md | 1567 | 4c14e1e1353f88ab33e85aec269d4f7dcf5570a4962a92eb860ce108d28daa85 | 079c94b6f67ff255085162555024e9e4c44f1b2b |
| published-recheck-report.md | 28246 | 8a4330cac78ee698588eaa6585e420e0dcbea9ffe07b896e0fa4ae9fb6fc3686 | 81511ddc9a4ec2c744ba2364f36db05627edc1da |
| source-report.md | 8159 | 65c52a313269598e543fce42eed892ca9ceaf8ee0862ef03c9fc86b05d3e8a33 | f1da9a5d0e6914ef92a4a6048263739df7e18e2a |
| check-report.md | 8159 | 65c52a313269598e543fce42eed892ca9ceaf8ee0862ef03c9fc86b05d3e8a33 | f1da9a5d0e6914ef92a4a6048263739df7e18e2a |
| curated-report.md | 1836 | 7af69b37712ad83dc8d88279098cc74d0ac28466aa5ce8ca207e947d1e8c5d3f | e3ad79a8660aec774a27ada6439926185dba7ab1 |
| sources_status.csv | 4183 | dead5e001d12d50f516194c4d3c16183bbb974da1a9c3d825ef25387a54f1869 | 9899e68ef22d4a3c5c5f6349a29a13809eccb10b |
| tv-coverage.m3u | 49546 | 2524fb23e0613493a70a13c1e7040e8caed74cb550c0db8b5f5ff9f05c2f228e | 830ca9bd5edcc7b3fcb830ede1ed5a64e6bd6be9 |
| tv-review-report.json | 15556 | f91a4a27095045473352f9db7f313d3f73cf6efd4f33fb101201f74d66cebd30 | bcb4cdfa342d117fd6a2db7fb8803ef803d348ae |
| tv-review-report.md | 8791 | c59fd6420be179f370afc8e991e314e970f8520895838b1d8301c8e111318a5f | c7f10757a9cfd8c296d25d671975e701612f3a65 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
