import json
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATE = "2026-11-29"

sections = [
"""1. 行业是什么，为什么小众

一句话定义：企业邮箱迁移与归档托管，是以独立顾问身份帮中小企业、初创团队、律所与会计师事务所在 Google Workspace、Microsoft 365、Zoho、cPanel/IMAP 邮箱和 PST 文件之间完成邮件、日历、联系人、云端硬盘数据的搬迁、MX 切换、逐邮箱验收，并把历史邮件配置成可检索、可导出的长期归档与保留策略。

它小众，是因为需求只在“换供应商、换域名、并购整合、员工离职、邮箱爆满”这些运营事件发生时才冒出来，买家不会主动搜“邮箱迁移服务是什么”；它同时夹在三个行业的缝隙里——公司内部 IT 顺手做、MSP 觉得单子太小不愿接、平台官方文档只教自助操作却没有人为结果负责。术语门槛（MX、SPF、DKIM、DMARC、journaling、legal hold、WORM）又让外人误以为这是大企业 IT 工程。交付物是一堆 CSV、报告和运行手册，没有漂亮作品可晒，所以几乎没人把它当成一个可外包的一人生意来讨论。

与仪表盘已覆盖的方向明确区分：这不是“网页归档与数字保存”（交付网页证据档案）、不是“邮件送达率咨询”（只修 SPF/DKIM/DMARC 与进箱率）、不是“SaaS 订阅审计”或“云成本优化”，也不是通用“网站/商店迁移”；本方向的核心是把通信数据完整搬过去，并保证归档链不断。""",

"""2. 如何运作

典型客户与触发点：10–100 人的中小企业与初创公司，刚融资或换品牌域名要统一邮箱；被并购或拆分业务单元、需要跨 Microsoft 365 租户整合的团队；律所、会计、金融与医疗相关小机构，被客户或监管要求保留多年通信记录；从 GoDaddy 转售邮箱迁到直连 Microsoft 365、从 Zoho/cPanel 迁到 Google Workspace 的老板；还有邮箱积压数万封、员工离职后找不到历史邮件的小团队。触发点通常是一封续费涨价通知、一次域名到期、一次并购交割或一次“邮件丢了”的事故。

核心交付物：①迁移前盘点表（源/目标平台、邮箱数、数据量、自定义域名、共享邮箱、别名、归档与保留要求）；②映射与批量 CSV（用户对应、文件夹/标签映射）；③试点迁移报告（2 个邮箱的条目数、耗时、错误项）；④分批迁移与差异报告；⑤切换运行手册（DNS TTL 预降、MX 变更、双投递或转发、SPF/DKIM/DMARC 校验、客户端重配置说明）；⑥逐邮箱验收报告（条目数比对、随机抽样、附件与日历核对）；⑦归档与保留配置说明（保留期、legal hold、导出格式、交接边界）；⑧1–2 周超保期支持记录。

完整工作流：获客（Upwork/Fiverr 自由职业平台、域名注册商与独立 IT 顾问转介绍、MSP 外包、Google/Microsoft 合作伙伴目录）→ 付费诊断（99–299 美元，可抵扣项目款，盘点租户与权限）→ 报价与 NDA → 客户创建最小权限迁移专用管理员账号并开启 MFA → 2 个邮箱试点 → 按批次迁移并用官方工具限速/重试 → 切换前彩排与用户通知 → 约定周末窗口做 MX/DNS 切换与双投递验证 → 抽样验收、签署交付 → 配置归档保留与离职交接清单 → 超保期 → 转成季度归档巡检与月度 retainer。

关键工具：Microsoft Exchange 管理中心原生 IMAP / Google Workspace 迁移、Cross-Tenant User Data Migration 附加授权；Google 侧 Data Import、GWMME、GWMMO、Google Workspace Migrate；第三方 BitTitan MigrationWiz、CloudM、ShareGate、CodeTwo；Cloudflare 等 DNS 控制台；Graph API 或 CSV 计数脚本做验收；Microsoft Purview / Google Vault 做 hold 与导出。官方资料明确：原生 IMAP 迁移只搬邮件，不搬联系人和日历，单个邮箱最多 50 万条目、单封邮件默认 35 MB，且 MRM/归档策略会把邮件标记为“缺失”，迁移前必须停用这些策略——这类细节正是顾问的收费价值。""",

"""3. 盈利模式

收入结构与公开可见价格：
- 诊断费 99–299 美元/次，常作为项目定金抵扣。
- 按邮箱计费：Fiverr 上可见 15 美元/1 个邮箱、75 美元/5 个邮箱、180 美元/15 个邮箱的套餐；另一家 Vetted Pro 报 250 美元/4 人、550 美元/10 人、950 美元/20 人，含域名验证与 DNS 设置。对一个 10–20 人的小微企业，整单通常落在 800–3,000 美元区间。
- 复杂租户到租户项目按人天或一口价：Brocent 2026-11-24 公开案例称 45 用户、3 个域名约需 11 个人日，整个项目历时 4–8 周，周末窗口做域名释放与 MX 切换；这类项目报价可到 3,000–15,000 美元以上，但已接近小型 MSP 的交付边界，单人要谨慎接。
- 归档托管 retainer：200–1,000 美元/月，包含季度保留策略巡检、导出演练、新人/离职邮箱处理、切换后 30 天超保。
- 授权转嫁：BitTitan 官方目录价 14 美元/邮箱（最高 50 GB）、17.50 美元/用户套件（邮箱+归档+OneDrive/Drive+Teams 私聊，不限量）、57 美元/用户租户套件、48 美元/团队 Teams、114 美元/10GB 公共文件夹；2026-10-20 至 12-31 对 500 份以上订单有 11.99/14.99 美元的回归价。授权有效期 12 个月，建议由客户承担或写入报价单。

利润空间：单人项目的工具现金支出主要是按用户授权（约 14–57 美元/人），加少量试用租户与 DNS 监控费用；若 20 用户项目收 1,500 美元、授权 280–1,140 美元，扣除平台佣金与税费前的毛利大致在 25%–80% 区间，范围之所以宽是因为授权档位和客户议价差异很大。成熟顾问靠复用模板、把授权转嫁给客户、只接 10 人以上项目，净利率可做到 60%–85%；低于 5 人的单子常被授权与沟通成本吃掉利润。

复购与长期合同：域名迁移、并购整合、年度保留策略复核、每季度导出演练、员工入离职处理都会回头找同一个人；一旦掌握客户租户的管理权限与归档结构，替换成本高，retainer 比一次性项目更稳。""",

"""4. 入门门槛

技能：需要 DNS 基础（MX、CNAME、TXT、TTL）、SPF/DKIM/DMARC 的读法、IMAP/Exchange Online/Google Admin 控制台操作、CSV 映射与基本的 PowerShell 或脚本阅读能力，以及最重要的——按清单核对和写清楚错误报告的能力。不需要编程或网络工程学位；跟着微软与 Google 的官方迁移文档，用两个免费试用租户搭实验环境，2–4 周可建立可演示的能力。真正的门槛是“敢对数据完整性负责”和“不越权”。

工具：Google Workspace 与 Microsoft 365 试用租户（0 元起）；Cloudflare 免费 DNS；BitTitan MigrationWiz 按项目购买（14 美元/邮箱起，客户可承担）；可选的 DNS/送达率监控或归档平台试用（约 20–50 美元/月）。不需要服务器、不需要本地执照、不需要库存。

资金：从零跑通实验环境约 0–500 元人民币；接第一单前建议准备 1,000–3,500 元人民币的授权垫资缓冲（可用客户预付替代）。

时间：从零到第一单通常 2–6 周——前 2 周做实验迁移并写出一页验收清单，第 3–4 周在平台投小型套餐或做一次低价试点积累评价，之后靠转介绍抬价。""",

"""5. 为什么适合 OPC / 数字游民

异步性极强：绝大多数工作发生在控制台、CSV 和报告里，客户只需在诊断、试点验收和切换窗口出现；迁移任务常在夜间批量跑，人不必实时在线。客户在全球：语言壁垒低，英语市场的中小企业、MSP 和跨境团队习惯在 Upwork/Fiverr 上买这类服务，没有本地执照要求。边际成本低：映射表、运行手册、验收模板、限速参数一旦沉淀，下个项目只改租户名和邮箱列表；授权按用户转嫁，不压库存。时区友好：真正需要同步的只有 1–2 个切换窗口，可提前约定周末或双方工作时间交集，其余用录屏和状态报告沟通。可规模化：单人可以从 5–20 邮箱的小单起步，转向 MSP 分包或只做“切换+归档”高价值环节，再叠加 retainer。

边界也要说清：切换窗口偶尔需要临时在线，网络不稳或跨时区客户可能要求深夜响应；这是一门信任生意，安全习惯（最小权限、MFA、NDA、交接后撤销账号）比营销话术更重要。""",

"""6. 潜在收益（谨慎，不承诺）

参考数据：PW Consulting 报告称全球电子邮件迁移工具市场 2025 年约 7.4663 亿美元，2032 年约 16.94 亿美元，CAGR 12.42%；Verified Market Reports 给出口径更大的 2025 年约 12 亿美元、2033 年约 35 亿美元、CAGR 12.5%——口径差异接近一倍，说明这类市场数据只能看趋势不能当定数。The Business Research Company 估算全球邮件归档市场 2025 年 73.1 亿美元、2030 年 144.1 亿美元，CAGR 14.6%，其中明确包含托管归档服务、实施集成与迁移升级服务。自由职业侧：Upwork 云迁移人才页显示评分 4.9/5（121 条评价），可见从业者报价 20–50 美元/小时，一位专注邮箱迁移的 Top Rated 自由职业者有 1,100+ 工作、累计收入标注 10 万美元以上；Fiverr 的迁移 gig 从 15 美元到 950 美元分档，多个卖家有数百条评价。

可能的区间（仅作条件推演）：新手阶段每月 300–1,500 美元，通常每周投入 5–10 小时、完成 1–3 个小单，还要扣除平台佣金与授权；成熟阶段每月 3,000–10,000 美元，需要稳定转介绍渠道、2–4 个中型项目或 5–10 个 retainer 客户，并承担切换窗口的待命成本。这些是参考数据，不等于个人收入，也不构成收益承诺；实际结果取决于所在地税费、平台获客成本、客户规模与你的验收质量。""",

"""7. 主要风险

市场风险：平台原生工具持续增强（Google Data Import、Microsoft 跨租户附加组件）会把最简单的单人迁移 DIY 化；Fiverr 15 美元低价套餐拉低客户心理价位；MSP 与注册商可能把迁移打包进免费迁移服务；并购/换供应商类需求有周期性，不是每天都有单。

技术风险：官方限制明确——IMAP 迁移最多 50 万条目、单封邮件默认 35 MB、不迁联系人/日历/任务；MRM 或归档策略会造成“假性丢失”标记；Google 侧配额与源服务器连接数直接决定速度，微软社区有 10 GB 邮箱花两周的案例；Gmail 多标签转成文件夹会产生歧义；共享邮箱、通讯组、权限和版本历史最容易漏迁；跨租户迁移时归档链断裂是高频事故，因此绝不能承诺“零丢失、零停机”，只能承诺可验证的抽样验收与回滚方案。

合规风险：你会接触管理员凭证和客户全部通信内容，必须 NDA、最小权限、MFA、迁移结束后立即撤销账号；GDPR 下邮件属个人数据，跨境传输与保留期需客户法务确认；SEC Rule 17a-4 与 FINRA Rule 4511 对券商通信要求至少 6 年保存、前 2 年易取，且电子记录需 WORM 或可审计的不可改写形式，HIPAA 相关文档也有 6 年要求——你只能做“配置与记录”，不能出具法律意见或宣称通过监管认证；有争议时把判断交客户律师与合规官。

现金流风险：授权常需先垫付；企业客户 30–60 天账期常见；客户以“条目数不一致”为由拖延尾款；临时加邮箱、加 Teams、加归档会侵蚀利润。对策：50% 预付、授权全额预付或客户直购、范围写死邮箱数与工作负载、限定 1–2 次切换窗口和 1 轮复验、变更另报价。""",

"""8. 不适合的人群

不适合：想做纯被动收入、不愿在约定窗口在线的人；不喜欢背数据责任、出事就想甩锅给平台的人；没有耐心读官方文档、不做清单与抽样核对的人；安全意识薄弱、习惯共用管理员密码的人；无法用英语写清楚进展与风险的人；期待不投入实验环境就直接接单的人；以及想把“归档”包装成法律合规认证或替客户做监管判断的人——这条线不能碰。若你追求每次交付都有可见作品、喜欢高频创意反馈，这个方向也会显得枯燥。""",

"""9. 3 个可验证的入门步骤

步骤 1（1 天，搭建实验）：用免费试用各建一个 Google Workspace 与 Microsoft 365 测试租户，各建 3 个带日历、联系人和附件的测试邮箱，做一次 Google Data Import 与一次原生 IMAP/Google Workspace 迁移的双向演练；记录条目数、耗时、失败项与文件夹映射结果，写成一页核对清单。验证标准：能在 90 分钟内解释并复现 50 万条目/35 MB 限制、MRM 策略导致的“缺失”标记，且 3 个邮箱验收无差异。

步骤 2（2–3 天，验证价格）：在 Upwork、Fiverr 和 Google 搜索 20 个真实迁移项目，记录客户类型、邮箱数、报价、交付范围与差评原因；用 BitTitan 官方价算一单 20 用户（邮箱+归档+Drive/OneDrive）的成本，写一页固定价报价单：诊断费 + 试点 + 分批迁移 + 切换 + 归档配置。验证标准：拿到至少 3 个可对比报价，且按你的报价单测算毛利高于 50%；否则调整定位到“只做切换与归档”的高价环节。

步骤 3（2–3 天，验证成交与交付）：找一个 5–10 邮箱的小客户（非营利、朋友公司或本地小企业）做付费小单或成本价试点，交付完整验收报告、DNS/SPF/DKIM/DMARC 检查表与保留/legal hold 配置说明，并在结束后撤销自己的所有管理员权限。验证标准：客户书面验收，且你能在一页内复述切换与回滚步骤；若客户拒签或你无法说清回滚，先转做 MSP 的影子项目再独立接单。""",

"""10. 核验来源

- BitTitan MigrationWiz 官方定价页：14 美元/邮箱（50 GB）、17.50 美元/用户套件、57 美元/用户租户套件、48 美元/团队、114 美元/10GB 公共文件夹。https://www.bittitan.com/pricing/migrationwiz
- Microsoft Learn：将 IMAP 邮箱迁移到 Microsoft 365 的限制（50 万条目、35 MB、不迁联系人/日历、MRM 策略警告）。https://learn.microsoft.com/en-us/exchange/mailbox-migration/migrating-imap-mailboxes/migrating-imap-mailboxes
- Google Workspace 官方帮助：使用数据导入工具从 Exchange Online、IMAP、其他 Workspace 账号迁移邮件。https://knowledge.workspace.google.com/admin/migrate/migrate-email-with-the-new-data-migration-service?hl=zh-cn
- Upwork 云迁移人才页：评分 4.9/5（121 条评价）及真实自由职业者费率、工作量和累计收入标注。https://www.upwork.com/hire/cloud-migration-experts
- Fiverr Platform Migrations 类目：邮箱迁移 gig 的公开分档价格与评价数量。https://www.fiverr.com/categories/programming-tech/support-it-services/platform-migrations
- PW Consulting：全球电子邮件迁移工具市场 2025 年 7.4663 亿美元→2032 年 16.94 亿美元，CAGR 12.42%。https://pmarketresearch.com/?p=2459733
- The Business Research Company：全球邮件归档市场 2025 年 73.1 亿美元→2030 年 144.1 亿美元，CAGR 14.6%，含托管与迁移服务细分。https://thebusinessresearchcompany.com/report/email-archiving-market-report
- Brocent（2026-11-24）：45 用户、3 域名跨租户迁移约 11 人天、4–8 周周期与周末 MX 切换验收清单。https://www.brocent.com/zh/blog/posts/microsoft-365-tenant-to-tenant-migration-cost-timeline-cutover
"""
]

