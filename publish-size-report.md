# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 315532
Unique payload blob bytes: 255504
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 34900

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 17450 | fe69c0e21f7e4cb69114d982f2b19caec689c0d0e664e542f196ee4b11d591cc | 257ab559d27b216981df45e70610c61ca0f041d0 |
| live.txt | 17450 | fe69c0e21f7e4cb69114d982f2b19caec689c0d0e664e542f196ee4b11d591cc | 257ab559d27b216981df45e70610c61ca0f041d0 |
| live-verified.txt | 17450 | fe69c0e21f7e4cb69114d982f2b19caec689c0d0e664e542f196ee4b11d591cc | 257ab559d27b216981df45e70610c61ca0f041d0 |
| ku9-live.txt | 20831 | 7a12d4350348da976bf90815c05b0c4910efd743fb5086917abfd6f533018de3 | bb56b45b36a4e972e12a4db4bd29299e4e88025a |
| live.m3u | 33750 | 96a12cd60dd3d03dcd8b16f91ef820bc6fafb39cd21f2ef774267b885b309510 | ad954a1579edbd97355c9cd7c7c1f0a118831597 |
| ku9-family.txt | 16965 | 619590a55208fd39e98defa0961fd0ef495c99a795388f03ae18bc42a58a2968 | 2c5160154e6aae57d80d67cdc81c40a9015aaffc |
| live-family.txt | 16965 | 619590a55208fd39e98defa0961fd0ef495c99a795388f03ae18bc42a58a2968 | 2c5160154e6aae57d80d67cdc81c40a9015aaffc |
| family.m3u | 32834 | 3e82d980dc2c2f46f5a25fa5998841fb2211276237daaf65d433674e2d1ce338 | a52cb5a8fdbef708a45aabe48e3426f0c04ccd3e |
| final-publish-report.md | 11428 | 402d5d1c6997ae9043fb0932e0923bd5294fe6d7e25d6954b601141903e570d0 | f1a2e43d767dc48bac83184d8d43502c6f90ca45 |
| coverage-report.md | 2200 | e7434e8ee207bbed693f982d1aca57ad139566f0903ca82a9a142eb94b57f8bd | 4c3298d6b6b6ff060791876147659bc7839d3b30 |
| quality-audit-report.md | 4709 | d9bd47b772506d89695072bde92e048c041b4cf72151fe6b44807cc196786bb2 | 049ef1b550d420b76dc7d69a4bb6d6fd84289984 |
| publish-guard-report.md | 1583 | 9931288c93438f65d38379d5374e7648fd047cadb98c2787ac84d3f854957bf9 | 89918b963357872209dcd0c71d39e38d61ac3680 |
| published-recheck-report.md | 27231 | 77aebdf56d8433730e143b31be35550370d832e5f1e725926621b7b1fd39db91 | a80364cd31f1791c34171e90d27ffe01c56c7e05 |
| source-report.md | 8163 | 46bb09b294d40ce802d1b4d28b9a5412a73293f4ea44a7fd1a108defca27368c | 0c92bc9cd3c2b3f6422f265acf1baa51889af6b7 |
| check-report.md | 8163 | 46bb09b294d40ce802d1b4d28b9a5412a73293f4ea44a7fd1a108defca27368c | 0c92bc9cd3c2b3f6422f265acf1baa51889af6b7 |
| curated-report.md | 1834 | 3b3522b961f2b5d791ea9648115c76ff4aba52468d1b54f86f3b6a2bd282f3f6 | 9652cfb91a64620d58f4d4d7b9d48aa0e14bd2ad |
| sources_status.csv | 4183 | b9143c5e27d1855c01315f1dd0758207ebd9536b274980175132d034dd2f3792 | 5f4761b9918e359a7af77b1d3b331894cf6dbfc0 |
| tv-coverage.m3u | 47415 | 938294dc988b60319501b812b40d0506b28117e676d307f02a8649d954a1be4f | 47a5b8f2d6c4690c7dba5891572e2e7d4bdfa326 |
| tv-review-report.json | 15944 | c943f39be3672c98a74b9c643f7fce137d8f56a36c4eec1a900847bb6df0dd64 | 36d4ea3ba179ac91a2dac5d58e684a8896dc3030 |
| tv-review-report.md | 8984 | 9a9ace448c83df8cf170fb279edcde74f138f43d2717c24021014434a14ad76d | 1356f49a3804b1f427c9c0df88af06ab35ae43ae |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
