import json
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
DATE = "2026-12-02"

sections = [
"""1. 行业是什么，为什么小众

一句话定义：远程数据库性能急救与慢查询/索引审计服务（Database Performance Tuning / Query & Index Audit as a Service），就是以独立顾问身份，替没有专职 DBA 的中小 SaaS 和团队找出拖慢接口与抬高云账单的少数几条 SQL，给出有证据的执行计划解读、索引与改写建议、连接与维护配置检查，并在复测后用前后数据证明改进；它卖的是诊断和决策依据，不卖数据库平台，也不接替客户的全职运维。

它小众，首先因为需求被伪装成别的问题：客户不会搜索“索引审计”，只会说“网站最近变慢了”“月底报表跑不完”“RDS 账单又涨了 40%”，第一反应往往是加内存、升实例。真正的问题藏在 pg_stat_statements 的 top queries 和 EXPLAIN 计划里，而这两样东西对大多数开发者是黑箱。

其次，它夹在几个大行业之间：云厂商（AWS RDS / Aurora、Supabase、Cloud SQL）负责硬件、备份和补丁，但不负责你的 SQL 和 schema；全职 DBA 门槛高、成本高、小团队养不起；通用开发外包会写业务代码，却未必读得懂执行计划。中间这层“轻量、远程、按项目交付的数据库体检”长期缺乏标准化产品。

第三，门槛被高估：外人以为必须十年 DBA 经验才能碰，实际上核心工作是“打开统计 → 找到最贵的几条查询 → 读懂计划 → 在 staging 验证 → 写清楚报告”。真正的难点是判断索引的写入代价和避免误改生产，而不是背参数。

需求侧有可验证信号：DharmOps 在 2026 年咨询成本综述中引述 Flexera《2026 State of the Cloud》称云支出浪费约 29%（五年来首次回升），并称 Google Trends 上“database consultant”的美国搜索热度在 2024–2026 年间约增长十倍，而“database administrator”基本持平——团队在从“招人”转向“按项目买专家”。工具侧也有真实付费市场：pganalyze 生产版 $149/月起、pgMustard 年费 €95 起，说明“看计划”本身有人愿意付钱。

与仪表盘已覆盖方向明确区分：这不是“Core Web Vitals 网站性能优化”（那是浏览器与前端指标）、不是“数据看板代搭建”（那是可视化）、不是“企业数据清洗”（那是数据质量）、不是“E2E 测试自动化”（那是找功能 Bug）、也不是“云成本优化 FinOps”（那是整体云资源账单治理）。本方向的交付核心是 SQL 执行计划、索引与数据库内部配置。""",

"""2. 如何运作

典型客户与需求触发：①用 Supabase / RDS / Cloud SQL 的早期 SaaS，用户量涨了 5 倍后接口 p95 从 300ms 变 900ms；②电商或 SaaS 的后台报表、导出任务从几分钟变几十分钟；③刚被投资人或大客户追问“为什么云账单两个月翻倍”；④ ORM（Rails / Django / Prisma / Hibernate）生成了 N+1 查询，开发团队知道不对但没人会读计划；⑤并购技术尽调或大客户上线前压测，需要在限期内把查询耗时压下来。触发点几乎都是具体痛感，而不是“想做数据库优化”。

核心交付物：①性能基线快照（pg_stat_statements 按总耗时排序的 top 5–10 查询、调用次数、平均/最大耗时、IO 与命中情况）；②逐条执行计划解读（EXPLAIN (ANALYZE, BUFFERS)，指出时间到底花在哪个节点、估算行数与实际行数差多少、是否全表扫描/磁盘排序/嵌套循环爆炸）；③索引建议清单（建什么、为什么、预计收益，以及会增加多少写入与存储成本，明确哪些建议不采纳）；④SQL 与 ORM 改写建议（减少返回列、拆分页、避免 policy 里 join、批量化访问）；⑤连接与维护检查（连接池、autovacuum、表膨胀、长事务、参数如 work_mem / effective_cache_size）；⑥优先级路线图与前后复测对比报告；⑦可选：监控接入与月度跟踪。

完整工作流：免费 15–30 分钟症状沟通（要三个数：p95 延迟、月数据库支出、最近季度的事故数）→ 签 NDA 与只读/脱敏规则 → 客户导出 2–4 周统计快照与几条脱敏计划 → 定位 top queries → 逐条读计划并用 pgMustard / PEV2 标注 → 在 staging 或只读会话验证 → 输出报告与优先级 → 客户自行实施或另行约定代实施 → 复测对比 → 进入月度 retainer（新查询、索引退化、版本升级后再体检）。关键是先诊断后报价范围，而不是一上来就改生产。

关键工具与平台：PostgreSQL 自带 pg_stat_statements 与 EXPLAIN（官方免费）；Explain Dalibo / PEV2（开源免费，可视化计划）；pgMustard（€95/年起，给计划打分和提示，免费试用 5 条自己的计划）；pganalyze（$149/月起，生产版带 Index Advisor / VACUUM Advisor，14 天免费试用）；Percona Monitoring and Management（PMM，开源）与 Percona Toolkit；pgAdmin 4 / DBeaver / psql；Supabase、AWS RDS、Google Cloud SQL 自带的查询洞察面板；报告模板用 Notion/Google Docs/Excel，收款用 Stripe/PayPal/ Wise。商业工具优先让客户承担订阅费，自己用免费层也能完成诊断。""",

"""3. 盈利模式

收入来源与定价方式：①固定范围“数据库体检”包（5–10 条慢查询 + 计划解读 + 索引建议 + 1 轮答疑），建议 300–800 美元/次；②深度调优 sprint（含 staging 验证、改写建议、复测、交接文档），约 1,000–3,000 美元/项目；③按小时远程支持，公开费率带很宽：DharmOps 汇总 2026 年市场价约为平台自由职业者 35–75 美元/小时、美国 DBA 92–145、美国 staffing 98–140、资深专家 150–250+，美国整体常见 90–190 美元/小时；④月度 retainer（监控 + 季度体检 + 新慢查询响应），300–1,500 美元/月；⑤紧急故障窗口加价 50–100%，但需要明确“非 7×24 待命”。

利润空间：核心诊断工具几乎零许可成本，现金支出主要是本地/测试数据库、可选工具订阅（0–200 美元/月）、平台佣金（Upwork 类约 10–20%）与税负。若有效费率落在 60–150 美元/小时，扣除工具后的服务毛利大致 60–85%；真正吃掉利润的是读计划和反复验证的时间，低估这部分会立刻亏损。公开市场数据只说明工具侧热度：Dataintelo 估算数据库性能优化平台市场 2025 年约 150 亿美元、2034 年约 392 亿美元（CAGR 11.2%），Market Intelo 口径下中小企业细分 2025 年约 19.5 亿美元、CAGR 15.1%；这些是平台/软件口径，不是自由职业者服务市场，不能拿来推算个人收入。

复购与长期合同：天然强复购。数据增长、schema 变更、新功能上线都会让旧的索引结构失效；一次调优后季度复测是顺理成章的续费理由。把一次性体检做成年度“数据库健康订阅”，比 perpetual 找新单更稳。""",

"""4. 入门门槛

技能：需要会写复杂 JOIN 与聚合、理解 B-tree 索引与复合索引前导列、读懂 EXPLAIN (ANALYZE, BUFFERS) 的耗时/行数/循环、知道 MVCC 与 autovacuum 为什么让表膨胀、理解连接池与 ORM 的 N+1 问题。已有后端或数据开发基础，按每天 1–2 小时，约 4–8 周可接简单体检单；要独立处理高并发、复制、分区和复杂锁竞争，通常需要 6–12 个月项目经验，初期应只承诺“诊断与建议”，不承诺“生产故障兜底”。

工具：起步约 ¥0–1,000——本地 Docker + PostgreSQL、psql、Explain Dalibo/PEV2 免费；pgMustard €95/年（约 ¥800，可选，免费试用 5 条计划）；pganalyze $149/月起建议由客户承担；PMM 与 Percona Toolkit 开源。不需要商业数据库许可证、服务器或设备。

资金：约 ¥0–2,000（域名邮箱、NDA/合同与报告模板、少量测试云资源）。严禁替客户垫付生产实例扩容费用或商业工具订阅。

时间：从零到第一单，有后端基础约 3–6 周，完全零基础约 8–12 周。前 2–4 周做 3 个公开/自建数据集的样板报告，随后在开发者社区与自由职业平台发固定价首单，拿到第一个付费试单。""",

"""5. 为什么适合 OPC / 数字游民

异步交付、时区友好：工作对象是导出的统计快照、脱敏后的执行计划与只读连接，不需要和客户同步坐班；你在任意时区分析、写报告，约定一个交付窗口即可。只有“生产紧急故障”才需要实时响应，而这类服务应在合同里明确排除或单独收费。

客户天然全球：任何用 PostgreSQL/MySQL 及其托管服务的团队都可能是客户——美国的 SaaS、欧洲的电商后台、东南亚的金融科技初创。语言障碍低，因为交付物主要是数据、计划树和建议清单。

边际成本低、可产品化：免费工具完成 80% 的诊断，人工集中在判断与写作；第二单起复用同一套采集脚本、检查表、报告模板与优先级矩阵，可以把“卖时间”逐步改成“卖固定价诊断包”。

价值可量化、议价容易：延迟从 4 分钟降到 17 秒、磁盘 I/O 降低 60% 这类前后对比（DharmOps 公开的 340GB PostgreSQL 案例）客户能直接感知；相比之下“写了多少代码”很难定价。

一人闭环且边界清晰：诊断、验证、复测一个人就能完成；实施改写可以留给客户开发，避免接生产写权限和 on-call 责任，这正好降低单人风险。""",

"""6. 潜在收益（谨慎，不承诺）

给区间而不是承诺：新手阶段（完成 3–5 个样板、尚无口碑）单个体检包 300–600 美元、月接 1–3 单，月度毛收入约 300–1,800 美元；成熟阶段（有稳定渠道与案例）单项目 1,000–3,000 美元、小时费率 60–150 美元、retainer 1,000–3,000 美元/月，月度毛收入约 3,000–10,000 美元，再往上需要品牌、渠道或把服务产品化。这是条件性估算，不是收入预测。

可参考的公开数据：美国劳工统计局（BLS）2025 年 5 月数据库中位数年薪为 DBA 104,620 美元、数据库架构师 139,500 美元，2025–35 年岗位增长约 4%，每年约 7,300 个空缺——这是雇员薪资，不是自由职业收入；DharmOps 汇总的 2026 年市场费率如上（平台 35–75、美国 90–190、专家 150–250+ 美元/小时）；GSA 联邦合同数据库中 3,229 条 DBA 费率中位数为 129 美元/小时（这是政府合同上限参考，不是成交均价）；Upwork 上“Query Optimization”标签下的公开榜单显示挂牌者众、头部月收入约 2,000 美元量级而长尾大量为 0，说明平台流量极不均匀。

必须明说：这些是参考数据，不等于个人收入。它们来自雇员薪资、咨询商报价汇总、政府费率上限和第三方抓取的平台快照，口径互不相同；个人收入取决于获客渠道、客户规模、交付效率与是否承担紧急响应责任。""",

"""7. 主要风险

市场风险：云厂商自带 Index Advisor 与自动索引功能、LLM 能直接读执行计划，会压低低端“帮我看看这条 SQL”的价格；pgMustard 官方博客也提醒，LLM 读计划常混入“有帮助、没帮助、甚至有害”的建议，新手很难分辨——这既是你存在的理由，也意味着你要持续证明判断质量。Fiverr 类平台的低价 gig 会把客户心理价位锚在十几美元。客户还会把工作简化为“不就是加个索引吗”，因此必须用前后数据说话。

技术风险：统计信息过期、采样偏差、只读副本与主从延迟、ORM 动态 SQL、PostgreSQL 版本差异都可能让计划失真；索引提升读性能却增加写入与存储成本，盲目照搬 Index Advisor 会拖慢写入；表膨胀、长事务、连接风暴常常才是真因。任何建议都应在 staging 或只读会话验证，并附回滚方案，否则一次误操作就能毁掉信任。

合规风险：执行计划与日志里可能含邮箱、手机号、订单号等 PII，必须脱敏后再分析或外传；接触客户库需要 NDA、最小权限、必要时 MFA 与审计；欧盟客户的数据跨境与 GDPR 处理要由客户法务确认；税务按居住地与平台规则自行申报。不要声称持有你没有的 DBA 认证，也不要把“诊断建议”包装成“生产可用性保证”。

现金流风险：企业客户 net-30 / net-60 常见，而你前期要投入数天分析；紧急上线常要求临时插入，容易打乱排期； scope creep（“既然连上了，顺便看看备份吧”）会吞掉利润。对策：50% 预付或平台托管、固定范围写死查询条数与轮次、限定 1 轮复测、紧急窗口单独报价。""",

"""8. 不适合的人群

- 不喜欢读执行计划、对行估算差异和锁等待没有耐心的人：这不是“跑个脚本就交付”的生意。
- 没有 SQL/后端基础又不愿花 2–3 个月学习的人：你无法对诊断结论负责。
- 需要持续被动收入、不愿做客户沟通的人：每个客户的问题都不同，前期是手工活。
- 不能保守秘密、不愿签 NDA 或做权限隔离的人：一次数据泄露就足以结束业务。
- 想快速规模化成团队的人：这个方向的信任高度绑定个人判断，扩张靠产品化而不是招人。
- 无法承受有限度紧急响应的人：虽然可以排除 7×24，但上线前窗口的紧张感是真实存在的。
- 把“加索引”当万能药、不愿验证写入代价的人：会同时伤害客户和你自己的口碑。""",

"""9. 三个可验证的入门步骤

步骤 1（1 天，验证技术可行性）：本地用 Docker 起一个 PostgreSQL，导入公开样本库（如 Chinook/Northwind 或 pgMustard 示例计划），开启 pg_stat_statements，人为制造 3 条慢查询（缺索引、SELECT *、N+1），用 EXPLAIN (ANALYZE, BUFFERS) 抓计划，分别用 Explain Dalibo（免费）和 pgMustard 免费试用标注。验证信号：你能指出每条查询时间花在哪个节点、估算行数与实际差多少，并给出至少一条有写入代价说明的索引建议。

步骤 2（1–2 天，验证交付物价值）：复现一个公开案例——Supabase 官方 RLS 性能文档给出的 171ms、扫描 10 万行的策略，按文档加上 user_id 索引与改写策略，记录前后数据；再读 Percona 参数调优文章里 work_mem 2MB→256MB 使计划成本从 514,431 降到 360,617（约 30%）的实验，写一篇 1 页“诊断 → 证据 → 建议 → 边界”的报告。验证信号：一个不熟悉数据库的朋友能看懂你的报告，并说清“为什么不是直接升配置”。

步骤 3（1–3 天，验证付费意愿）：列出 10 家用 Supabase/RDS/Cloud SQL 的中小 SaaS 或做二开的团队，给其中 5 家发“免费 5 条慢查询诊断 + 299 美元完整报告”的定向 offer；同时发一篇短文（如“云账单涨了 40%，先别升实例：看这 3 个数字”）。继续信号：至少 1 家愿意提供脱敏计划或只读快照试做，或 3 条具体报价反馈；否则换客户群（如电商后台、BI 报表团队）重测。""",

"""10. 核验来源

[1] PostgreSQL 官方文档：pg_stat_statements（跟踪 SQL 规划与执行统计，内置扩展）— https://www.postgresql.org/docs/current/pgstatstatements.html
[2] PostgreSQL 官方文档：EXPLAIN（执行计划与 ANALYZE/BUFFERS 参数说明）— https://www.postgresql.org/docs/current/sql-explain.html
[3] Supabase Docs：Row Level Security performance（10 万行扫描 171.033ms、索引前导列与 join 改写建议，2026-11-18 更新）— https://supabase.com/docs/guides/database/postgres/row-level-security-performance
[4] Percona Blog：Tuning PostgreSQL Database Parameters（work_mem 2MB→256MB，计划成本 514431.86→360617.36，约 30%）— https://www.percona.com/blog/tuning-postgresql-database-parameters-to-optimize-performance/
[5] Percona：Optimizing what you already have（删掉超过三分之一的冗余索引、批量化数据库访问使 CPU 降低 40%+）— https://experience.percona.com/postgresql/cost-optimization/optimizing-what-you-already-have
[6] pganalyze FAQ：Production $149/月、Scale $399/月起、14 天免费试用与 Index Advisor 说明 — https://pganalyze.com/faq/
[7] pgMustard 官网：执行计划分析工具，年费 €95 起、免费试用 5 条自己的计划 — https://www.pgmustard.com/
[8] DharmOps（2026-10-28）：Database Consulting Cost in 2026（费率带、GSA 3,229 条费率中位 $129/h、340GB 案例 4 分钟→17 秒、膨胀回收 48GB、峰值 I/O 降 60%）— https://www.dharmops.com/blog/database-consulting-cost-2026""",
]

