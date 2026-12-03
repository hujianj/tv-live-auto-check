# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 333139
Unique payload blob bytes: 270955
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 36340

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 18170 | fd0e4fda17801b7f64cf09fc6d23f73fdcf13dfa16db6aef67271f6ad9310290 | 2f58435bb95451fa32c3bf8bfbb8287690c0fd11 |
| live.txt | 18170 | fd0e4fda17801b7f64cf09fc6d23f73fdcf13dfa16db6aef67271f6ad9310290 | 2f58435bb95451fa32c3bf8bfbb8287690c0fd11 |
| live-verified.txt | 18170 | fd0e4fda17801b7f64cf09fc6d23f73fdcf13dfa16db6aef67271f6ad9310290 | 2f58435bb95451fa32c3bf8bfbb8287690c0fd11 |
| ku9-live.txt | 21883 | aaf80da9cdf7836c69f7bd15b0b4321a9edd22665bd7f00e6ddd47327acba67a | 5b0503e8ac133858900c3db4e1d3304feabb774c |
| live.m3u | 35087 | 09e034548067c6640ca4d7dce17228a4804a4d615e8287eb5be969544e1a649d | e736fb0be67eb4eff884c59cf92eae6b723edd3b |
| ku9-family.txt | 17685 | c1f4db4dfc99bb84fb1e2845b4764a6dad3dc944b71ccf8a7b3a4f4ff224d570 | 24ac1c723c7d0127406890e4c05528011d4fa35e |
| live-family.txt | 17685 | c1f4db4dfc99bb84fb1e2845b4764a6dad3dc944b71ccf8a7b3a4f4ff224d570 | 24ac1c723c7d0127406890e4c05528011d4fa35e |
| family.m3u | 34171 | adcac047ed33021d8762a340f783303e53cc9dc4cc2d78474a9bc55e34f609ba | a93eede523ef3b52abd84409115fc16b4d27a515 |
| final-publish-report.md | 11417 | 3586838ba277537d0b74ae79ec5077effc17f8ccd9058932fdf1926dd232453b | 1b055d31c9abd8da98ff7c923b2453bd12d77382 |
| coverage-report.md | 2205 | 1be59a5e3cae9377320a27e9e45ce2dde32b72e24df94e062eb9fa48b7daddea | 2e166fdb9503af07e6b2871b60b296a897db116d |
| quality-audit-report.md | 4711 | 7f9d7008fc3c5036c6a28d2a31a7ae32125641262853b84fa252962732c3590f | f6609a68b0997147fc97c2977508bd5009cb8bc2 |
| publish-guard-report.md | 1585 | 4a163e754b7f25fcc3e8e1a9455c5f2c54fb08a328184289b662092fa2ae5458 | c0cd8621b2fcd44ae2204aa487b2099f10606a3d |
| published-recheck-report.md | 31709 | 6a86e944874230ba57ae431f35fa308acafb6cf8a12c7c7fca6dd0df9dbad308 | 6cd23280ae3b8e45ac4bcc2a1dfc59c7638f43b3 |
| source-report.md | 8159 | af0686bda939afd54f93f32bfa2349c113690d152d22fa62c2fbfff582d8db96 | 8615b0b6875817d5b09e0a7ec26acb375c3c805e |
| check-report.md | 8159 | af0686bda939afd54f93f32bfa2349c113690d152d22fa62c2fbfff582d8db96 | 8615b0b6875817d5b09e0a7ec26acb375c3c805e |
| curated-report.md | 1836 | 9e3d91e2cbf0e30bdafd95fe10bc3160942a5608318d9398aca956d5ebfd1f86 | a81167415f47262c188cdf40d044af24a7736a94 |
| sources_status.csv | 4184 | 45fad60b76981ea119974b8ae9ded78cc89b6976fb77f570b16c31c8649efdaa | d3c2a29eb97759d121f41bc04052f989cff07397 |
| tv-coverage.m3u | 49701 | f389ec87b778d1fa17c491ad212aeaa41b2754694e775243c8867b47cf018802 | 4aae5483217c136a1f6980fe457f0d414c4002ed |
| tv-review-report.json | 18096 | ea9ee7c64bbab71fa178578911e8c49bf04183ed84c0efe88f2508581e690f38 | 7e8eed83b3e127b701c86223a0a2031b4b8d740e |
| tv-review-report.md | 10356 | f9c02ba3cf70390d35890c9ee84eda3168cdec20aaef50462624b26e8e1fb477 | f044b2cb77481d0ae1f3479cb6bd7b0af37e0448 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
