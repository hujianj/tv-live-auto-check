# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 309127
Unique payload blob bytes: 250014
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 34300

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 17150 | 30d1376667ac629e4c893bd8da64278263835b701de9a04bfbb8269d83200c86 | 5f2e9aa26818648678f0d7b6cfabe960cabcdf99 |
| live.txt | 17150 | 30d1376667ac629e4c893bd8da64278263835b701de9a04bfbb8269d83200c86 | 5f2e9aa26818648678f0d7b6cfabe960cabcdf99 |
| live-verified.txt | 17150 | 30d1376667ac629e4c893bd8da64278263835b701de9a04bfbb8269d83200c86 | 5f2e9aa26818648678f0d7b6cfabe960cabcdf99 |
| ku9-live.txt | 19677 | 149003d329433b1c97db7eb8aae6aabaa64b64764eff335e3b13c5d9f11e52df | 9ca0d764db9a12684d00ac2ab00213bc63a58acb |
| live.m3u | 33089 | 82273602373815f840bc90f2f018a97a298f8da70c2c506b0377424053cdd00b | d3db0bd85008da6b49bd70a519ed9efe41d51461 |
| ku9-family.txt | 16665 | 60fe656732e9a8469a6f31316541decdb3f0cc0ce1bcc59076282940e566c6c9 | ae1cef76697cd0295c7b12103ec6ea907b32f23f |
| live-family.txt | 16665 | 60fe656732e9a8469a6f31316541decdb3f0cc0ce1bcc59076282940e566c6c9 | ae1cef76697cd0295c7b12103ec6ea907b32f23f |
| family.m3u | 32173 | c21bbcd6cad0e2241cd633f01c9e76888d91f6d2875965a9a09ae2461d6e82e1 | 82a5532011f5db108b70deb34cd5352a955085cd |
| final-publish-report.md | 11356 | d6ac2ddc950ff6d1b18cc1c531e70f6a8a0ce3c2252b154f8311f411ddb8a345 | 2a0ed6886b259e9ca1a4dd3e8caaa9f023775936 |
| coverage-report.md | 2210 | efd989367e8b9192aac1d2dc97f59a8018eef04f8bda7cc8fa164c4a917e8f0f | 0d46c87000b9cf374d3fb54d64c906a13fb1b748 |
| quality-audit-report.md | 4708 | 19cd6c7712ae59127adf95b3fc59e49de04f1c5c7e65a0a04eafb0754a172762 | 396cdf998c12dd9edd26dc9596087fd7e3444072 |
| publish-guard-report.md | 1540 | ff144ae977148034636d53265d11504319aabfb10006c8bec55f8ea51443252e | 275b03220e7225cc309dac51a615f46c38c319d4 |
| published-recheck-report.md | 31833 | 1468e415ade77d5c09d7927ee68126621ba310ce30bc8fae7e4c63de2fdddae0 | 6943b94c5ad2f64bb5a4d062c7a46a6e051894b0 |
| source-report.md | 8148 | f4f76f26f593ab800ef9e5117395f197ffa7e00c44cf302b3a2496ca82f1f2bc | 11f99f1767bb230e228266836963479255e89001 |
| check-report.md | 8148 | f4f76f26f593ab800ef9e5117395f197ffa7e00c44cf302b3a2496ca82f1f2bc | 11f99f1767bb230e228266836963479255e89001 |
| curated-report.md | 1834 | ece89d1755306ee6bc719c5a8ed7179f601cfae5034d08fb551c75a63666a666 | 286fa4ea36d94b1a18dc241987a8c949438fa848 |
| sources_status.csv | 4175 | 8f0d9e9573a7a5bdff56867a6d2ece3dcdfd1275a49fc607b0a4a9f78777fc40 | c8f88ee57cbc341ef4372163696f886ffb52b755 |
| tv-coverage.m3u | 45350 | 7c1d1378de24fc545cc00ffadf946aff05db3c77a08f211e626a17e03a126bbd | 87db28d0049e576599b937bbb9d9cc8d74c0b125 |
| tv-review-report.json | 13143 | 3f500487a7e635c5f54a3520dbfbd107f9d76cfeabba4828a16763b1f15febd4 | 2e0fe129531987796289701b90d41c3cfd4950c9 |
| tv-review-report.md | 6963 | d9ef51e7dec2d8076c5a1665b6e4c601ff92db2b386da4e97183411f47eea53e | 6fec111dc24514b79045b296bc0c620183501cb8 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
