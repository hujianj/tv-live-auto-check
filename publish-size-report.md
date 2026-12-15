# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 337051
Unique payload blob bytes: 272996
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 37594

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 18797 | c7365241c3d93e716b77f910a7e3932b098f669e26a6f89d13f78644b3591a72 | 1f7a98a4695da60f8eaebed7d7e3c8410b315211 |
| live.txt | 18797 | c7365241c3d93e716b77f910a7e3932b098f669e26a6f89d13f78644b3591a72 | 1f7a98a4695da60f8eaebed7d7e3c8410b315211 |
| live-verified.txt | 18797 | c7365241c3d93e716b77f910a7e3932b098f669e26a6f89d13f78644b3591a72 | 1f7a98a4695da60f8eaebed7d7e3c8410b315211 |
| ku9-live.txt | 22241 | 7e6d85b8652805bb9213b1466829dbff2554237575883e3973575cbf698a79da | 7646d42b25778de6628e81097b103c8bddf881ef |
| live.m3u | 36161 | 338ab5c0dc05a619cfbaf2c9f2c103cecc5ce0b0b174d4bb21e97fbd9218a6da | 56e5f2170f7f7c9234f555b0d117ef7feffb66f8 |
| ku9-family.txt | 18312 | d299a56dabac57798b891308193714d740a54baad508d132cca79c50dd5d79c5 | 8e0b0e243738440101b8e727dd5cc3f6a5c726b2 |
| live-family.txt | 18312 | d299a56dabac57798b891308193714d740a54baad508d132cca79c50dd5d79c5 | 8e0b0e243738440101b8e727dd5cc3f6a5c726b2 |
| family.m3u | 35245 | a96074d9159d4a71b75741d1b33a6bdc1be731bb945da029a49d528bbd559ada | 2911eea37cd5fcfd9f658c73b1b5b6ac827ae518 |
| final-publish-report.md | 11305 | 96db04c99366a066d02d6159a1bbafe2e902a65200299635c574314eb9437229 | 9af01262f87c236d78b73a9dd9d221b1cf0e28a7 |
| coverage-report.md | 2200 | 8227762495ac7aec21a4942d633f91fa9f7c5ab449f7caf1e01d7327929ebea3 | 8e4f63e88b3c841e209a33aab81415468ac06344 |
| quality-audit-report.md | 4710 | 44689a37b432dd7721a1f829e8e7c3b5aa9df3fbe29005e67392b98218982bbe | 430b38377a0899c12d834bb396b634f06a08475f |
| publish-guard-report.md | 1584 | 681d4dbfa03676494153954fc4f13a2cb72763414f9a3ef1132c10cdd42ff7e1 | dd512bff79487299bf92b57c0c96dde301e5c035 |
| published-recheck-report.md | 32182 | 9d0210774661e496f18645aa317b6b68782ecdbdf90634b4d0ba1d16e21075b9 | c68275cb8358ac8086f54f1bd7f1625957d73721 |
| source-report.md | 8149 | 34cddc550cabd54bfabfbf115aa884ec56864a1773769a22d3b1aac7353959b9 | b29c3142943ead8d6d599546986d55ea23cc62bb |
| check-report.md | 8149 | 34cddc550cabd54bfabfbf115aa884ec56864a1773769a22d3b1aac7353959b9 | b29c3142943ead8d6d599546986d55ea23cc62bb |
| curated-report.md | 1834 | e7b4ebbb2ae25152e572050424acb3b2c04b1433aaf888bc04969a1dfb7de534 | c9106ff68cfff1e5435ecfe9aa098f63e85edea1 |
| sources_status.csv | 4183 | ea8697caaf28edcdccda33114063b996f13e54106a7d7d4e60f954966ee44005 | 74225c6d31fb8135cb6374e9ddd6faf5430bcbb9 |
| tv-coverage.m3u | 50402 | ec436faa2895755763257a3b4c3f4ef1ab20af9e27733a58c08f886cff1e0002 | d0900ab07025a71281d1c78d1c9aa54ecddba18d |
| tv-review-report.json | 16423 | a6a692c79203fdc10d4cb8bc203069e7755fbe7237ab7381920c11ab38ff5c70 | bf3c72284b7873fa71fb1011b6e1592866a44b3c |
| tv-review-report.md | 9268 | 19f435b448892f30afcd4903c3e75ed7b45cf1b75ef33cfbe4dde834e9721ba8 | 63fe62b8484db4a859ddaa34bf937b73e43de6a3 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
