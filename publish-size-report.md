# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 292403
Unique payload blob bytes: 237603
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 31284

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 15642 | 2b8447d816788ade17d751c5d9e6ebdd05de518cf8de318f78449311b7663f6e | 6743671017d733b380db2936132391fec3c166b0 |
| live.txt | 15642 | 2b8447d816788ade17d751c5d9e6ebdd05de518cf8de318f78449311b7663f6e | 6743671017d733b380db2936132391fec3c166b0 |
| live-verified.txt | 15642 | 2b8447d816788ade17d751c5d9e6ebdd05de518cf8de318f78449311b7663f6e | 6743671017d733b380db2936132391fec3c166b0 |
| ku9-live.txt | 18892 | b20cc7743b00633bb2e70bdb5f98b5b8ecddd74e6aa18176035d70c02ccda100 | 3c0bcefe37f63c3600ef84fde0e9d71f0b86b0af |
| live.m3u | 30349 | ad069e377722f06b773f0ff76ab4df2362e4a635220155b7ce85bdeef510324c | 5e80df1c1518b17f299a8a1dd92eea78f3687eb8 |
| ku9-family.txt | 15315 | a5bc40e10a5c980167f535a79e17f6aecd321eb42fddcbbc7f22b0a1e5ea81e8 | 33e89c9699cdb03f1902b03f3ecc31d2d3572970 |
| live-family.txt | 15315 | a5bc40e10a5c980167f535a79e17f6aecd321eb42fddcbbc7f22b0a1e5ea81e8 | 33e89c9699cdb03f1902b03f3ecc31d2d3572970 |
| family.m3u | 29715 | c0b50da26a34ad974fa4db7671b12faed7368cb440a45d3964a6f644114b3cb7 | 798b6b969ddcfa8c85b9e7024a6a76e989d54e0f |
| final-publish-report.md | 11429 | 40e51bda3ac6dbfdaaca70c3370c79f03a50843276e2a71f1a9f7bd052e4abd9 | c1e31afd7c96606429408210d3b297a175f20229 |
| coverage-report.md | 2195 | 35946a8b183d76296d362d7509b4e3f3b05ecc27bc3e70471c6058d11cf91730 | 1b45470b636cb8664c591f87920effeb980e463f |
| quality-audit-report.md | 4760 | a9e27b8a02133784b0cdcd2480cf1b2157c84a5b0de72d58bf416282a490acd1 | 035bbd84ec770cf551e5717175aa43dcb3e67323 |
| publish-guard-report.md | 1526 | 1bc6cf17b5cd37301a1a624aa8964838defedf71cfe9aec349407342f73ad19c | 3d3387468a6d203fa4c1f9e8d606606536739f13 |
| published-recheck-report.md | 26615 | 372bc38ad4b5300b29829ae1af677423c11f81d4a57a77121c57c68dea5c519f | 56a4ad635434ac9e500ce2cd09c65e04d9cbec3b |
| source-report.md | 8201 | 4ad89b5734f6b7a29bd8eead13d89575d1e50ce655430e9ad1996b8f8a5207fe | fbfdb4ada0e202b51df34b8db7391f70bf166a0b |
| check-report.md | 8201 | 4ad89b5734f6b7a29bd8eead13d89575d1e50ce655430e9ad1996b8f8a5207fe | fbfdb4ada0e202b51df34b8db7391f70bf166a0b |
| curated-report.md | 1834 | 84a995348041181535f621f30f61d8be4f510cdea897e9b593ad96b13bbbc551 | 27abba2ea4482313ea6ccb7c6b0a74923e89f010 |
| sources_status.csv | 4243 | 3b966cf0be7e1b508c222eabe7de5098d500264f6a530a20ed5df9f7cbef8440 | 9b3e247ed7ca4926337a21195a2b4fadc6e2ab83 |
| tv-coverage.m3u | 43077 | e86e430286c374ce2d5b75b3bccb5bfe21a996930191ddc35a1c2d74a72c9ea3 | 8f98f17448a72bb3294d363bc5bf3af07d49bafa |
| tv-review-report.json | 15190 | 9a17b6db81f8d37e35307dc03bf1a11bc1ad16e325d8dd3aea6974a98b4678f1 | ee9339cebfbf6426cf198544256fd9ff640d3571 |
| tv-review-report.md | 8620 | 93a1db7ea6f116fc3d9cc85b87e8569f7bf97a7537f2e2cb5095389e7bb1c822 | 6d1aeeb36f2176ef1d005fb006473d9cd4d61f34 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