details = "\n\n".join(sections)

data = {
    "taskId": "niche-opc-industry",
    "taskName": "每日小众赚钱行业：远程数据库性能急救与慢查询/索引审计（Database Performance Tuning）",
    "status": "success",
    "startedAt": "2026-12-02T23:48:08+08:00",
    "finishedAt": datetime.now(ZoneInfo("Asia/Shanghai")).isoformat(timespec="seconds"),
    "summary": "远程数据库性能急救与慢查询/索引审计，是替没有专职 DBA 的中小 SaaS 找出拖慢接口、抬高云账单的少数几条 SQL，交付有证据的执行计划解读、索引与改写建议、连接与维护检查，并用前后复测数据证明改进。需求被伪装成“服务器不够快”、术语抬高 perceived 门槛，且夹在云厂商与全职 DBA 之间；诊断工具多为免费开源、交付 100% 异步、客户全球且复购强，适合一人公司/数字游民。",
    "details": details,
    "sourceThread": "workbuddy-daily-niche-research",
    "labels": [
        "daily",
        "niche-industry",
        "opc",
        "digital-nomad",
        "database-performance",
        "postgresql",
        "query-optimization",
        "remote-consulting",
    ],
    "nextSteps": [
        "1 天：本地起 PostgreSQL + 样本库，开启 pg_stat_statements，制造 3 条慢查询并用 EXPLAIN (ANALYZE, BUFFERS) 抓计划；用 Explain Dalibo 和 pgMustard 免费试用标注，验证自己能说清时间花在哪个节点。",
        "1–2 天：复现 Supabase RLS 文档的 171ms 案例与 Percona work_mem 实验，写一篇 1 页“诊断 → 证据 → 建议 → 边界”的报告，验证非专业读者也能看懂。",
        "1–3 天：向 10 家用 Supabase/RDS/Cloud SQL 的中小团队定向发“免费 5 条慢查询诊断 + 299 美元完整报告”offer；以 1 家愿意提供脱敏计划试做或 3 条具体报价反馈为继续信号。",
    ],
    "artifacts": [
        {"label": "PostgreSQL 官方文档：pg_stat_statements", "path": "https://www.postgresql.org/docs/current/pgstatstatements.html"},
        {"label": "PostgreSQL 官方文档：EXPLAIN 执行计划", "path": "https://www.postgresql.org/docs/current/sql-explain.html"},
        {"label": "Supabase Docs：Row Level Security performance（实测 171ms 与索引建议）", "path": "https://supabase.com/docs/guides/database/postgres/row-level-security-performance"},
        {"label": "Percona Blog：PostgreSQL 参数调优实验（work_mem 与约 30% 成本下降）", "path": "https://www.percona.com/blog/tuning-postgresql-database-parameters-to-optimize-performance/"},
        {"label": "Percona：Optimizing what you already have（冗余索引与 CPU 案例）", "path": "https://experience.percona.com/postgresql/cost-optimization/optimizing-what-you-already-have"},
        {"label": "pganalyze FAQ：生产版 $149/月与 Index Advisor", "path": "https://pganalyze.com/faq/"},
        {"label": "pgMustard：执行计划分析工具与 €95/年定价", "path": "https://www.pgmustard.com/"},
        {"label": "DharmOps：2026 数据库咨询费率、GSA 数据与 340GB 调优案例", "path": "https://www.dharmops.com/blog/database-consulting-cost-2026"},
    ],
}

out = ROOT / "runs-workbuddy" / DATE / "niche-opc-industry.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"wrote {out} ({len(details)} chars in details)")
