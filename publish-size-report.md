# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 327456
Unique payload blob bytes: 264438
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 36792

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 18396 | 22648f350567d76f306249a043fe65243685795df8e7df869422bc647f41102b | 69131cc54322e8bd286d78b7139dc17162d1d2ba |
| live.txt | 18396 | 22648f350567d76f306249a043fe65243685795df8e7df869422bc647f41102b | 69131cc54322e8bd286d78b7139dc17162d1d2ba |
| live-verified.txt | 18396 | 22648f350567d76f306249a043fe65243685795df8e7df869422bc647f41102b | 69131cc54322e8bd286d78b7139dc17162d1d2ba |
| ku9-live.txt | 21777 | 0a011cad0181df0c4d61b35a67bec51b268a1865ac5eb9887f16fc8c570951fd | f19fc3bf7c1bb21f04d8dc527d0ad5445829349b |
| live.m3u | 35470 | f76e492d1ef35c41ce42d5db36a3ba282cec0c5a033cc00766948e3b13ac54b9 | 253e592fc5ae736b0b82850d270bfc2dbffe0501 |
| ku9-family.txt | 18070 | 1216a0a412bb262f429345d952823da45beee3e7ccbe771102fcd87a800d49d5 | 8cd6070663a79ebc844ee20dc01c3bcaf852360a |
| live-family.txt | 18070 | 1216a0a412bb262f429345d952823da45beee3e7ccbe771102fcd87a800d49d5 | 8cd6070663a79ebc844ee20dc01c3bcaf852360a |
| family.m3u | 34837 | 3f296ba13b53a60b448b1ba001ae72b290bcd963aa380f832fd25f790e8077dc | 68fdb90ae5606b3c1780cce4c470d5ed3ac23cc6 |
| final-publish-report.md | 11401 | f54edd6834c3d6fa73637b8eac501785471d27382dd96b0fd14b926bc9a1bb97 | f21c5fc279c994a310834b7c290189dc71838f98 |
| coverage-report.md | 2200 | 1e1070065c70c4f99ba2b9058cf289312efcdb3356ddb35d36ebb2522aeef0c5 | bf83ca5d9707df7ccad6de0bfcb1283d1fd6df5b |
| quality-audit-report.md | 4709 | 621ae8f9ff88e22d0c303f6f04853dcf85d3538c98642e178fca684af79dddfb | e79f6b3c532b5128c098f8578e08b36383cd8d33 |
| publish-guard-report.md | 1586 | 2f15d926b5d693f50e17a878778de2876a9d499f48b888f8c8c9283583a2849d | 68629f0459e00cc81d2a89bb0dee6825b9c5f3ad |
| published-recheck-report.md | 27028 | 8e7e6c56f04dd0c3aee10361e46238f710fe5419efedca98d2014c8e7ef43f33 | 2d63b33073033b3c81c3b68696e15dc080940b29 |
| source-report.md | 8156 | b53cce8948004a4b24ffff5a4787319b3431c2a53f929fe9831a3f1e45471786 | be3353f817e685e8b1cda7a8c29a33ea86be4496 |
| check-report.md | 8156 | b53cce8948004a4b24ffff5a4787319b3431c2a53f929fe9831a3f1e45471786 | be3353f817e685e8b1cda7a8c29a33ea86be4496 |
| curated-report.md | 1836 | 17390454f5b0e09dbf55b6c3b9a8aaabeebbea7a6160e86ffd85a5b68c66de55 | 51c5a42ab7d9d3945b357c9dd92edc86189e3900 |
| sources_status.csv | 4183 | 235a267768663924da7d61dbfd06eb233c4897fb8c530c33f8619c5848bc0023 | 4179250268c867fdce4671c4af0d9e47384e6e30 |
| tv-coverage.m3u | 49421 | a39f2a987a387b2063cbfd252ce9addaa5141e90e3a3a5189a1c66fb918d681a | 9072bb73f69e745dbc95462398c0409d3f938a5a |
| tv-review-report.json | 16164 | 8de19a38a9e1e30061f1aa7623fba2fedf65d518aa79ecdd0f770dab1d1ed657 | 02d7170c5049e3ee81722d16ba101620e0588cb8 |
| tv-review-report.md | 9204 | b32609de60d85a33cd2bf095ab7a4647239c55c57739eb4d4386e8690fcc5a22 | 9c3493b9afa1403e160be78edfdf047bb41fd4d4 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
