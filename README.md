# TV Live Auto Check

这是给家用电视/酷9准备的 IPTV 自动维护项目：定时抓取公开上游直播源，解析频道，去重后实测真实媒体流分片，生成严格成功清单和家用完整订阅，并按家人使用习惯整理成酷9可导入的 TXT 列表和通用 M3U 列表。家用完整订阅保留全部严格成功线路；没有任何成功线路的央视/卫视频道额外保留真实合规候选，明确列为待电视复核，不冒充检测成功。

代码测试通过不等于新订阅已发布；只有完整维护运行通过媒体、质量和发布校验后，才会替换 `main` 中的订阅文件。失败运行的 `output/` 只提供本轮诊断结果，不能冒充正式长期订阅。

2026-09-09 发布策略修复：旧流程会因缺少任一核心分类或复检失败比例超过 25% 而停止，甚至未尝试备用源。现在采用 `available_channels`：缺台、备用不足和缩水如实告警，发布本轮真正验证通过的中文频道。空结果、检测未完成、格式污染、来源不合规和缺少实际解码证据仍然阻断。历史故障见 [迁移审查记录](docs/review-2026-09-07.md)；当前是否更新成功以 Actions 运行结果和发布清单为准。

频道覆盖目标是 CCTV-1 至 CCTV-17、CCTV-5+ 以及各省常见中文卫视，少儿、影视、娱乐作为补充。`coverage-report.md` 单独显示覆盖是否完整和缺台名单；Actions 成功只表示本轮真实检测及发布完成，不表示频道已经齐全。已修复英文名称的国内台被误作外语排除，以及 CCTV-9/纪录等官方别名重复计数的问题。

