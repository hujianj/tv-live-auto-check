# Publish size and alias safety report

Status: ok
Measurement scope: publication payload files only; summary, this report, and the manifest are checked separately
Working-tree payload bytes: 322649
Unique payload blob bytes: 260621
Max unique payload blob bytes: 2500000
TXT alias same hash: True
Family TXT alias same hash: True
Duplicate TXT working-tree bytes: 36236

## Public files

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| live-curated.txt | 18118 | 08ada428b5eb9136d5ef4cdfb4afdfb4dbf144b75fa8bd0b9478d659feed3bf5 | 365ae46dc104c84047837973ea501676f8d458de |
| live.txt | 18118 | 08ada428b5eb9136d5ef4cdfb4afdfb4dbf144b75fa8bd0b9478d659feed3bf5 | 365ae46dc104c84047837973ea501676f8d458de |
| live-verified.txt | 18118 | 08ada428b5eb9136d5ef4cdfb4afdfb4dbf144b75fa8bd0b9478d659feed3bf5 | 365ae46dc104c84047837973ea501676f8d458de |
| ku9-live.txt | 21070 | c235ea5fd9054f0abd989958e396386eaca62b4ae1905c1c16bfbdeb33b77583 | b3da851a714c54075a374f057b213cd2c1998137 |
| live.m3u | 34970 | fed7d23ef34cced64dc2ae62e85ba598c8f3d7b9c36c86e94ce4369709b449d6 | 090fb88cffd22a5f8848c36e50281ad5c0920d99 |
| ku9-family.txt | 17633 | e2433dc4fa7fc11490ae553b67964e4333ecd08946aad1592a982a1581401521 | 79fc918b18b255a6d2861e69676bfd4bcc3d6cb3 |
| live-family.txt | 17633 | e2433dc4fa7fc11490ae553b67964e4333ecd08946aad1592a982a1581401521 | 79fc918b18b255a6d2861e69676bfd4bcc3d6cb3 |
| family.m3u | 34054 | 3099d956c97a802a118f585929ea90b94773730a42eb167d2f99240103cb456c | 7e017bc8c597b11d75ab74e02f61158f1c7f30f1 |
| final-publish-report.md | 10922 | 991cfff4b4039011132ff4318be19922b398f281901b7bd45b5d465022d64100 | 83f15f5ff27e6fc931fdee30f4951b3af325169e |
| coverage-report.md | 2185 | 6bb79a0a0d7fa6c5d376b71f35b54711ca626a869f32ff9cf2c8f5142d1c4a30 | e3f5b3080eece7181eca7ae4b134750106d78693 |
| quality-audit-report.md | 4708 | 3fb46e61a3591ee179a2a43181d50596bfe2d9e4a6cb718516351ff1d5324a65 | 62275b7338601a49854c5e93f0e67cb89bd15a94 |
| publish-guard-report.md | 1514 | 61e8f8bfadfe50525ff13931dd7fa7bc14991ccef3bea7390bd63346227e8115 | 27dcd35a2ee2ee12436f121e974a5c0b7919fea2 |
| published-recheck-report.md | 32007 | 5d167b8ec9149b36e48dea3d8c6c05c8c6668795d3e5ca8013b6dde0737c2aa0 | 9502892f3a799bc8638915b0a5a0b421c3d31ebf |
| source-report.md | 8159 | dba7d348ee0c93b37901cf623c907f25cfb8cc3e2b57230a8b44bd4d038e07f0 | b23a44fb46f84729e69c8c4a79678f2e3933ceda |
| check-report.md | 8159 | dba7d348ee0c93b37901cf623c907f25cfb8cc3e2b57230a8b44bd4d038e07f0 | b23a44fb46f84729e69c8c4a79678f2e3933ceda |
| curated-report.md | 1853 | d52b93a7ff4ee7ec4e672055b49d9116b7f35cdd284337b31911cfc2c6015e39 | 8bfc93ae3eae6caabf82c8c8d2a00f42b968f34d |
| sources_status.csv | 4183 | 510e13e994a7d5b7f7fc5d37829c38d1d5aa225c043b404a87353d87179d9c17 | 313c6d9ba50f17472997d01eca14489cc4f8f904 |
| tv-coverage.m3u | 47758 | 47a7aaea10668139168e47cec38f527c8eba0979d0985ebcfb7a7f249f62c60d | 1255baf3d876c21414c18d5761677ef3703675ff |
| tv-review-report.json | 13541 | 2411441a5fd823f6158de771a6cbc00ff09bd133b01bbe869c10ed4993965e85 | 5d24fd33eb9781c56cff11a7892a252173426afe |
| tv-review-report.md | 7946 | 192b83703de53e444e344825f729f7eba961a5b5188d7e26f97bb11b1c3c0867 | b11848b5dea917a018989af482a80d42893adb15 |

## Warnings

- TXT aliases occupy duplicate working-tree bytes for compatibility, but Git stores their identical content as one blob.
