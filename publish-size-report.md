# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 275529
Unique payload blob bytes: 222031
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 30538

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 15269 | 49b7829705b28c9021b5d6afb7651561f4fd5eb37dacb76c8c1261c68d3a589c | 62d3dd8562c82193d770f7ca4b23cfa00c804562 |
| live.txt | 15269 | 49b7829705b28c9021b5d6afb7651561f4fd5eb37dacb76c8c1261c68d3a589c | 62d3dd8562c82193d770f7ca4b23cfa00c804562 |
| live-verified.txt | 15269 | 49b7829705b28c9021b5d6afb7651561f4fd5eb37dacb76c8c1261c68d3a589c | 62d3dd8562c82193d770f7ca4b23cfa00c804562 |
| ku9-live.txt | 17399 | 4d6c7539846ed64bafad520a48e1ab28b7ddaf4e29ffaffa294a7fd15cbea145 | f9761f0d03935e6730faad196bf40683ac6195ca |
| live.m3u | 29464 | 1535e86764e595a5afd8f25121b27136d9e3eb9ee952caf5213f9d48b571bdf0 | 805d763e97e5be4698191eac6545e20931f3b68a |
| ku9-family.txt | 14867 | ee11418fb33f3cb7ba4e020b38860d52c53018a2735e3bc22a896b1a7effbf76 | 95cd9f2b8bdf9618987e3597914e276847060d76 |
| live-family.txt | 14867 | ee11418fb33f3cb7ba4e020b38860d52c53018a2735e3bc22a896b1a7effbf76 | 95cd9f2b8bdf9618987e3597914e276847060d76 |
| family.m3u | 28693 | 1687f302bf26e311e46816314d904e8424e3a0262b7444baf53a39741eaf724f | ac7ddbd34205f3a8c6b6eddd1977a6f38d6a352d |
| final-publish-report.md | 11361 | 44015b442cfaf73ee8022a5ad4a232a36ec3ecbd19fdec3cca8bbb774ab9c6e5 | c283c6b68a98b7c8c17244566a5316b4331f1245 |
| coverage-report.md | 2200 | 12ac7591742db2ec4e38bf9130a85da90823361db703a0cac4b83c3e7c56923c | ff3f4c956725be0d650decc27febdaf4120d01b9 |
| quality-audit-report.md | 4708 | 984a82210af17e72d8376ddb53a0419dc0fe2528b61e61a0fabff133fdc2a418 | 65186d0f9a00235f3a7919801e9a347e40f09129 |
| publish-guard-report.md | 1476 | b2d3c0680253bc8a824293d5c433c828645867726f9d6d4f649d9466bc5fb140 | b27788aa9bdca795b3eb642853a51bc1be60c6d2 |
| published-recheck-report.md | 25420 | 99ed94ef58003cc98e5d5e24dfd463a6deb1e740e1a4c8dcaa40342799d18a8d | 9e0e1376b4afb4a429eb15acc24e0614677c1dcf |
| source-report.md | 8093 | e3d20d0dff5d6d8c323cf65061c4cf48945f8eed04d3a08a4ffd1d17afef0be3 | 936af8462587c3f1694a72dde82fb18327c10dc2 |
| check-report.md | 8093 | e3d20d0dff5d6d8c323cf65061c4cf48945f8eed04d3a08a4ffd1d17afef0be3 | 936af8462587c3f1694a72dde82fb18327c10dc2 |
| curated-report.md | 1834 | a6ff770931569631cd6ca4b94a7331022234ed47245bf9c1755c3073a12b5d10 | 8fc80ea499685976637385e4c150d1a5ea601716 |
| sources_status.csv | 4120 | 83054474e5a7404d953aa397e4bf901c4461490dd4de35d25dc0c0d748ed777d | 0ea50a2ffec4a51a17b2267f978193716c65a628 |
| tv-coverage.m3u | 40180 | 4b5d3cbe45f6a647bac5527802729e98b4aa0f71cb74e9943b7cd7c3fdb3eb97 | 6e235b6cc860885f6cfba8fab4bbc729f6a08041 |
| tv-review-report.json | 11076 | 5f7f1b4469e2cd49eefd4ddca58483460892fda7e1643822b22d3b41c19bdc11 | eecbb3aab07248b2957b78b44d87d849cd6be3da |
| tv-review-report.md | 5871 | 7d1abd3e8d075d4314c6049013aafe11a823ddfe0390389f774426b17e9ffa78 | 8cc8966c1b15b0865dcf8a4bffe7732fc9d20bd1 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