details = "\n\n".join(sections)

data = {
    "taskId": "niche-opc-industry",
    "taskName": "每日小众赚钱行业：企业邮箱迁移与归档托管（Email Migration & Archive Stewardship）",
    "status": "success",
    "startedAt": "2026-11-29T09:16:47+08:00",
    "finishedAt": datetime.now().astimezone().isoformat(timespec="seconds"),
    "summary": (
        "企业邮箱迁移与归档托管是帮中小企业把 Google Workspace、Microsoft 365、Zoho、IMAP 邮箱中的邮件、日历与文件完整搬到新平台，"
        "并完成 MX 切换、抽样验收和长期归档保留配置的小众服务。需求藏在换域名、并购整合和员工离职等隐蔽节点里，"
        "交付全在控制台与文件中、可异步批量完成，按邮箱与项目收费且能自然转为归档托管月费，"
        "授权成本可转嫁给客户，因此非常适合一人公司与数字游民远程经营。"
    ),
    "details": details,
    "sourceThread": "workbuddy-daily-niche-research",
    "labels": [
        "daily",
        "niche-industry",
        "opc",
        "digital-nomad",
        "email-migration",
        "cloud-it",
        "data-archive",
        "remote-admin",
    ],
    "nextSteps": [
        "搭建 Google Workspace 与 Microsoft 365 免费试用租户，各迁移 3 个测试邮箱并记录条目数、耗时和失败项，产出 1 页验收清单。",
        "调研 20 个真实迁移项目报价，用 BitTitan 官方价核算 20 用户项目成本，写出包含诊断/试点/分批/切换/归档的固定价报价单。",
        "找 5–10 邮箱小客户做付费试点，交付验收报告与保留配置说明并获得书面验收，同时撤销自己的全部管理员权限。",
    ],
    "artifacts": [
        {
            "label": "BitTitan MigrationWiz 官方定价（授权档位与促销）",
            "path": "https://www.bittitan.com/pricing/migrationwiz",
        },
        {
            "label": "Microsoft Learn：IMAP 邮箱迁移限制与准备",
            "path": "https://learn.microsoft.com/en-us/exchange/mailbox-migration/migrating-imap-mailboxes/migrating-imap-mailboxes",
        },
        {
            "label": "Google Workspace 官方：使用数据导入工具迁移邮件",
            "path": "https://knowledge.workspace.google.com/admin/migrate/migrate-email-with-the-new-data-migration-service?hl=zh-cn",
        },
        {
            "label": "Upwork 云迁移人才页（评分与费率样本）",
            "path": "https://www.upwork.com/hire/cloud-migration-experts",
        },
        {
            "label": "Fiverr Platform Migrations 类目（公开分档价格）",
            "path": "https://www.fiverr.com/categories/programming-tech/support-it-services/platform-migrations",
        },
        {
            "label": "PW Consulting：全球邮件迁移工具市场规模与预测",
            "path": "https://pmarketresearch.com/?p=2459733",
        },
        {
            "label": "The Business Research Company：邮件归档市场报告",
            "path": "https://thebusinessresearchcompany.com/report/email-archiving-market-report",
        },
        {
            "label": "Brocent：M365 跨租户迁移费用、周期与切换验收",
            "path": "https://www.brocent.com/zh/blog/posts/microsoft-365-tenant-to-tenant-migration-cost-timeline-cutover",
        },
    ],
}

out = ROOT / "runs-workbuddy" / DATE / "niche-opc-industry.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"wrote {out} ({len(details)} chars in details)")
