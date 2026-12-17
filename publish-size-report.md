# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 321566
Unique payload blob bytes: 259138
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 36478

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 18239 | 7f4dac3619684a936534992266b4c84d515ab0dc5b335345dcfcaf482c815930 | f129b38ff4eef783c7432de6c7b02a0af8a5d761 |
| live.txt | 18239 | 7f4dac3619684a936534992266b4c84d515ab0dc5b335345dcfcaf482c815930 | f129b38ff4eef783c7432de6c7b02a0af8a5d761 |
| live-verified.txt | 18239 | 7f4dac3619684a936534992266b4c84d515ab0dc5b335345dcfcaf482c815930 | f129b38ff4eef783c7432de6c7b02a0af8a5d761 |
| ku9-live.txt | 21396 | 830766a8374b65c5e37527d4569a5745a2713788cd6c78d1de4080454ae36c56 | 922106028466054b19d99e82302906f49730ffd3 |
| live.m3u | 35089 | c92eb9a10dac697207b8cc154cd7bbb82f815cb0eb0fb3d4fc2d8fdb8dd7bf67 | a9fa58456ca61cee2f3b16c6b6000d11f62d1b3d |
| ku9-family.txt | 17754 | 7b44fa8114c9faf61a42e19eb89049f8a08d6eab299f8f88bd7c334b6f4a781c | dc157e7058612082dce07d9a5c5172d6447158de |
| live-family.txt | 17754 | 7b44fa8114c9faf61a42e19eb89049f8a08d6eab299f8f88bd7c334b6f4a781c | dc157e7058612082dce07d9a5c5172d6447158de |
| family.m3u | 34173 | da4e531a16bc43a8ed864a4e5edba33f67d34cffe8cbda844a99f9ee973bbf2e | 8cdee81c00ea7dd3afb196946ec0d968aabdf227 |
| final-publish-report.md | 11493 | 9b7248120c0eef92bb8fc142ddaa3b3076601ba7252ca7a88d0c9bd4722e6440 | d0600cc0bcc6a6cd133fb2aae5f3eff2badd7781 |
| coverage-report.md | 2195 | 3ac66a6f1ee6fb292221cbf120188babb98645ea19c653956bc584700aee64b6 | 0ff6704a840014e80b04a02a44effc4b38bf3909 |
| quality-audit-report.md | 4718 | 81d34c7e8150fc4754704021c8551aff59e5b443ba6770466cfb2fc7c5c979fb | 85826963ebbdfab772c674ec4aaad797b0dd825d |
| publish-guard-report.md | 1557 | 03d47551c8a60e38f0a9ae3297a97485467edacb7f803545a8609579e9572199 | d53f5b65d6b978f41748e6030d4c995c7dcffe5c |
| published-recheck-report.md | 26810 | b723d5ac917d8ee91e08c7421864ad5199d4c1c94c371e010ea82d4e08f98c21 | 87c2afcb9d9aff6569d0f0f4c18d7479d604f88f |
| source-report.md | 8196 | 71c95bad3026268b9302d5965a1a384bbe99e77d48d4da43a81d54d7cfac0aca | d08b922c46d55b659a9397f24e73b3b4f918bb5c |
| check-report.md | 8196 | 71c95bad3026268b9302d5965a1a384bbe99e77d48d4da43a81d54d7cfac0aca | d08b922c46d55b659a9397f24e73b3b4f918bb5c |
| curated-report.md | 1834 | c894fca225062809c98bf114c93731df040ce64131b10e6a6a343553baaf38ce | 95941a00186d9e88bace4583f93bc33a6aa4850b |
| sources_status.csv | 4238 | d8407c1a8c0c91d83f416adc7e97d111eb8b31d8c098c9eeb082087dbfa00a1a | cb4aa617522496bc66002717aaf82b843ee82611 |
| tv-coverage.m3u | 48459 | 2ef463125f0589dcd8fa8fff0f285b93152b76331d2e3cbf9377f2d96efa701f | 5d5f7fe2b7e039f49f194d762f3520a4c3b77699 |
| tv-review-report.json | 14681 | c27672bbc9343f9316b1d511f8ab4e1479d3094782cd59516f51d3e1076f2926 | b1098600267c27d7d556d272e88984058d4ac536 |
| tv-review-report.md | 8306 | ba01614663d3758f5e2e302e07a12ad50dd116f2e472bc160d88aa0dd3ce42e1 | f8fd6ea761af35894e50425ef96957722e513b2d |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
