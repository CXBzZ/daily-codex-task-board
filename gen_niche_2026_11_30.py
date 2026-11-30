import json
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
DATE = "2026-11-30"

sections = [
"""1. 行业是什么，为什么小众

一句话定义：知识产权期限与年金监控（IP Docketing / Annuity Stewardship），就是以独立顾问身份替专利律师行、企业 IP 部、高校技术转移办公室和独立发明人维护案件台账、交叉核验法定时限、提醒“续缴还是放弃”的决策、并在客户书面指令下协调年金/维持费缴纳与凭证归档的远程后台服务；它不写申请文件、不答复审查意见、不出法律意见。

它小众，首先因为成果是“没出事”：一个期限被准确盯住时没人会注意到你，只有漏了才会上头条，所以客户不会主动搜索“IP docketing 服务是什么”。其次，需求被拆散在多个看似无关的触发场景里——授权通知、PCT 进入国家阶段、美国专利 3.5/7.5/11.5 年维持费窗口、审查意见的答复期、欧洲/英国年费、并购与 IPO 尽调时发现的台账漏洞、前任 docket clerk 离职后的断档——搜索词高度分散。第三，它夹在几大行业之间：专利代理师做法律但不做低价台账，IPMS 软件只给工具不给执行，Clarivate、Dennemeyer 这类大型年金服务商面向万级客户、报价不公开，中小事务所和一人发明人处在“软件太冷、代理太贵、大厂不接”的空白带。最后，MPEP、PCT、双轨 docketing、entity status 等术语把 perceived 门槛抬得很高，外人误以为必须持牌才能碰。

与仪表盘已覆盖方向明确区分：这不是“专利检索与现有技术分析”（交付检索报告）、不是“商标检索”（交付品牌可用性分析）、不是“专利附图/技术制图”（交付图纸）、也不是“网页归档与数字保存”（交付网页证据）。本方向交付的核心是“期限台账 + 决策提醒 + 付款凭证 + 审计轨迹”。""",

"""2. 如何运作

典型客户与触发点：①单人专利律师与 2–10 人的精品 IP 律所，docket 工作占用合伙人可计费时间；②出海企业的 IP 经理或法务总监，手上有美国、欧洲、日本、中国的 multi-jurisdiction 专利家族；③高校/科研院所技术转移办公室，专利数量多、人员流动大、台账靠 Excel；④在中国持有美国或欧洲专利、但没有本地 IP 团队的独立发明人和小公司；⑤正在做融资/并购尽调、被要求出示完整期限台账的企业。触发点通常是授权通知书、缴费窗口前 90 天、一封没被识别的官方来信、或者一次“我们好像漏缴了”的恐慌。

核心交付物：①主台账（申请号/专利号、申请日、授权日、国家、家族关系、权利人、代理人、状态、下一期限、责任人）；②双轨核验记录（客户系统 + 官方公共数据各查一遍，差异列清楚）；③规则化提醒日历（T-90/T-60/T-30/T-7 分级，区分不可延展与可延展期限）；④官方来信分流与入账清单；⑤年金/维持费指令确认单（官费、服务费、汇率、缴费窗口、entity status）；⑥付款凭证包（官方收据、续展证明、官方状态链接、时间戳）；⑦月度组合报告（未来 6 个月到期清单、建议放弃/继续的决策提示）；⑧变更日志（谁在何时改了哪条期限、依据是什么）。

完整工作流：NDA 与书面授权范围 → 拿到客户自有 IPMS/AppColl/FoundationIP/IPfolio 的只读权限或 Excel 导出 → 历史台账清洗（重点查 USPTO 3.5/7.5/11.5 年窗口、宽限期、官费状态地址是否过期）→ 官方数据二次核验（Patent Center、Patent Maintenance Fees Storefront、Patent Public Search、EPO/UKIPO/WIPO 查询）→ 每日扫客户指定邮箱与官方来信并录入 → 关键期限双人复核（自己 + 客户指定律师，或备份顾问）→ T-90 发出“缴/弃”决策提醒 → 收到客户书面指令后才代填表格或安排付款 → 付款后归档凭证并回写状态 → 月度报告与次年续约。注意：维持费可由专利权人或任何代表其利益的个人/组织缴纳（USPTO 官方明确），但“代表当事人专利事务”属于注册 practitioner 的执业范围，顾问只做行政执行，必须把边界写进合同。

关键工具：Google Sheets/Excel + Apps Script（低成本起步）或 Airtable；客户侧系统 AppColl、FoundationIP、IPfolio、Anaqua、CPI，独立所可用 Phosita（公开价 1,190 美元/用户/年，含规则化 docketing 与 USPTO/TSDR/ODP 监控）；USPTO Patent Center、fees.uspto.gov/MaintenanceFees、Patent Public Search（官方公告：2026-12-04 起访问需注册）；EPO/UKIPO/WIPO 官方查询；Gmail/Outlook 规则与过滤器；1Password/Bitwarden 保管凭证；Toggl 计时；Stripe/PayPal 收款。""",

"""3. 盈利模式

收入来源与定价方式：
- 按小时：外包 IP paralegal 的公开市场区间是 30–60 美元/小时（内部 40–70、律所 60–90），这是最直接的锚点。
- 按案件包月：按实际维护的案卷数计费，常见 2–8 美元/件/月，50–300 件的组合对应 200–2,400 美元/月；低于 30 件的单子通常设最低消费。
- 按项目：一次性 docket 审计/台账清洗 500–3,000 美元/次；并购尽调专项可更高。
- 按笔：年金代付服务费。Evershine 公开价为每件专利 30 美元（不含增值税、量大折扣），并明确官费另计、由权利人自行负责期限管理——这说明低端“代付”已被商品化。
- 月度 retainer：500–3,000 美元/月，含每日来信处理、月度报告与决策提醒，是理想的主收入。
- 决策支持按次：保留/放弃评估的数据准备与报告 200–800 美元/次，不替客户做法律判断。

利润空间：现金支出主要是时间、工具订阅（起步 0–100 美元/月）与平台佣金（如 Upwork 按合同 0–15%）；官费属于代收代付，不能算自己的收入，也不应垫资。MaxVal 对外宣称其外包 docketing 比全职 FTE 成本节省 50%–60%，意味着成熟独立顾问在 35–70 美元/小时的有效费率下，工具之外的服务毛利可达 60%–85%。真正压利润的是返工、时差造成的紧急响应、以及低质量外包商（公开报价低至 6–7 美元/小时的“专利 VA”）引发的价格锚定。

复购与长期合同：这是天然的年费型业务——专利生命周期长达 20 年，审查、年费、续展、地址变更会反复发生；台账迁移风险高，客户换供应商的成本远低于继续付费的成本，因此 6–12 个月 retainer + SLA 比一次性审计更常见。""",

"""4. 入门门槛

技能：要能读懂 USPTO/EP 官方通知的字段和期限类型，记住美国维持费的无附加费窗口为授权日起 3–3.5、7–7.5、11–11.5 年，宽限期为 3.5–4、7.5–8、11.5–12 年，且不能提前缴、少缴不构成有效缴费；要理解 PCT 国家阶段、entity status、PCT/巴黎公约优先权、审查意见答复期可延展与授权费不可延展的区别；要有 Excel/Sheets 的数据清洗能力和严谨的英文书面沟通。不需要专利代理师资格，但绝对不能代理客户出庭、签字或给法律意见——USPTO 明确：未获授权者代表他人出面会受纪律处分，且注册专利 practitioner 仅限美国公民/永久居民（有限认可另有规则）。按每天 1–2 小时学习官方指南与公开案例，4–8 周可达到“审计 + 录入 + 提醒”水平；独立判断复杂审查意见则需要多年。

工具：起步只需 Google Workspace（约 12 美元/月）、Airtable 免费/低价层（约 20 美元/月）、官方免费查询工具；可选的规则化 docketing 系统如 Phosita 公开价 1,190 美元/用户/年，等有稳定客户再上。首年工具预算 0–600 美元/年左右。

资金：0–500 美元即可起步（NDA 模板、域名邮箱、可选职业责任险首期）；不建议准备官费垫资池——单个第三次维持费大型实体就是 8,280 美元，垫资会把一人公司直接压垮，必须客户先付款。

时间：从零到第一单通常 4–10 周。前 2–4 周学规则并做公开数据样板，第 3–6 周在利基渠道发布固定价 docket audit，第 6–10 周拿到第一个付费试单。""",

"""5. 为什么适合 OPC / 数字游民

异步交付，时区不敏感：全部工作对象是官方来信、邮件指令与台账，没有固定会议，T-90/T-30 的提醒节奏可以按自己的作息安排；只有在缴费窗口最后一天才需要贴紧美国东部时间，而这件事靠日历与双人复核解决，不靠坐在办公室。

全球客户、无本地执照要求（在行政边界内）：客户可以在美国、欧洲、中国或日本，你只要能读官方公开数据、按客户授权在其系统里操作；不以专利 practitioner 身份出面就不需要当地执业资格。这正好匹配数字游民“跟着客户而不是跟着办公室”的特征。

边际成本低、可复用：一份 SOP、一套表格模板、一组邮件规则一旦搭好，新增案件只增加核验时间，不增加固定资产；报告可以半自动生成，时间主要花在高价值的风险识别上。

高黏性与可规模化路径：客户切换供应商意味着迁移整个期限台账，风险极大，因此续约率通常高于设计、写稿等一次性服务；第二阶段的规模化不是招人，而是把审计清单、提醒规则和报告模板产品化成小型订阅，或只保留复核环节由自己把关。

责任可控的前提：不做法律判断、不垫官费、范围写死案件数与窗口、全程留痕、关键期限双人复核——满足这四条，一个人加一个备份顾问就能提供比大厂更贴身的服务。""",

"""6. 潜在收益（谨慎，不承诺）

以下都是公开参考数据，不等于个人收入，也不构成收益承诺。

新手阶段（0–3 个月）：可能 0 收入；若能拿到 1–2 个小客户、合计 20–80 件案卷，按 2–8 美元/件/月或 500–1,500 美元/次审计计费，月流水大致 300–1,500 美元；前两个月主要是学习、样板与免费沟通成本。

成熟阶段（6–18 个月）：若能稳定服务 3–8 个客户、维护 300–1,000 件案卷，并有 1–2 个 retainer，月流水约 3,000–10,000 美元；上沿要求多法域能力、可靠的历史客户与严格的责任控制，不是普遍水平。

公开参考锚点：IP Docketers（2026-09）给出外包 IP paralegal 30–60 美元/小时；MaxVal 宣称外包比 FTE 节省 50%–60% 成本；Evershine 公开美国专利续展服务费低至 30 美元/件，代表低端代付的天花板；Clarivate 官方称每年处理 350 万+ 笔续展、支付超过 20 亿美元官费、服务 1 万家客户，2025 年专利与商标续展经常性收入 4.342 亿美元——说明需求真实存在，但大头被平台化大厂占据；Dataintelo 以“不含官费的服务商收入”为口径，估算 2025 年市场 11.05 亿美元、2033 年 14.22 亿美元，CAGR 3.2%；WIPO 统计 2024 年全球专利申请 370 万件（+4.9%），全球有效专利约 1,970 万件，但仅 35.3% 在申请后十年仍有效——这意味着“继续缴还是放弃”的判断本身就有商业价值。""",

"""7. 主要风险

市场风险：官费上涨（USPTO 2025-01-19 上调维持费）反而刺激大客户自建系统；统一专利（Unitary Patent）在 2025 年占欧洲授权的 28.7%，一笔费用覆盖 18 国，压缩多国逐笔缴费的服务量；CNIPA 2025 年专利授权量同比下降 16.18%；Clarivate 2026 年第二季度有机交易收入下滑 15.7%，说明这不是只涨不跌的市场；AI + IPMS 自动录入正在压低低端台账单价。

技术/平台风险：USPTO 已公告自 2026-12-04 起 Patent Public Search 需注册访问，查询路径会变；官费表与宽限期规则可能调整；邮件过滤规则误判、客户系统权限被收回、时区误算都可能让提醒失效；只依赖单一数据源没有双轨核验，是这一行最致命的操作风险。

合规风险：USPTO 规定未获授权者代表他人出面受纪律处分，注册 practitioner 还受公民/永居限制；不能自称 patent agent/attorney，不能给法律意见或判断专利有效性；接触客户全部案卷与通信属于高保密数据，跨境传输要签 NDA、最小权限、MFA，并确认客户所在辖区的隐私要求；代付官费涉及反洗钱、制裁名单与资金来源审查；收入跨境必须自己处理税务。务必写明“行政支持、非法律意见”、责任上限、排除间接损失，并考虑职业责任险（E&O）。

现金流风险：官费绝对不能垫——大型实体第三次维持费 8,280 美元/件；企业客户账期 30–90 天，获客周期 3–6 个月；低价竞争者（6–7 美元/小时的远程 VA、30 美元/件代付）会持续压低客户心理价位。

质量风险：漏掉一个不可延展的期限可能让客户永久失去专利权，索赔额远超服务费；因此必须限定范围、双人复核、保留完整日志与回执，且不作“绝不漏缴”的绝对承诺。""",

"""8. 不适合的人群

不适合想快速赚钱、讨厌重复核对和写日志的人——这份工作的价值恰在枯燥的准确。不适合没有专利流程背景又不愿系统学官方规则的人，靠“感觉”盯期限会造成不可逆损失。不适合想借这个名义自称专利代理人、给客户法律意见或签字提交申请的人，那是执业边界之外。不适合不愿签 NDA、不愿做最小权限管理、不愿买责任险的人，因为你接触的是客户核心资产与通信。不适合需要每天线下社交、随时开会获客的人，这个市场的信任建立靠样板报告与书面口碑，进度偏慢。也不适合打算靠垫付官费抢客户的人，一次多件第三次维持费就能击穿现金流。""",

"""9. 3 个可验证的入门步骤

第 1 步（1 天）：在 USPTO 官网把美国维持费的三个无附加费窗口、三个宽限期、大型/小型/微型实体金额（2,150/4,040/8,280 美元等）抄成一张一页表，用官方 Patent Maintenance Fees Storefront 查 3 个真实专利，算出它们的 T-90/T-30 提醒日。验证标准：你能准确说出哪一天之后必须加附加费、哪一天权利失效，并能把表格发给别人看懂。

第 2 步（2–3 天）：做一个“付费 docket audit”样板——选公开的 10 件专利（可用 WIPO/USPTO 公开数据），输出一份 2 页报告，至少指出 3 类风险（entity status 过期、缴费窗口遗漏、权利人地址/代理人变更未同步），并写清“只做识别、不出法律意见”。把样板发给 5 位独立专利律师或企业 IP 经理征集反馈。验证标准：至少 2 人回复“这正是我们的问题”，并愿意接受一次报价。

第 3 步（3 天）：在一个精准渠道（IP 律师/代理师协会社区、LinkedIn 的 IP operations 群组、Upwork 的 IP docketing 类目）发布边界清晰的固定价服务“docket audit + 提醒日历搭建，299 美元起，不含官费与法律意见”。验证标准：拿到 1 个付费试单，或收到 3 个具体报价反馈（含客户说的案卷数与预算）；两者都没有，说明客户群或表述需要换，而不是继续投钱做工具。""",

"""10. 核验来源

[1] USPTO 官方：Maintain your patent（3–3.5/7–7.5/11–11.5 年窗口、宽限期、未缴费失效、第三方可代缴）https://www.uspto.gov/patents/maintain
[2] USPTO 官方：Fee Schedule（2025-01-19 生效的维持费金额：大型实体 2,150/4,040/8,280 美元）https://www.uspto.gov/learning-and-resources/fees-and-payment/uspto-fee-schedule
[3] WIPO：World Intellectual Property Indicators 2025 专利要点（2024 年全球申请 370 万件、+4.9%）https://www.wipo.int/web-publications/world-intellectual-property-indicators-2025-highlights/en/patents-highlights.html
[4] Clarivate 官方：Patent Annuities（每年 350 万+ 笔续展、20 亿美元官费、1 万客户、2,500+ 条续展法规）https://clarivate.com/intellectual-property/zh/patent-services/patent-annuities/
[5] Dataintelo：Patent Annuity Service Market（2025 年 11.05 亿美元 → 2033 年 14.22 亿美元，CAGR 3.2%，不含官费口径）https://dataintelo.com/report/patent-annuity-service-market
[6] MaxVal：Professional Patent Docketing Services（24 小时常规任务、SLA、比 FTE 省 50%–60%）https://www.maxval.com/docketing-services/
[7] IP Docketers：IP Paralegal Cost Per（外包 30–60 美元/小时、内部 40–70、律所 60–90）https://ipdocketers.com/ip-paralegal-cost-per-hour-patent-prosecution-budgeting
[8] Evershine：美国专利续展服务公开价（30 美元/件、量大折扣、官费另计）https://sfo.evershinecpa.com/usa-patent-annuity-renewal-services-for-foreign-patent-owners

补充提示：Clarivate 与 Dataintelo 页面对自动化工具有 403 反爬，但浏览器/网页抓取可正常打开，链接真实有效。边界依据见 USPTO 官方“Becoming a patent practitioner”：https://www.uspto.gov/learning-and-resources/patent-and-trademark-practitioners/becoming-patent-practitioner ；平台变更公告见 https://www.uspto.gov/about-us/news-updates/patent-public-search-require-registration-access-beginning-dec-4-2026""",
]

