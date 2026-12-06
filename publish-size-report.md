# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 326682
Unique payload blob bytes: 262903
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 37402

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 18701 | e68446188ac445176c942b644657aa66f9770153031ceb01d5c34263078071e9 | 87bc5720c555f90893559a82e0b18e024dc5cd99 |
| live.txt | 18701 | e68446188ac445176c942b644657aa66f9770153031ceb01d5c34263078071e9 | 87bc5720c555f90893559a82e0b18e024dc5cd99 |
| live-verified.txt | 18701 | e68446188ac445176c942b644657aa66f9770153031ceb01d5c34263078071e9 | 87bc5720c555f90893559a82e0b18e024dc5cd99 |
| ku9-live.txt | 21174 | 9c13f48b8ce461278bbf8ac4eb707d89a460595a74406dd131237249b24e2897 | 49a05dfa6d7b42580bc97e35df85bd5705c988d9 |
| live.m3u | 35955 | f52675b75f58f8ae70c65be9a6f69c86bc1c42796df4a00f0fd8943b6f50d3e8 | bb9d1be7afbb13de1fe874c02587b8c0c0696eb9 |
| ku9-family.txt | 18216 | 007f8ab3c549644abf03e83caa7e44fd5c7ab16289651c69c4177ac4c503aa0a | 4cf4dfb05f0d3c4be42724ad9cb82df1e5d39045 |
| live-family.txt | 18216 | 007f8ab3c549644abf03e83caa7e44fd5c7ab16289651c69c4177ac4c503aa0a | 4cf4dfb05f0d3c4be42724ad9cb82df1e5d39045 |
| family.m3u | 35039 | fc5c6dae79e636a20d55dfc197bb72d383df75d6a83b8ad533d92d05d12b7ec4 | f5082d65ff7b37d323e605f90fd902fd61c6d4eb |
| final-publish-report.md | 11123 | 24cd2926ce5148c52f673ebf3e3c3a94808ef8a2af0e236a805241a96dc6e03d | 31dab17ab89ce2175f17ad0930e624743e299131 |
| coverage-report.md | 2195 | a2b7bd65cae16c53b447a204dfc0c89f3d12a85f601a09fc1d9027a28fb734e7 | 3ca4ad3963af865bc505e1f5411cb807a91815a9 |
| quality-audit-report.md | 4720 | 603e0348642782c18942aaf3a1d246c6bf4fc86c7feb2ddd78be73050fa79dc5 | 854cde36aa03d13121f9ab4e826cb8fe03aafbc9 |
| publish-guard-report.md | 1572 | cf40bff789ad4ebe996ade10321f340e3c15a686ebe019be83d4f4c710bfce57 | 298e89d3b0348f2e2cbf7b3e0ad0843f7f040c16 |
| published-recheck-report.md | 31971 | d4cf4c43642f42da79dd0bab6627f1f7361a671707c4a794de53333913304cba | 09b3631c29f8a83699153240339fff29303ca0d6 |
| source-report.md | 8161 | 5c9a836ec04e9757641e3c7db9a304da956d082fbb5b5a49d3e50285ffd8b24d | 784c8b5ab026ab8bfea160fa62690b55bf0c3683 |
| check-report.md | 8161 | 5c9a836ec04e9757641e3c7db9a304da956d082fbb5b5a49d3e50285ffd8b24d | 784c8b5ab026ab8bfea160fa62690b55bf0c3683 |
| curated-report.md | 1836 | 6a8c20c200291346602056b81acd51f7a85a83cc5b22473bc743cb9705381fb9 | 56ea08e917147ea207f1195517289cb6d96f75f0 |
| sources_status.csv | 4183 | 0bcd1113b229ff4ad778f5904f0745dd79412cdd5dd276d03650adfdb83e27b1 | 7b42babcb9e723e95b55cf8e489cea71521eb2fa |
| tv-coverage.m3u | 48493 | fa76c87a57bb6de8d56b9b86474dd5ed7d536e7d4a99844da6b34b637670c480 | 1a5e48948f3ed69e491f1c7437f430eb93de1c5f |
| tv-review-report.json | 12677 | a82dc41f26541d741ce5fb14d2c47cfa57b128803b9e6eba676604e1f6f0b023 | ddcc9f23a40efa8a1d54c8ea1df3b338f2ccfbd4 |
| tv-review-report.md | 6887 | 117cdf40579edb2f9b9b59d493d037f8972e06a23dbe8ec2b68ba18371c8fad1 | fd86c2099b74086923929a750ef96efb18a711b9 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
