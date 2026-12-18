# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 315135
Unique payload blob bytes: 255475
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 34572

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 17286 | 1659d44568482386c9b6d17e0da520121ab892f182d6aab5b077fd6e599c530a | 0390225d07e6654695688f7d0a1cec6698b8786d |
| live.txt | 17286 | 1659d44568482386c9b6d17e0da520121ab892f182d6aab5b077fd6e599c530a | 0390225d07e6654695688f7d0a1cec6698b8786d |
| live-verified.txt | 17286 | 1659d44568482386c9b6d17e0da520121ab892f182d6aab5b077fd6e599c530a | 0390225d07e6654695688f7d0a1cec6698b8786d |
| ku9-live.txt | 20736 | 8a4f95c98e429360513dea9b9bb4c175c37bcc20cf9a850b4f4d869be84c3f81 | 8cb23f906f7b13e0852284c3eb93a88ad4646e1a |
| live.m3u | 33366 | 936172dd9f60bbed917b5534c9998192e271c65f722d783ba6daf3b4120e8fb7 | c4375c504b16457e9814900fd1e68e067f628bc8 |
| ku9-family.txt | 16959 | 4651e0b42ef412c242381c78963eb07d3d5cd66596f8a6680472c583b9dd4e51 | c17641a8c8dc21bb006fd294a59422921c3e04d3 |
| live-family.txt | 16959 | 4651e0b42ef412c242381c78963eb07d3d5cd66596f8a6680472c583b9dd4e51 | c17641a8c8dc21bb006fd294a59422921c3e04d3 |
| family.m3u | 32732 | 85b052217aed2e48f7ccad41d4d4c15e03ad1199bc872d99ce49557afa2425ea | 0b13fe0482f3637c65d290c92d7eb0f786e3a737 |
| final-publish-report.md | 11351 | 17b4c8e57137ac712ba29cc3a8d1b23a1d55c06b2b9496f1d306aeaff3531dd2 | 870759a904959c7720af5e1d3468d2102671111b |
| coverage-report.md | 2195 | 28b0b5ad5c860d6ab5a2cacfa3cb2d2dc694b781ed492fe75629d9eb16a32690 | 5ff36c62563088ce59a9a75e7d763f59e726cc92 |
| quality-audit-report.md | 4708 | 1e28d0829eb406d98cc4c44c52df4ed4bbd9922fb2aaa68c5de39f9c02dd5602 | 842ce8a3244da257f668825d1ddd9ca095a85907 |
| publish-guard-report.md | 1586 | 8ea3cad8385115d9940a6d1b9a497ab5751e8d540593c65d6547af96aa63fede | 19d59f935625a5ce983198257e7597566c1edcd8 |
| published-recheck-report.md | 27295 | 09c04a82e2b1d7ebdf66a8dcae2b98fa3ffb73bbce677ba6a40c4545a816305f | 00605ab094d218d38c2dd7a31ed551bcf8284871 |
| source-report.md | 8129 | 926a98c691a72d6e936a3cfd8dcaf6635dc04b8993eee922e73f0a11118bdc20 | 39630dfe88a45622bde96f9249a5577de8d90523 |
| check-report.md | 8129 | 926a98c691a72d6e936a3cfd8dcaf6635dc04b8993eee922e73f0a11118bdc20 | 39630dfe88a45622bde96f9249a5577de8d90523 |
| curated-report.md | 1834 | 2f7066d89a2ab625a99f05b5d1fb25a3d7a7da8eeec12501a13155676063defc | cee19c45495f8f4b55abf029a767d11f82e8ff97 |
| sources_status.csv | 4182 | 3bb295e3a6edf4d43dee4c1ad922dd65e88eabdb81f658d49ae177a8d536a261 | 03ebfb0d368ce39c3fe861f7de8b522a02b260c4 |
| tv-coverage.m3u | 47083 | b62308b02c08a7388f1f2fe1ec8b20e8ced5d6f314cb197f234edaccaeca5a39 | 394992c5cfd04b398166d55a305fffd30aef1fd1 |
| tv-review-report.json | 16594 | 046cb8744eef479224fa89af3322aa5a37ed5acc2cd6cfa9e68551485cd80a6e | e992f40802a431df2d3dd52c1e17231851772b4d |
| tv-review-report.md | 9439 | b9dda8d2216ead9c6b33d6448a7ab7f92e9fdcc53cf582ef83837bbf32e78e89 | 6aeac1203f479419e0d34360f54a26e45e04f408 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