details = "\n\n".join(sections)

data = {
    "taskId": "niche-opc-industry",
    "taskName": "每日小众赚钱行业：知识产权期限与年金监控（IP Docketing）",
    "status": "success",
    "startedAt": "2026-11-30T09:11:38+08:00",
    "finishedAt": datetime.now(ZoneInfo("Asia/Shanghai")).isoformat(timespec="seconds"),
    "summary": "知识产权期限与年金监控，是替专利律师、企业 IP 部与独立发明人维护法定时限台账、交叉核验缴费窗口、提醒续缴或放弃决策，并在书面授权下协调年金缴纳与凭证归档的远程行政运营服务。它不写申请、不答审查意见、不出法律意见，靠严谨、留痕和双轨复核收费；客户续约黏性高、工具成本极低，非常契合一人公司和数字游民的异步交付模式。",
    "details": details,
    "sourceThread": "workbuddy-daily-niche-research",
    "labels": [
        "daily",
        "niche-industry",
        "opc",
        "digital-nomad",
        "ip-docketing",
        "patent-annuity",
        "legal-ops",
        "cross-border-service",
    ],
    "nextSteps": [
        "1 天：用 USPTO 官方页面与 Patent Maintenance Fees Storefront 做出一页维持费窗口/金额表，并为 3 个真实专利算出 T-90/T-30 提醒日。",
        "2–3 天：用公开专利数据做一份 10 件规模的 docket audit 样板报告，指出至少 3 类期限风险，发给 5 位独立专利律师或企业 IP 经理验证付费意愿。",
        "3 天：在 IP operations 社区或 Upwork 发布边界清晰的固定价服务（docket audit + 提醒日历搭建 299 美元起，不含官费与法律意见），以 1 个付费试单或 3 条具体报价反馈作为继续信号。",
    ],
    "artifacts": [
        {"label": "USPTO 官方：专利维持费窗口、宽限期与失效后果", "path": "https://www.uspto.gov/patents/maintain"},
        {"label": "USPTO 官方费用表：3.5/7.5/11.5 年维持费金额", "path": "https://www.uspto.gov/learning-and-resources/fees-and-payment/uspto-fee-schedule"},
        {"label": "WIPO：2024 年全球专利申请 370 万件（WIPI 2025）", "path": "https://www.wipo.int/web-publications/world-intellectual-property-indicators-2025-highlights/en/patents-highlights.html"},
        {"label": "Clarivate 官方：专利年金服务规模与覆盖", "path": "https://clarivate.com/intellectual-property/zh/patent-services/patent-annuities/"},
        {"label": "Dataintelo：专利年金服务市场规模与预测", "path": "https://dataintelo.com/report/patent-annuity-service-market"},
        {"label": "MaxVal：外包专利 docketing 服务与 SLA", "path": "https://www.maxval.com/docketing-services/"},
        {"label": "IP Docketers：IP 助理外包时薪区间", "path": "https://ipdocketers.com/ip-paralegal-cost-per-hour-patent-prosecution-budgeting"},
        {"label": "Evershine：美国专利续展公开服务费", "path": "https://sfo.evershinecpa.com/usa-patent-annuity-renewal-services-for-foreign-patent-owners"},
    ],
}

out = ROOT / "runs-workbuddy" / DATE / "niche-opc-industry.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"wrote {out} ({len(details)} chars in details)")
