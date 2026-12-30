# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 310144
Unique payload blob bytes: 249614
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 35198

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 17599 | 161ff2164c47807fe3f835b5db711db6c6baec20c2898d3a0b2346120a201d1d | eb286126b1ae1f95900d0bd39745c0455e89a495 |
| live.txt | 17599 | 161ff2164c47807fe3f835b5db711db6c6baec20c2898d3a0b2346120a201d1d | eb286126b1ae1f95900d0bd39745c0455e89a495 |
| live-verified.txt | 17599 | 161ff2164c47807fe3f835b5db711db6c6baec20c2898d3a0b2346120a201d1d | eb286126b1ae1f95900d0bd39745c0455e89a495 |
| ku9-live.txt | 19691 | 614c466a8208ed45b07db13b067afb7d8d67aa88364e98cabe2061b27626acdd | e18b369d51649cd3edadb82e76e1f7c89826a5ca |
| live.m3u | 33953 | 9a50d232927d23bcf54e89e79ebc093e298da7ade346bfed8a2f124d66e277e9 | 3eb9e43296693eae3ced7d521544332f813fbb12 |
| ku9-family.txt | 17121 | 10730cc19f553e53355e27c4ce1a7d99485adfb3b34f32da5693bcb53981d2a7 | d35081bc80191032336054e6cb3a42123334f81f |
| live-family.txt | 17121 | 10730cc19f553e53355e27c4ce1a7d99485adfb3b34f32da5693bcb53981d2a7 | d35081bc80191032336054e6cb3a42123334f81f |
| family.m3u | 33044 | fe467898e140aa9c7c8973018297ec1a638a5649e6a0c8f34fce6464ff7bd25f | 94f6a5a2a25b30cbb79621f81874427bbbaead5a |
| final-publish-report.md | 10814 | a34da9d0a1f33832c9e24e27047296552f006a274f1ba74691557d7848ddb86c | d2fca10f80a092eb92f622be3f14ba832b500f67 |
| coverage-report.md | 2190 | 9f991c18f899f6d4072f8cc549fda124b76794fc0887857bfb5f3126ad66d8fc | 241503141c8e790aa479ba27c9ee05ee36a9f117 |
| quality-audit-report.md | 4698 | f431a886f65cde11193acfb23a8649094d78ea43debe59e7dabbec23e974100c | c95ef39943b48487cee463ed22616e4b5b28e634 |
| publish-guard-report.md | 1520 | 57f0c75ebaa3ed8586f869e59d4dcd76003650cbc4357fe8c69eb303c4158c38 | 292cf454b89c316e086dc815ec33235be7f9caa0 |
| published-recheck-report.md | 32245 | f29f3537de659bf428bb409f6ae2baee19e609328465bf3ffa3d5fc1a7cb1c88 | ea2116da92aa40cc588c9148683bb6ca9324fb14 |
| source-report.md | 8211 | 7c8aa4fbc6385c9b2f0c4b2e51bc79e1a782bb1b1c73fecbfd294fe4093a8b7e | 2f35b7ffe253b95b9eb9e79934907ad7419ccd52 |
| check-report.md | 8211 | 7c8aa4fbc6385c9b2f0c4b2e51bc79e1a782bb1b1c73fecbfd294fe4093a8b7e | 2f35b7ffe253b95b9eb9e79934907ad7419ccd52 |
| curated-report.md | 1834 | 82cb66acc45b5c820842b7b6f22744555831ea7a9b0731f3a363937d7de40757 | 3aa6d88fa038f7215736309d77c4475daa9528da |
| sources_status.csv | 4240 | 368da2239175a91869a63078c07b1d2f4afac78d578ea9ac6362413a0bd3c80b | 078d92d7261d94570bc38f3a553f36da01d7fde8 |
| tv-coverage.m3u | 45386 | 253bb69a90538163c3c5afb821d5b4a85e7346ff0b93ac5e718069340f20e540 | 47909f3e14c216ee665162df72666f27bd21cc19 |
| tv-review-report.json | 11039 | 1c80be79595e18f0d831693a3ce7141b152e2f13dbbc8fa7b59a55979319e937 | e9b760e25e862e8ce0d6cef3dcb59165974dede0 |
| tv-review-report.md | 6029 | d4b964d09388df3e301e4605bf282316eb72bb92daf08ecade09e2f83849c105 | 8ca5404e2a801ba9a95f5b0b3ff456786ecd21c3 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
