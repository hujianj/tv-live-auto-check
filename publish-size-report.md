# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 329203
Unique payload blob bytes: 265392
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 37426

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 18713 | 19d51e1bde63bc6b931685edbc1043059db7ef06d0ccd901d09bee1e9583d026 | 98eeeeb9882da379ae0def83e8d416f4c929fc78 |
| live.txt | 18713 | 19d51e1bde63bc6b931685edbc1043059db7ef06d0ccd901d09bee1e9583d026 | 98eeeeb9882da379ae0def83e8d416f4c929fc78 |
| live-verified.txt | 18713 | 19d51e1bde63bc6b931685edbc1043059db7ef06d0ccd901d09bee1e9583d026 | 98eeeeb9882da379ae0def83e8d416f4c929fc78 |
| ku9-live.txt | 21472 | a0fec4c00123cbf26e7926ebdc26c383c1a18e2684282e29bd348b15cd7ce617 | 96fd396603cb3d46c38e3cd1d03905ceb8e0a740 |
| live.m3u | 36038 | eed70eeb7aeb2c944a671ac029a47564cb6d4e4b49acacca4f9c0719930542b6 | 5b0c0399000e06def308bc26a627d0dcb6b7a315 |
| ku9-family.txt | 18228 | d17305a45d6bc2f0ca930778d3c0d7f5e01571fbabb1607e38eee59ef2933016 | 458d82abb30b526f420ae5aa93a181c31bf03ab4 |
| live-family.txt | 18228 | d17305a45d6bc2f0ca930778d3c0d7f5e01571fbabb1607e38eee59ef2933016 | 458d82abb30b526f420ae5aa93a181c31bf03ab4 |
| family.m3u | 35122 | 340030c2291fea40754ffa97297c1958d12e62a359fac4bfb71c307c7e0502ca | 49cb3373d2532cf6d75d83831d1d0f50ffc155a6 |
| final-publish-report.md | 11387 | db70ec429347b05baf2f57d9d3447a358894e58d0db2fbbef71b6dab37b4d2bb | ab0b0c96598bbdaa2504eceb882f1c7cf9b6f1fd |
| coverage-report.md | 2195 | fdfaa23927f00d3bba2858070bab9e137598fb4a1ba88ddeaae09c3948941855 | 4efd5afd059f8b75d6b5b0d655ec688214ebd798 |
| quality-audit-report.md | 4709 | b6d16e2528c78bb4e76583bc15412eafda30db17e1122a10b08034f10aec753c | 4497045a6a57a293ee068d9a2030baa9a62a4a51 |
| publish-guard-report.md | 1586 | f33b2736d203a52562abc65e1d6e9f013c961609d0a4e01aa500431c8a4629be | 1efa827954798b71e4dba126bac78eaf21faacac |
| published-recheck-report.md | 32029 | 3e32f89aeaaad4f29c5b808ba53418cd3356634b7a0cd7341fb76410b2b191eb | 5cc747fc35b5f5c563af39ed6ad2857af7250a1c |
| source-report.md | 8157 | b6319343f073afd430a4d4fc9364ef218bc44c0f500cc505050c76ee938ea2ab | 23a58763ef23b21c12fca1c8382e227ffffa568a |
| check-report.md | 8157 | b6319343f073afd430a4d4fc9364ef218bc44c0f500cc505050c76ee938ea2ab | 23a58763ef23b21c12fca1c8382e227ffffa568a |
| curated-report.md | 1835 | cae5fe139afc5cc0fa471637e063aabc1cef8ec67528ff76e2496e82c3a43cf9 | c0dae08995e4edc498a1c1e450d17751e5defd8a |
| sources_status.csv | 4184 | 865d26e5bdca831e88197ecde19598ab03f87d4a43838ad0d0699066453ae131 | 9c686d54dfbf9d2b81b941e9a751f17f753471fe |
| tv-coverage.m3u | 48986 | c25dd91f788118a86e61961f5e28aab9c05d7e3111dbbdf3d50845fd33512132 | 3284c6b1215ae706d0d194e7059edf8722c3c378 |
| tv-review-report.json | 13368 | 25f3a59b0a1cc96ce524f24a1b50f8e85886a6e06afabea2989081d559520e46 | ebcddabed3e39f2567f28f236246a4d180288162 |
| tv-review-report.md | 7383 | 7905195dd6b558e3fca10d03696c0ad23174e53fab68fee936b451b8d7135841 | 73c3213881df47e680e948cc66ef57d298693749 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
