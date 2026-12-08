# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 315958
Unique payload blob bytes: 253635
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 36434

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 18217 | 341deacb8c709d8ad879c9f1264c9a3965e1c67b457a3f8ab711e298c1879a84 | 78db2b6d528cc1582de4c50787a7dc292cdfad1b |
| live.txt | 18217 | 341deacb8c709d8ad879c9f1264c9a3965e1c67b457a3f8ab711e298c1879a84 | 78db2b6d528cc1582de4c50787a7dc292cdfad1b |
| live-verified.txt | 18217 | 341deacb8c709d8ad879c9f1264c9a3965e1c67b457a3f8ab711e298c1879a84 | 78db2b6d528cc1582de4c50787a7dc292cdfad1b |
| ku9-live.txt | 20423 | 0084ebe8f796b43b1e90f6d2b2582d8ebaca54f3120490dfd643734419984db2 | b0b78cdc3fce390c5ed850d7db8eafd9e1558ea3 |
| live.m3u | 35091 | 3c11873830d65bf86999c11bebd0972cf896965f4bb3fbcae1152c0ec8582ed2 | 3afa847a546f9e690d7bba16ca6a2ec0d5e346f8 |
| ku9-family.txt | 17732 | 473cddb2c4c835752a6675756300181b99e02d187e635cd0b1fd9265c22a95f8 | f62b0795e2c83137ae2f013dd6a687e0ed182caa |
| live-family.txt | 17732 | 473cddb2c4c835752a6675756300181b99e02d187e635cd0b1fd9265c22a95f8 | f62b0795e2c83137ae2f013dd6a687e0ed182caa |
| family.m3u | 34175 | f2dcb9d372ec9c9e0894a83763c6caad47c27cc2864b2178880e4faeabeec35f | 95932f4f190fe148566f319dbe3b6979e759971a |
| final-publish-report.md | 11395 | 0b613ddd2c16b80c147e9dcdb28c02f5c7417032659005345c200ea0ed935ad4 | 49585cf1610abac582574b2312c8c7ad47aeb0da |
| coverage-report.md | 2195 | 478b47225d2b225e67ca9571aa3da042240bc71bb173ff14b8f5493e62b29681 | 1a78d0d4b11dad7b52985eee1c3e85c459456b5b |
| quality-audit-report.md | 4708 | e40eedb61ba8b03b5cac68445be5b32755888239488bd7d699e330c984f5bbcb | 8af8d32bc02694d12630e95ce02c64f877168923 |
| publish-guard-report.md | 1564 | 8203bd68f465b550a938af33320f0cf3c981a2ea5b16dd93dcd946ad69778a71 | dd8059fe9d3bdf2fd5a8ca10df65774c1b9695cd |
| published-recheck-report.md | 28968 | a7067a8479eb495c4c62888ec09e2b2b78d0294e2afa90b924fb6d219a9dd8ba | 0a1cf91eb1757680b08e0127fd6771590f0153ab |
| source-report.md | 8157 | 8b6cf63259d202b0b6e85df737a07eab782fd1ad307d3fbd6e28433d1e4639df | 3eb297a21e1fb69cf23e4dbd83fdff65e513e53f |
| check-report.md | 8157 | 8b6cf63259d202b0b6e85df737a07eab782fd1ad307d3fbd6e28433d1e4639df | 3eb297a21e1fb69cf23e4dbd83fdff65e513e53f |
| curated-report.md | 1836 | 6a82b81aa686e20b097554dcb2dedc9c00886637e605ec59fa9e5ca2b2cb0ee3 | 789eebed9161dc2168098ba581f66eefe6e8c4f0 |
| sources_status.csv | 4183 | f8f7cdc0cdffaaeb48d92a457ef0e9bfce4faf4ede706f379ff18409fc5fef00 | ba37f419bf599787bf0ce2bb41a6c68047a967a3 |
| tv-coverage.m3u | 47007 | 0c1bf7cf59b03c185bd9f6a19724b93ad870d6e62c3391440176afe3eb2c7693 | dfa1357d189f3e1d134121cdd177ab78c5e2de0b |
| tv-review-report.json | 11692 | 5e7f4304cbd8d4511cd57e4642ed0d59ee88109b7746bb5bf60140a1605bcb5b | ac2fb293b0e479fc60844667bf0e6278cf65865b |
| tv-review-report.md | 6292 | de90907df05f99a7c6b5abb7185d096738441d44f6758d7e9342707b516ff827 | a124b4de892e2f772775d9ab68f0bfbe8d92c43e |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
