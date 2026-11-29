# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 329897
Unique payload blob bytes: 265620
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 37698

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 18849 | ac0c1185548238953e91884269e68f8dc50949739f90eda227bfadd64c352b5d | f0539a972873df79af0a11edcb3c6c21af2bae33 |
| live.txt | 18849 | ac0c1185548238953e91884269e68f8dc50949739f90eda227bfadd64c352b5d | f0539a972873df79af0a11edcb3c6c21af2bae33 |
| live-verified.txt | 18849 | ac0c1185548238953e91884269e68f8dc50949739f90eda227bfadd64c352b5d | f0539a972873df79af0a11edcb3c6c21af2bae33 |
| ku9-live.txt | 22231 | c1cbe0420533b32809b4c2929a25467788d60743b76e36bdc0594b3a02dacf11 | 517770d7e189cac82368388cdeeb90268030865e |
| live.m3u | 36456 | 65fc1a3ad4ee3f59dce595302a39a8137d2d1c8f528fc13784c97e0155f3c011 | 45440b19dd675d2e92e8da6f4da3be9e512193c0 |
| ku9-family.txt | 18447 | ae3401995c3035351d1e6072016e4a5a8c4cf959696ad14644df5a443fd49953 | 3d7cb119a3640e03d593fe15c74fae81518d4023 |
| live-family.txt | 18447 | ae3401995c3035351d1e6072016e4a5a8c4cf959696ad14644df5a443fd49953 | 3d7cb119a3640e03d593fe15c74fae81518d4023 |
| family.m3u | 35685 | 9a9599b514009e707715294c4df156b8a873383f708e03ffc638274da2328b0e | 5d5251322860304ea3add422fca99e9ec9170934 |
| final-publish-report.md | 11153 | f3557729bd4893d60f6e86d1cd8b164960f2a597f0cdcbd25ad320df526b0aac | e0d081b2d8769feb07a5f666d125656b83240721 |
| coverage-report.md | 2200 | e331dd4c11897039d7d5b7356ce07086fcc963358796833b21667bac76aba852 | e87729cef31bfc39d1d6d0de48f0c14b3f1e52c4 |
| quality-audit-report.md | 4719 | a629461b2376555e2a9a1b04cdcfcc51677af30a4a2db359809529075aeb8518 | 253bcd17709a4666c3ffc7517e2489df893de313 |
| publish-guard-report.md | 1577 | e198025d102033c5111ed6255edcc9312e00712b4f9481c3658329ac0734ecd5 | 9d59b3a3aef6e9398bfa5d67a21a6347d271d69a |
| published-recheck-report.md | 24612 | f61d2159192d95db615558a11eca7a52e1873bf04e039cb873cbcac48d5b0893 | 458ca5c6d7757034c9cdb1a908576225ce69e213 |
| source-report.md | 8132 | d3590ed6a30369411c9e33c38026d4177033250b12c2a03ce3ee39ee2a93e091 | 8dead646b733517f1090282c170d6a20e6f7906c |
| check-report.md | 8132 | d3590ed6a30369411c9e33c38026d4177033250b12c2a03ce3ee39ee2a93e091 | 8dead646b733517f1090282c170d6a20e6f7906c |
| curated-report.md | 1835 | b4c98a1eb8d034bc7858610ebe1b58e2620df5a59a75ea3a5d0da5d1a48098f4 | 0cd1e97368210ae26da9e3e481496aa17baad56a |
| sources_status.csv | 4181 | 56d040f9c6a6ea22f73331e0f51cfa9212bee7dedeae9cfaf2c39559fcd2651e | d408534d6b0284bd7a6ac2cc6a853e8e0c6f0d20 |
| tv-coverage.m3u | 50615 | 05f7986247e048a69a09b6d11be78601127dc878198cf1f9ffe3929cdcc48624 | b1a8302a97940b1878e2340e2591c62c1fac81e6 |
| tv-review-report.json | 15944 | b9bcd32e240ff4c76a5627a076134b51f22cc7b4ff4b3fccf2da2173c0d2df4d | db9bb0307d836f8ae870fe27b3aa08704a6f583f |
| tv-review-report.md | 8984 | 902c79bb2b8847270360d6b5acc11af317cfeebcd1b2c2f4207a251c63cc17b0 | de9bf72185ec085325982634b7e1afa6cdf80079 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
