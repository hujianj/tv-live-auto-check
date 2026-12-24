# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 312295
Unique payload blob bytes: 253582
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 33934

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 16967 | 2a104437db2514781599bc89deca6200dd055d47fa5628556c44bb8add06b048 | 18ceff296d5ba3358f9b6dffd47a5bc8d6d799ca |
| live.txt | 16967 | 2a104437db2514781599bc89deca6200dd055d47fa5628556c44bb8add06b048 | 18ceff296d5ba3358f9b6dffd47a5bc8d6d799ca |
| live-verified.txt | 16967 | 2a104437db2514781599bc89deca6200dd055d47fa5628556c44bb8add06b048 | 18ceff296d5ba3358f9b6dffd47a5bc8d6d799ca |
| ku9-live.txt | 20719 | 038233f371dca6e037893e3caa6a695580358c1c282d22d427614e084d0284bc | 5cf97822baabf1e820906bfb132b46d7b8bdb788 |
| live.m3u | 32659 | d6d1cd7948c97831b385355567d5ba1665377f46bdc9559a0b21ea57131042ae | 4581a445726ff982a38b31826b3f978d658c393f |
| ku9-family.txt | 16564 | 1ea84b602ffd41667aa932604ed9075a82904dc58fa515ba17aec3307b1c4d96 | fb1a8e1c3df6d0eba52ef1d59d2d416289312e8a |
| live-family.txt | 16564 | 1ea84b602ffd41667aa932604ed9075a82904dc58fa515ba17aec3307b1c4d96 | fb1a8e1c3df6d0eba52ef1d59d2d416289312e8a |
| family.m3u | 31887 | 55ce13343daf5f8a4b2c0013aba86d84f682c9a81f0c8ac2ca99fd6e1a22cd74 | b1b835c26bc8d5cdd01e05a105685ea457374846 |
| final-publish-report.md | 11589 | b7b2e000fb1dfe09a06f2d503d83889474f1023086f48fc6bf632702b5c55536 | 39b5c68513066baf8e71cdfbc4e2993b81fb8b7a |
| coverage-report.md | 2210 | f1047ffd2a2101ae5bf3460d12be9e39c6b25aff22ac1ba12259b3260d1ff5b9 | daea06ca0890aa8be770d28e42e9b62cb2daa7a5 |
| quality-audit-report.md | 4727 | dd83a42c4180f7169725739dc6f24c2cdd763cc916a1d9b1df2a305292ea4625 | 72384cd90ea2f91eb01523174a0b988483817346 |
| publish-guard-report.md | 1581 | f28303525d638e9228cd689b5ab7e7c6c6dc2afb79f7ae8ebd8623ccd0d401ca | c51bfc29752896685541930662f7db7bbd122b2a |
| published-recheck-report.md | 26562 | 49a813752e7d6aee39795cf4c9425e650065d56ccb9f6c633e49c8c8d2793bb3 | cc0a7e677406a74189834507f945037125218df7 |
| source-report.md | 8215 | 2e340b7c914b7d885ddffa766b4bf4ef1ba21258ef3ebde835f48b37f75193e6 | 4b975333fc7276cffe91a722279bfbb1aa170246 |
| check-report.md | 8215 | 2e340b7c914b7d885ddffa766b4bf4ef1ba21258ef3ebde835f48b37f75193e6 | 4b975333fc7276cffe91a722279bfbb1aa170246 |
| curated-report.md | 1834 | 7649a8edd31fbf824325b9e8c9b4bd8c4f49f9ec0a30f100c091fdb161074ba5 | 40b98da8f24903987d92083808f66373c898d6bc |
| sources_status.csv | 4233 | aaf482556e55ea3b991559433b64c35450b4e1695130c5accfe148ae297ba509 | 92be97a7f2b079b9167a533ad1874ab3c02cd04a |
| tv-coverage.m3u | 46726 | 9b0ce0c3bd1d6ddf5aba350c7a44c0686d29d8f5976a4dfa843861e16ac4d923 | 20a7d9e5570106aa3d1ec014b9bd8c8eae1c33bb |
| tv-review-report.json | 17327 | 650c375fd3d90a48a23b756acd0ba78bebc0ae3ebadbeb71cb5cd8ca6eb5549c | a50a08f4a80560e95ec44b1e0f0b9e7962f835c6 |
| tv-review-report.md | 9782 | fc021abd741e5a675ab257823bfafbc506649886fafffdf220b2845dea90a5ee | 51426fde28c94156222843f26efe8b654c0b9d87 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