上游 [vbskycn/iptv](https://github.com/vbskycn/iptv) 提供的 [live.zbds.top](https://live.zbds.top/) 已于 2026-09-09 补齐明确引用说明和 GPL-3.0 依据，恢复四种格式的媒体候选检测，IPv4 TXT 保持最高来源优先级。派生链接选集遵循 [GPL-3.0](docs/GPL-3.0.txt)，原始出处、筛选修改及边界见 [来源记录](docs/source-permissions.md)；许可证不覆盖电视节目内容。

## 当前维护范围

- 只验证**当前执行环境的网络**。不再筛选辽宁本地频道，不要求提供电视宽带信息，也不把检测结果表述为“辽宁地区验证通过”。本地执行与 GitHub Actions 执行分别代表各自当时的网络。
- 频道范围为国内中文电视，包括明确中文的港澳台频道。央视、卫视、地方台在前，少量娱乐分类随后，港澳台中文频道靠后。国外频道、国外华语台和外语子频道均排除，不再生成海外华语分类。`TVB Pearl`、`ViuTVsix`、`RTHK34/35` 不因品牌属于港澳台而放行。
- 频道语言依据来源元数据和具体频道身份筛选，不是语音识别；中文名称本身不能证明节目全程为中文。上游明确的外国归属或非中文语言标签优先于名称。
- “欧美大片”等以中文命名的外语影视轮播也不默认保留；不能把标题包含汉字当作中文音轨证据。
- `config/home-priority.json` 的本机额外排序已关闭，availability 模式完全忽略速度快照。不需要配置所在地、运营商或家庭网络检测节点。
- 原始来源记录不删除。`rights_status: pending/restricted` 仅记录、抓取静态数据或待审核候选，不进入正式媒体候选；`approved` 表示有明确、带日期的使用依据。2026-10-28 维护者明确指定的 OK影视节点采用单独的 `user_requested`：许可证仍未知，不冒充第三方授权，只允许 `publication_urls` 逐条列出的 30 个无参数央视/卫视原始链接进入检测，禁止自动扩充、参数移除或设备模拟。详见 [限定接入记录](docs/source-selection-2026-10-28-oktv.md)。所有严格清单线路仍须通过本轮完整检测；家用完整清单的失败重点频道候选单独标记待电视复核。应用/代码许可证不等于电视节目版权授权。

四个参考项目均保留独立的 `catalog` 配置：`youhunwl/TVAPP`、`qist/tvbox`、`Huameng11/yingshiTV`、`tushen6/Tomorrow`。只读取公开说明和静态候选链接，不执行 APK、JAR、spider 或私有接口。当前 `iptv-org` 的许可依据仅覆盖公开链接目录，不表示项目取得了电视节目再分发权。

来源审核与使用边界见 [来源许可记录](docs/source-permissions.md)。BurningC4 和 Free-TV 按各自 README 明确的播放器订阅说明接入；不将链接目录的使用许可解释为节目内容再分发权。

来源最新状态即时写入 `source-inventory.json`，作为 Actions 诊断 artifact 保存，不提交每日大文件。该文件包含格式、超时、启用状态、许可说明、抓取时间、解析数、策略排除原因和进入媒体检测的数量。`full-check-summary.json` 区分 `parsed_candidates`、`eligible_candidates`、`policy_excluded_candidates` 与实际检测数，不能把未检测候选计为可播放。

## 推荐订阅地址

### 中文频道全量候选订阅（不验证播放，供电视自行试播）

**同台多线路 TXT**（每台一行，线路间用 `#` 分隔）：

```text
https://gh-proxy.com/raw.githubusercontent.com/hujianj/tv-live-auto-check/main/chinese-unverified-multi.txt
```

按 [超级直播的自定义列表格式](https://www.aliiptv.com/custom#txt) 输出，例如 `CCTV-1,https://a.example/1.m3u8#https://b.example/1.m3u8`。电视菜单 → 设置 → 自定义 → 网络导入；也可按[使用说明](https://www.aliiptv.com/guide.html#custom)用同一局域网的手机助手添加网络订阅。网站是播放器说明及下载站，不是本项目的上游列表。

酷9 可在「列表设置 → 列表订阅」中作为新列表添加。若当前版本只识别第一条线路或不支持 `#`，保留并改用下面的**同台多行 TXT**。是否自动切线取决于播放器。

```text
https://gh-proxy.com/raw.githubusercontent.com/hujianj/tv-live-auto-check/main/chinese-unverified.txt
```

通用 M3U：

```text
https://gh-proxy.com/raw.githubusercontent.com/hujianj/tv-live-auto-check/main/chinese-unverified.m3u
```

实际访问域名是 `gh-proxy.com`；路径中的 `raw.githubusercontent.com` 是代理转发目标，电视不需要直连 GitHub。新列表与下面的已检测/家用完整订阅独立，所有线路均标为未验证。

- 全量范围：`config/sources.json` 中已启用且允许发布的来源所提供的国内中文频道，包括明确中文的港澳台频道。不是全网穷尽目录；来源许可待确认、国外/外语、广播、私网、敏感参数与鉴权依赖仍依照现有规则排除。静态排除 YouTube 网页链接（非普通播放器直接流）及误标为央视中文的 CGTN 流，不做播放探测。
- 只获取上游**列表文档**，不请求频道媒体地址，不做 DNS/TCP 媒体检测、分片检测、解码、测速或历史稳定性筛选。保留全部不同地址，不设每台线路配额；上游 `Not 24/7` 标记也不作为淘汰理由。标记 `unverified` 不代表检测通过。
- 分类与现有规则一致：央视、卫视、地方、影视剧场、少儿动漫、体育纪实、音乐综艺、生活休闲、综合娱乐、港澳台。空分类不输出；央视按数字排序，来源仍优先 `zbds_iptv4_txt`。两种 TXT 和 M3U 来自同一份数据，发布前展开核对每条分类、台名、地址和顺序。
- 工作流 `Collect unverified Chinese TV subscription` 每天北京时间 **05:40、17:40** 计划运行，可手动触发；不依赖严格检测流程成功。与原维护工作流共用写入锁，只提交三份订阅和报告中有变化的文件，发布后逐一校验三个固定代理地址返回的字节。GitHub 调度可能延迟。
- 单个上游失败/空结果时，保留该来源之前已采集的候选；来源配置或许可变化后重新评估，不跨配置沿用。没有任何候选时停止并保留旧文件。可能含失效地址，这是本订阅供电视自行验证的用途。
- `chinese-unverified-report.json` 记录来源状态、分类数量、线路数、多线路频道数、单台最多线路数、快照时间与文件哈希；每次执行的检查时间和下载证据保存在 Actions artifact 14 天。不向严格可播放数量和稳定历史写入任何成功记录。
- 本地生成：`python scripts/unverified/build.py`；回归测试：`python -m unittest discover -s scripts/unverified -p 'test_*.py' -v`；仅检查订阅下载：`python scripts/unverified/build.py --check-endpoint`。这些命令无需安装解码器，也不验证节目播放。

### 2026-10-29 按可播放保留全部线路与重点频道待复核

- 当前 `config/quality.json` 使用 `playback_selection.mode: availability`。严格清单保留全部通过本轮视频解码和直播有效性检测的国内中文线路，完整目录不再按每台 4/5/6 条裁减。
- 不以云端/本机分片速率、整条检测耗时或旧测速快照排序和淘汰地址。测速可以作为诊断记录，但不代表电视端速度。`config/home-priority.json` 已关闭，保留来源优先级与历史稳定性规则；`zbds_iptv4_txt` 的既有优先规则不变。
- `ku9-live.txt` 是家用完整订阅：严格成功全集，加上**没有任何严格成功地址的央视/卫视频道**实际采集到的全部合规候选，供电视自行试播。只要某频道有一条严格成功地址，就不补该频道的失败线路。
- 重点核对 `config/rules.json` 的 `coverage.required_cctv`（CCTV-1～17 与 CCTV-5+）以及 `important_satellite`（包括吉林卫视）。没有真实合规候选时如实报告缺失，不能制造占位地址，也不能用 CCTV-4 欧洲/美洲变体冒充精确 CCTV-4。
- 候选检测失败仍记为失败，加入家用订阅并不代表实测通过。`tv-review-report.json` / `.md` 独立记录数量、来源、最近检测与失败原因；`tv-coverage.m3u` 用 `x-check-status="pending_tv_review"` 标注候选，严格成功标为 `verified`。TXT 同名多行，便于兼容多线路播放器，具体合并/切换取决于播放器。
- `live-curated.txt` / `live.txt` / `live-verified.txt` / `live.m3u` 仍是严格成功清单；`ku9-family.txt` / `family.m3u` 是单独限量的精简列表，不适合需要全部备用源的家庭使用。待复核线路不进入严格成功统计或稳定历史。
- 私网、国外/外语频道、未经允许的来源、鉴权/Token/请求头依赖以及 DRM 仍被排除。待电视复核不是绕过这些规则。
- 上游短暂遗漏时，近期成功历史仅作为重新检测候选。严格复检并发 24、补线 12、慢重试 8，同服务器最多 3，保持完整媒体检测而不是抽查。
- CDN 每个端点按它所指文件的 SHA256 校验。严格 TXT 与家用完整 TXT 允许不同，不再跨文件比较哈希而误报缓存滞后。

GitHub/CDN 负责分发频道列表，画面数据来自每条频道地址。固定订阅不需要换地址，但电视必须刷新订阅才会载入新内容；可选 CDN 尚未同步时仍可使用下面的固定 Raw 代理主订阅。

2026-10-29 已将 `config/publication.json` 的必需主订阅改为固定 Raw 代理地址，与此前实际推荐保持一致。酷9需要全部频道与备用线路时，优先使用：

```text
https://gh-proxy.com/raw.githubusercontent.com/hujianj/tv-live-auto-check/main/ku9-live.txt
```

家用完整 M3U（同样包含明确待电视复核的重点频道候选）：

```text
https://gh-proxy.com/raw.githubusercontent.com/hujianj/tv-live-auto-check/main/tv-coverage.m3u
```

本次本机固定 TXT 地址实测 HTTP 200 且 SHA256 与仓库一致；不附加时间戳、查询参数或绕缓存请求头。第三方代理仍可能故障，检测只代表当时受检网络，不保证所有设备访问相同。

jsDelivr 保留为备用镜像，不再把它尚未同步误报为主订阅失败：

```text
https://cdn.jsdelivr.net/gh/hujianj/tv-live-auto-check@main/ku9-live.txt
```

`purge finished` 不能证明固定地址已是最新版。所有备用节点仍逐文件核对哈希；任何备用镜像滞后或不可访问都生成 `television_backups_pending`、Actions warning 和保留的分发告警 Issue，只有全部受检电视端点恢复才关闭该 Issue。Raw 或必需主地址失败仍使分发检查返回非零。诊断命令追加 `--require-all-television` 可要求所有镜像必须一致；常规维护不将可选镜像告警等同于主地址不可用。

分发告警按经过验证的端点状态去重：相同故障不再每小时更新 Issue 或追加评论。运行编号、提交 SHA、文件哈希、缓存年龄、检测耗时及端点返回顺序不算故障状态变化；端点身份/角色、可用性、HTTP 状态、错误原因和检查步骤结果变化仍会通知。缺失或矛盾证据单独标为未知，不能关闭 Issue 或沿用可信状态；全部受检端点恢复时关闭，之后再次发生会重新打开。Issue 记录最近一次有意义的状态变化，最新巡检时间和原始证据请看对应 Actions 日志/artifact。媒体维护失败通知不使用这项 CDN 去重规则。

GitHub Pages 可作为电脑端或网络可访问设备的备用入口；此前这台电视访问 GitHub 域名曾出现“数据为空”，因此不再把它列为电视端第一选择：

```text
https://hujianj.github.io/tv-live-auto-check/ku9-live.txt
```

严格成功 M3U（不含待复核候选）：

```text
https://hujianj.github.io/tv-live-auto-check/live.m3u
```

历史兼容别名 `live-curated.txt` / `live.txt` / `live-verified.txt` 互相一致，均为严格成功清单。它们不再与含待复核候选的 `ku9-live.txt` 强制相同。家用完整 M3U 为 `tv-coverage.m3u`。

## 自动维护逻辑

GitHub Actions 每天北京时间 04:20 和 16:20 各计划运行一次，也可以手动 `Run workflow`。GitHub 托管运行器可能延迟几十分钟启动，因此这是计划时间，不是精确执行时刻。独立 watchdog 每天另外检查两次维护新鲜度、Raw、发布清单和电视主订阅端点。

手动选择非默认修复分支时，只执行验证和保存诊断 artifact，不提交播放列表、不刷新正式 CDN、不发送正式维护状态通知。定时发布只来自默认分支。

机器人使用 `GITHUB_TOKEN` 提交生成文件不会再次触发其他 `push` 工作流。因此轻量 CI 还监听主维护成功的 `workflow_run`，以只读权限检出最新 `main`，重新核对已提交文件。它也支持手动触发；不会因失败维护或修复分支的试跑触发正式发布检查，不会形成循环。

同台备用线路在生成时按来源优先级及当时的历史记录排序。已发布产物的独立校验保留这份线路顺序，不读取另一环境的历史记录重新排序；仍严格核对分类/频道顺序、完整严格目录、地址去重、待复核报告、计数以及 TXT/M3U 的逐行与字节一致性。具备完整检测 artifact 时，还按内容精确核对所有待复核候选及其诊断字段，防止漏线或修改证据。空历史、后续历史变化均不会使有效发布文件产生排序误报。

Actions 的运行摘要会列出每阶段耗时、是否超时、复检中止原因及实际通过的候选数。`Code and configuration` 与 `Existing publication integrity` 为独立检查；旧发布文件审计失败仍会显示红色。依赖安装和 FFmpeg 预检共用 360 秒总预算，失败生成 `bootstrap-report.json` 并告警；媒体流程未开始时不上传旧播放列表充当本次结果。只有媒体检测、质量和发布文件校验全部通过才更新订阅。

流程：

1. 读取 `config/sources.json` 中 `enabled` 源和允许自动恢复探测的 `auto_recover` 源；永久禁用源不参与本轮。
2. 抓取 TXT / M3U / M3U8 / JSON / XML 聚合列表；目录型来源只记录静态链接。HLS 媒体清单不能当作频道目录解析，HTML 错误页和 XML DTD/实体拒绝解析。
3. 解析频道名、分类和播放 URL。
4. 先执行来源许可、国内中文频道和地址安全筛选，再按频道名和实际 URL 去重。排除鉴权、临时签名、过期参数、播放请求头依赖和 DRM，不固化检测重定向产生的临时地址。
5. 对筛选范围内的所有唯一 URL 做真实媒体流检测；HLS 会继续检查子播放列表和媒体分片。TS 分片初检通常读取 4 KiB；如果样本是无法确认轨道的 TS 且尚未读完，仅在共享期限内有限扩样至 32 KiB/128 KiB。HTML、HTTP 错误、已确认音频不会借此放行；PAT/PMT 读取顺序不再假设 PAT 一定先于 PMT。每条线路请求和重试共享 60 秒预算；连接地址重试、读流和单主机排队检查剩余预算，整个阶段另有进程级时限。系统 DNS 调用仍受操作系统行为影响，不能把单请求超时当作绝对进程时限。
6. 只保留检测可播放的 URL。
7. 按 `config/rules.json` 分类、过滤和统一频道身份；完整目录在复检前不限制频道或备用数量。
8. 生成 `live-curated.txt` / `live.txt` / `live-verified.txt` / `ku9-live.txt` / `live.m3u`。
9. 对最终发布列表再做一次全量 URL 复测；每个保留、慢速重试及补位地址必须实际解出至少 3 帧视频，不能只靠容器轨道声明通过。FFmpeg 仅处理安全下载的有限媒体字节，禁用网络和文件输入协议，最多 4 个解码进程、每次 12 秒，并受 URL 总预算约束。失败地址低并发重试后才删除并从候选池补线。央视、卫视、地方台还要求 HLS 直播推进；历史线路必须重新通过本轮全部检测，不会直接复用。
10. 复检及备用补位完成后，保留全部严格通过地址，按来源/历史规则及独立服务器排序，不使用播放速度。完整目录不限制分类或备用数量；家庭精简列表单独限量。频道覆盖和质量审计后，`scripts/tv_coverage.py` 生成含真实待复核候选的家用订阅，再运行发布守卫。
11. 最终写入体积审计结果，再生成不包含自哈希的 `publish-manifest.json`，对所有其余发布文件的最终大小和 SHA256 做不可变校验。
12. 完整跨文件校验和公开产物校验全部通过后，幂等应用本轮稳定性 observation；`stability-state.json` 只保存为 90 天 Actions artifact，不再每天提交大状态文件。下一轮仅从最近一次成功的主维护运行恢复并严格校验状态，缺失或损坏时从空状态安全启动。近期更稳定的线路会在下一轮排序更靠前；证据计数有上限并互相衰减，`last_seen` 只按北京时间周起始日更新。
13. 成功保存稳定性 artifact 且远端代码没有变化时，才提交新版直播源。
14. 发布后检查 GitHub Raw、电视主 gh-proxy Raw URL 和配置中的电视备用 URL；主地址或备用地址滞后/不可访问时记录为“发布成功、分发端点待同步”并自动告警，不回滚已经通过媒体检测的 Git 提交。报告区分权威/主地址失败与备用端点降级，并保存每轮检查证据。

最终复测摘要分别记录失败删除行数、补回行数、`backup_trimmed_rows`（可播但超出备用数量的行）和净变化。全部本轮候选 URL 的复检 CSV 必须与候选池逐项对齐，不允许用抽查或只改统计冒充全量检测。

复检提前中止时，摘要明确写入 `status: aborted`、`outputs_rewritten: false` 和实际检测失败数；`candidate_after_rows` 仅表示可考虑保留的候选行数，原文件未变时 `after_rows` 不伪装成新版发布数。CSV 保留成功和失败线路的真实上游来源。诊断 `output/report.json` 的 schema 为 2，分别记录首检、严格复检、视频轨道检测及证据时效；尚未执行的检测使用 `null`，不会当作成功或 0 次失败。

`config/guard.json` 的 `publication_policy` 统一控制缺台策略。默认 `available_channels` 将 29 个独立频道、18 个央视、10 个卫视、地方台和相对跌幅目标作为告警指标。只要仍有本轮严格验证通过的频道，缺台不再阻止整份更新。同一个 CCTV-1 的大量备用线路不计为不同频道。

每条严格清单线路仍必须通过本轮严格检测；不存在严格成功线路的央视/卫视仅在家用完整清单补入实际采集的合规候选，独立报告待电视复核，不制造地址凑数。核心频道备用 URL 少于 4 条或主机少于 3 个会告警。家庭精简列表至少保留一条已验证线路，但不要求凑够固定的核心频道数。

需要恢复“缺台就保留上一版”的旧运营策略时，可显式设为 `required_coverage`。这个模式仍执行核心频道下限和相对缩水门禁，但失败比率也在备用补位后判断。两种模式使用同样的格式、来源、安全和实际解码硬校验；不通过修改多个零散阈值来隐藏失败。

`verify_sources.py` 和 `recheck_published.py` 两个真实网络检测阶段允许有限重试；首次网络失败后的重试从失败阶段继续，不再重新跑已经成功的前置阶段。重试会延长单请求超时并降低上游列表抓取并发，但保留足够的媒体检测与单主机并发容量，避免 2.8 万级 URL 全量检查在阶段时限内无法收尾。媒体任务使用按主机的在途准入调度，慢主机不能用排队任务占满线程池；HTTP 层仍保留第二道单主机信号量，覆盖重定向和 HLS 子资源。防缩水守卫如果第一次因网络波动或上游瞬时缩水明确拒绝，会自动从 `verify_sources.py` 重新跑一轮独立确认；确认轮仍失败才停止发布。每个阶段和整条流水线都有独立硬时限，超时会以退出码、阶段、配置时限和失败分类写入 `maintenance-run.json`，不会只留下 GitHub 的笼统超时。guard 的策略拒绝使用专用退出码；程序崩溃、确定性阶段超时或子进程无法启动会直接失败，不会被误当成网络缩水而浪费一次全量扫描。两轮证据既作为小型 artifact 保存，也内嵌到运行报告；告警 Issue 会直接列出每轮配置、最终行数、央视/卫视/地方台数量、复测删除与补回、历史候选补线及具体 guard 失败规则。分类、质量审计、防缩水、体积和清单校验仍属于确定性阶段，不能通过降低门槛重试掩盖。排队期间如果 `main` 已更新，旧运行会在昂贵检测前自动跳过；新的代码 push 会取消正在使用旧代码检测的运行，但计划和手动运行只排队、不互相取消。

上游源有三种生命周期状态：

- `enabled: true`：正常抓取和解析；还必须通过 `rights_status` 和频道筛选才能进入全量媒体检测与发布。
- `enabled: false, auto_recover: true`：进行恢复探测；只有许可合适、成功解析且通过筛选的频道，才加入本轮媒体检测和发布。
- `enabled: false, auto_recover: false`：永久禁用，不会被自动加入发布流程。

单个或多个上游不可用会记录告警，只要其余来源仍满足真实频道覆盖就可以发布。目录型 README 解析出 0 个频道是正常结果，待审核来源的失败也不会被误算为核心播放源故障。

严格维护运行生成的新版 `sources_status.csv` 会记录 `mode` 和 `contributed`，并由发布包校验器核对配置顺序、状态语义和汇总计数。旧版 7 列表头只在 `--committed-only` 迁移兼容路径接受，不能通过完整发布门禁。

其中 `contributed` / `sources_contributing` 是兼容字段，仅表示“抓取成功并解析出行”，不表示已获许可、已通过检测或最终发布。报告另列 `sources_media_eligible` 和最终来源分布，避免把待审核来源的解析数量算成可用贡献。

维护 workflow 完成后，独立的 `.github/workflows/cdn-reconcile.yml` 每小时检查 GitHub Raw、必需主 Raw 代理、jsDelivr 及 gcore/testingcf 备用地址，不重复媒体 URL 检测。全部一致时不清缓存；只有备用镜像异常时最多一次 purge 后复验并记录降级，Raw/主地址异常时仍最多四轮检查及三次 purge 后返回失败。逐轮 hash 保存在 `cdn-rounds/` artifact 30 天，不提交到 Git。分发告警与媒体检测告警隔离，备用未恢复时不会因主地址成功而误关闭分发告警。

CDN 巡检会先检查所有受检端点对应的仓库预期订阅内容，包含严格 TXT 与家用完整 TXT，即使使用 `--validate-only` 也不会漏检。若本地预期列表本身无效，会直接记录 `invalid_publication` 并停止，不清缓存、不将其误报为 CDN 滞后；`raw_current` 和 `primary_current` 为 `null`，表示未检测。手动修复分支的验证任务不会触发正式 CDN 刷新。

大体积诊断文件不会再进入 Git 历史，只作为 GitHub Actions artifact 保存 30 天：

完整维护 artifact 同时保存发布清单覆盖的全部文件及本轮 `config/` 快照，包括 `check-report.md`，便于离线逐项核对哈希、来源审核配置和严格复检证据。artifact 是本轮证据，不自动替代仓库中的正式长期订阅；失败运行的文件仍按失败状态解释。

```text
stream_check_results.csv
live-all-playable.txt
all-playable.m3u
published_recheck_results.csv
curated-source-map.csv
curated-candidate-pool.csv
alias-conflict-report.md
```

`curated-source-map.csv` 和 `curated-candidate-pool.csv` 每次都会生成，但只存放在 Actions artifact 中，不是仓库内的公开订阅文件。`full-check-summary.json` 会用 `*_generated` 和 `*_artifact_only` 字段明确区分这两种语义。

旧版 `stability-history.tsv` / `stability-history.json` 仅作为本地迁移输入，不再随仓库提交；正常运行从最近一次成功维护的 `stability-state` artifact 恢复，artifact 不可用时安全从空历史启动。

2026-10-28 修复历史 artifact 下载的短期重定向失效：下载 API 每次获取新的签名地址，GitHub 凭据不传给存储节点，401/403 时最多重新获取一次；恢复状态与实际 URL 数见运行日志。CDN 巡检每轮同步 main 并保存预期提交号，避免巡检期间新版发布造成误报。详见 [续轮检查记录](docs/review-2026-10-28-publication.md)。

严格复检使用不可变的整理阶段 checkpoint。每次重试前都会核对 SHA256 并恢复同一份输入；复检输出先在 `.maintenance-staging` 中完整生成和校验，再通过带事务日志与回滚备份的文件组提升替换工作区结果。稳定性 observation 只在覆盖、质量、防缩水、完整 bundle 和发布 manifest 全部通过后应用一次，单次运行重试不会重复累计证据。

`publish-manifest.json` 是最终公开产物清单。它记录除自身以外的所有发布文件最终大小和 SHA256；清单自身不记录自己的哈希，从设计上避免 `full-check-summary.json` 过去那种“写回审计数据后自身大小和哈希立即失效”的循环依赖。另有只读、无仓库写凭据的轻量 CI，会在代码或公开产物被直接修改时运行单元测试和清单校验，不触发三万 URL 的昂贵全量检测。

## 频道分类与质量规则

电视主列表优先顺序：

1. 央视频道
2. 卫视频道
3. 地方频道
4. 影视剧场
5. 少儿动漫
6. 体育纪实
7. 音乐综艺
8. 生活休闲
9. 综合娱乐
10. 港澳台频道

`CCTV` 会按 `CCTV-1, CCTV-2, CCTV-3...` 排序。外语频道、国外频道、国外华语台、Not24/7、Geo-blocked、PlutoTV、RedBullTV 等会被过滤。TVB Jade、TVBS、RTHK31 等具体中文频道可以保留在靠后的港台分类中，不能仅凭 TVB/RTHK 品牌放行外语子频道。

最终质量审计会额外检查：

- 严格过滤词是否残留；
- 核心 CCTV 是否有足够的精确线路数；
- 重点卫视是否有足够的线路数；
- 核心频道是否缺失，以及备用线路和主机多样性是否不足（默认均告警，名单保留在报告中）；
- 单一主机和前五主机占比是否过高（默认告警但不阻断，避免低价值分类集中导致长期停更）；
- 每个频道名是否超过配置的最大线路数；
- 家庭精简版各分类是否超过配置行数；完整目录 `full_catalog: true` 不按分类配额删台；
- 违反国内中文范围的残留项会阻断发布，并记录在报告中。

核心配置文件：

```text
config/sources.json   # 上游源列表
config/rules.json     # 分类、过滤、核心频道覆盖规则
config/quality.json   # 家用质量过滤、每频道线路数、分类总量限制、最终质量审计阈值
config/priority.json  # 源优先级、URL 偏好、稳定性评分
config/guard.json     # 防缩水阈值、发布体积阈值、核心源守卫
```

## 当前最高优先级源

优先使用：

```text
https://live.zbds.top/tv/iptv4.txt
```

对应源标识：

```text
zbds_iptv4_txt
```

`zbds_iptv4_txt` 已于 2026-09-09 根据上游明确的链接引用说明完成审核，目前配置为 `rights_status: approved`。本轮通过检测的线路按此优先级参与排序；失败时选用其他本轮通过检测的线路。审核依据和适用范围见 [来源许可记录](docs/source-permissions.md)，不代表获得节目内容的再分发权，也不会绕过媒体检测门禁来满足源优先级。

## 如何新增上游直播源

修改：

```text
config/sources.json
```

新增一个对象：

```json
{
  "name": "your_source_name",
  "url": "https://example.com/your_playlist.m3u",
  "enabled": true,
  "format": "m3u",
  "timeout_seconds": 20,
  "update_method": "scheduled_fetch",
  "rights_status": "pending",
  "license": "unknown",
  "homepage": "https://example.com/",
  "terms_url": "",
  "reviewed_at": "",
  "permission_scope": "unconfirmed",
  "note": "待核对来源与公开使用说明"
}
```

规则：

- `name` 建议只用英文、数字、下划线，后续报告、优先级和守卫都依赖这个稳定标识。
- `url` 可以是 TXT / M3U / M3U8 / JSON / XML 聚合源地址；README 等项目目录用 `format: catalog`，只收集静态候选链接。
- 新源默认 `rights_status: pending`。确认允许该使用方式后，填写真实 `terms_url`、访问日期 `reviewed_at`、许可 `license` 和使用范围 `permission_scope`，再设为 `approved`；网页可打开、仓库有代码许可证都不能自动证明每条节目的再分发授权。
- 暂时不用或长期失败的源建议保留但设为 `enabled: false`，并在 `note` 写明原因。
- 临时失败但希望自动复查的源设为 `enabled: false, auto_recover: true`；恢复后必须先解析出候选频道才会参与媒体检测，不能仅凭源地址返回 HTTP 200 就发布。
- `enabled` 与 `auto_recover` 不能同时为 `true`；永久禁用源应同时保持两者为 `false`。
- 如果新源很重要，把它加入 `config/guard.json` 的 `core_sources`。
- 如果新源需要更高优先级，修改 `config/priority.json`，不要直接改脚本排序逻辑。

## 本地验证命令

依赖 Python 3.11 或更高版本、Git 和 FFmpeg。优先使用 `IPTV_FFMPEG_EXE` 指定程序或系统 FFmpeg；没有系统程序时使用 `requirements.txt` 固定的运行包。Ubuntu Actions 使用系统 FFmpeg，每轮通过同一套 TS/fMP4 实际解码测试后才探测网络。推荐在独立 clone 中运行，因为维护脚本会重建工作目录中的播放文件和诊断文件，但不会自行执行 `git push`。

```powershell
python scripts\bootstrap_runtime.py --budget 360
python scripts\run_maintenance.py --dry-run
python scripts\run_maintenance.py
```

本地需要限制并发时可在运行前设置 `IPTV_CHECK_WORKERS=32`、`IPTV_CHECK_WORKERS_PER_HOST=4`、`IPTV_FETCH_WORKERS=8`。这是负载控制，不是所在地或电视宽带配置。

输出分为两层：

- 正式候选：仓库根目录的 `ku9-live.txt`、`live.m3u`、`ku9-family.txt`、`family.m3u`，仅在全部门禁通过后由 Actions 提交。
- 当前运行诊断：`output/live.m3u`、`output/live.txt`、`output/current-network.m3u`、`output/stable.m3u`、`output/report.json`、`output/report.md`，作为 artifact 保存 30 天。依据最新要求不生成辽宁本地专用列表。稳定列表要求本轮通过和至少 3 次有效历史成功记录，没有足够证据时为空，并在报告明确标注。

失败运行也输出诊断，`publication_ready: false` 表示不可替换长期订阅。运行开始会清理这些生成文件，导出时重新核对来源配置指纹、检测时间和当前轮次，不使用残留的成功结果。

基础验证：

```powershell
Get-ChildItem scripts\*.py | ForEach-Object { python -m py_compile $_.FullName }
python scripts\test_playlist_logic.py
python scripts\validate_playlist.py live-curated.txt live.txt live-verified.txt ku9-live.txt live.m3u ku9-family.txt live-family.txt family.m3u
python scripts\audit_coverage.py
python scripts\audit_quality.py
python scripts\guard_publish.py
python scripts\audit_publish_size.py
python scripts\validate_publication.py
```

完整流水线运行后还会生成 `curated-source-map.csv`、`curated-candidate-pool.csv` 和 `alias-conflict-report.md` 等瞬态文件，此时必须执行跨文件一致性校验：

```powershell
python scripts\validate_publish_bundle.py
python scripts\validate_publication.py
```

必须保持顺序为 `guard_publish.py` → `audit_publish_size.py` → `validate_publish_bundle.py` → `validate_publication.py`，因为前两个脚本会定稿报告和 summary，后两个校验器必须检查最终不再修改的字节。

完整跨文件校验会核对 TXT/M3U 顺序、别名文件、家庭精简版、来源映射、分类顺序和 `full-check-summary.json` 统计；普通 clone 没有 Actions 瞬态文件时，应先运行完整维护流程。


如果本地有最新的 `stream_check_results.csv`，可以重新整理当前检测结果：

```powershell
python scripts\curate_ku9.py
python scripts\recheck_published.py
python scripts\audit_coverage.py
python scripts\audit_quality.py
python scripts\validate_playlist.py live-curated.txt live.txt live-verified.txt ku9-live.txt live.m3u ku9-family.txt live-family.txt family.m3u
python scripts\guard_publish.py
python scripts\audit_publish_size.py
python scripts\validate_publish_bundle.py
python scripts\validate_publication.py
```

## 当前网络检测

下列命令只表示执行机器当时的网络，不模拟辽宁、运营商或电视宽带，也不能保证未来始终可播：

快速检查 CCTV 和重点卫视：

```powershell
python scripts\local_network_check.py --core-only --workers 24 --timeout 15
```

检查电视实际订阅地址的全部频道：

```powershell
python scripts\local_network_check.py --workers 32 --timeout 15
```

如果 Pages 地址在电视或本机网络不稳定，可以检查备用地址：

```powershell
python scripts\local_network_check.py --url https://gh-proxy.com/raw.githubusercontent.com/hujianj/tv-live-auto-check/main/ku9-live.txt --core-only --workers 24 --timeout 15
```

生成的结果不会提交到 Git：

```text
local-network-report.md
local-network-results.csv
```

## CDN 说明

- GitHub Raw 是发布校验的权威基准，gh-proxy 适合立即查看最新版。
- 长期订阅优先使用固定 gh-proxy Raw 地址，包含家用完整频道和全部成功备用线路；jsDelivr 保留为可选备用。
- jsDelivr 备用地址显式包含 `@main`，避免省略分支时额外的默认分支映射缓存；主代理使用 `/main/`，两者均是固定地址。
- jsDelivr 有时会滞后，项目会等待 Git 发布传播后主动 purge，并在失败时再次 purge/复验电视实际请求的固定 URL；必需主地址是固定 gh-proxy Raw 订阅，jsDelivr 是可选备用镜像，仍检查其哈希但不会替代主地址通过门禁。备用电视端点异常保留分发告警，不误报全部一致；`--require-all-television` 仅用于要求所有备用镜像一致的严格诊断，媒体发布不因此回滚。
- 第三方 CDN 仍不保证全球每个边缘节点同时刷新，因此项目验证的是 GitHub Runner 实际命中的固定 URL 节点，固定 Raw 代理是主订阅，第三方代理本身也仍可能暂时故障。
- 这台电视访问 GitHub Pages 曾出现“数据为空”，因此 Pages 只作为电脑端备用，不再建议作为电视主地址。
- 报告的 `checked_utc`、`scope=execution_network_only`、`status` 和每端点哈希说明具体检查时间、网络与结果。`ok` 仅表示本次检查的配置端点一致，不表示全球 CDN 节点一致，更不表示每个频道永久可播。仅主地址检查时，`required_only=true` 明确表示没有检查全部备用地址。
- 检查电视备用地址必须使用 README 实际推荐的 `ku9-live.txt`，不能用严格成功清单 `live-curated.txt` 的哈希代替。家用完整清单与严格清单允许内容不同；同一文件在各端点仍需匹配它自己的发布哈希。

## 家用精简版

自动维护流程现在会同时生成完整列表和家用精简列表：

```text
完整主列表：https://gh-proxy.com/raw.githubusercontent.com/hujianj/tv-live-auto-check/main/ku9-live.txt
家用精简版：https://gh-proxy.com/raw.githubusercontent.com/hujianj/tv-live-auto-check/main/ku9-family.txt
家用精简版 M3U：https://gh-proxy.com/raw.githubusercontent.com/hujianj/tv-live-auto-check/main/family.m3u
```

精简版从最终复测通过的列表里再筛选生成，不跳过真实播放检测；它会保留 CCTV、卫视、地方台优先顺序，并减少综合娱乐、海外等低频分类的数量，方便家人在电视上找台。

## 检测边界

- 当前检测验证 DNS/TCP/HTTP、HLS 子清单、媒体分片、容器视频轨道及广播频道的直播进度，不是用 HTTP 200 代替可播放。
- 最终检查执行有限分片的视频帧解码，不录制整场节目，不验证音频语言、节目画面身份或电视硬件兼容性。成功解出 3 帧不能证明将来持续播放或上游标注一定正确。读取超出采样上限、字节范围 HLS、动态初始化映射等暂不支持的格式会保守拒绝，不能伪造成功。
- 正式输出不固化运行中遇到的临时重定向、短期签名或令牌。加密/DRM HLS 直接拒绝，不请求密钥。普通固定 `key=txiptv` 不因参数名误删，但高熵 key、鉴权和到期参数仍需拒绝或审核。
- 失败线路保留诊断和历史记录、允许后续恢复，但不因历史成功而冒充本轮可播放备用源。GitHub 定时任务和 CDN 都可能延迟；CDN 与 Git 文件一致不代表频道已经重新检测。
- 当前 `availability` 模式关闭本机额外排序，不按电脑或 GitHub Runner 的速度推断电视播放质量。旧测速逻辑只供显式切回其他模式时使用，不会自行启用或刷新本机证据。
