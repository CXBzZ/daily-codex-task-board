import json
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STARTED_AT = "2026-12-04T09:03:36+08:00"
FINISHED_AT = datetime.now(ZoneInfo("Asia/Shanghai")).isoformat(timespec="seconds")

details = """1. 行业是什么，为什么小众

一句话定义：建筑工程量清单与造价估算外包（Construction Estimating / Quantity Takeoff，简称 QTO + Bid Estimate），就是以独立顾问身份，替没有专职估算师的北美中小承包商、分包商，把招标图纸转化为「标注图纸 + 分项工程量表 + 可选人工材料单价 + 澄清与排除项清单」，帮他们在截止日前完成投标报价；不出签章、不上工地、不承担施工与法律判断。

它小众，首先因为需求藏在投标流程里，而不是被主动搜索的消费服务：客户搜的是 "drywall takeoff""BOQ preparation""roofing bid estimate""how much drywall do I need"，几乎没人搜 "工程量外包服务"。触发点也很隐蔽——收到一套新图纸、投标只剩 3 天、自家估算师离职或满载、想投一个不熟悉的工种，需求才突然出现。

其次，它夹在几个大行业之间：建筑承包商把估算当内部职能，造价软件商（Bluebeam / STACK / PlanSwift / Togal）卖工具不卖结果，会计师事务所做财务不做工程量，设计院与工程师做签章图纸不替承包商算投标价。中间这层「按单交付、24–72 小时出结果」的服务长期没有大众品牌。

第三，门槛被术语高估：CSI MasterFormat 分区、AIA 图纸、addenda、waste factor、labor burden、bid-hit ratio 这些词让外人以为必须是持牌工程师或造价师。实际上大量工作是「读懂图纸 + 按规则数数量 + 把假设写清楚」，真正稀缺的是细致、可追溯和按时交付，而不是执照。注意边界：本方向不做需要注册签章的造价师/工程师业务，不替客户签署或盖章任何法定文件。

2. 如何运作

典型客户与需求触发：
- 美国/加拿大中小型专业分包商（drywall、painting、flooring、concrete、framing、electrical、roofing、MEP），年投标 30–100 单，但养不起全职估算师；这是最核心的买家。
- 总承包商（GC）在自家不熟悉的工种上补缺口，或者投标周集中爆单需要 overflow。
- 修复/保险理赔类承包商（屋顶、水损），需要把现场照片与图纸转成可 submitted 的工程量与报价。
- 开发商与 preconstruction 团队，需要快速比价与预算校验。

核心交付物：
- 标注 PDF：逐页圈出「已计量/已排除」的部位，客户可回溯。
- Excel/Google Sheets 工程量表：按工种或 CSI 分区组织，单位（sq.ft. / LF / CY / EA）、公式、损耗率可见，而不是只给一个总价。
- 可选带价估算：人工与材料单价分列，含设备租赁、运费、分包范围说明、管理费与利润、预备费。
- Clarifications & Exclusions 清单：明确「没算什么」——这是控制责任的关键，不是可省掉的附件。
- Addenda 版本差异对照与可选投标日问答支持。

完整工作流：
获客（Upwork/Freelancer 前几单 + LinkedIn/Google 直找区域分包商）→ 客户签 NDA 并上传图纸 → 4 小时内做范围审阅并给固定书面报价 → 收 50% 预付或平台托管 → AI 做第一遍自动计量 → 人工逐页复核、补图面看不到的规范项与损耗 → 出 Excel + 标注 PDF + 排除项清单 → 客户确认与 1–2 轮修订 → 收尾款 → 转为月度包/转介绍。

关键工具与平台：
- Bluebeam Revu：官方定价 Basics $260 / Core $330 / Complete $440 / Max $590 每用户每年；Core 才含周长、计数、体积测量和图纸叠加，Complete 才有 Excel 工程量联动。起步选 Core 即可。
- Togal.AI：官网标价 Growth $299/用户/月（年付）、不限次数算量，宣称把数小时手工测量压缩到几秒，支持 Excel 导出、SOC 2 Type II；这是厂商口径，不是独立效率审计。
- 低价/免费替代：Excel + PDF 阅读器可完成最基础的 QTO；PlanSwift / STACK / Kreo 属于同类中高档工具。
- 单价来源：RSMeans 邮编级数据、客户自己的供应商报价与当地工会工资；不能凭空编单价。
- 协作与收款：NDA / 电子签、Stripe / PayPal / Wise、Google Drive 或客户指定加密空间。

3. 盈利模式

收入来源与定价：
- 按项目固定价（主流）：Vortex 公开价单工种 QTO 起 $149、全住宅/商业 $750–$4,500、工业与土木 $1,500–$9,500；1st Estimator 给出的行业区间是单工种 $150–$600、小住宅 $300–$900、中型商业 $1,000–$3,000、大型 $3,000–$10,000+；加急通常加价约 20%。
- 按月包/专属估算师：Vortex 公开价月度算量包 $1,995/月起、专属估算师 $1,499/月起。对每周投标的客户，这是最稳的现金流模型。
- 按小时：1st Estimator 给出的自由估算师区间 $35–$90/小时，适合变更单计价、价值工程等开放式工作。但 Upwork 当前真实挂牌里也能看到住宅 takeoff $10–$15/小时的离岸低价单，以及 $500 / $550 的固定价 BOQ 单——说明低端价格战真实存在。
- 按面积（$/sf）：常见于 HVAC 等机电工种，但复杂 MEP 项目容易低估工作量，不建议新手用。

利润空间（估算，不是统计）：
- 固定成本很低：Bluebeam Core $330/年；若用 Togal 则加 $299/月；加上样本制作与平台投标成本，启动约 $300–$1,500。
- 平台成本：Upwork 等按合同抽成并以 Connects 计费，行业资料称逐合同 0%–15%、每次投标约 $0.15，具体以签约时平台规则为准。
- 若自己做全部交付、不外包，扣工具/平台/税费后的净利率粗略可在 40%–70%；若把算量再转包给低价团队，净利率会明显下降。这个区间是基于公开定价与工具成本的推算，不是公开统计。
- 复购性较强：承包商每周投标，习惯了你的表格格式、成本代码和排除项写法后，更换供应商有真实摩擦；3–5 个月包客户比追散单更现实。

4. 入门门槛

技能：要能读建筑/结构/机电图纸，理解 CSI MasterFormat 分区、常见工种施工顺序、单位换算与损耗率，Excel 公式要熟。有施工、造价、设计或工程背景的人最快；纯新手建议先锁定一个工种（如 drywall 或 painting）学 4–8 周再接单，不要一上来接全专业 MEP。英语图纸与规格书阅读是硬要求。

工具：Excel（已有即可）+ Bluebeam Core $330/年为实用起步；Togal $299/月年付可选，先用演示或试用验证再订；不需要重型设备或库存。

资金：约 $300–$1,500（工具订阅、样本制作、平台投标、合同/收款工具）。几乎无需场地与设备投入。

时间：从零到第一单，有工程背景约 1–2 周，纯新手约 2–6 周；决定速度的不是证书，而是能否拿出 2–3 份标注清晰、排除项写全的样本。

5. 为什么适合 OPC / 数字游民

- 交付物全是文件（图纸、PDF、Excel），从获客到收款 100% 可远程异步；客户在北美，你在中国或东南亚都能交付。
- 时区大体友好：算量与出表不要求实时在线；但「投标日电话答疑」是加分项而非必选项，亚洲从业者应在报价单里明确响应窗口（例如邮件 12 小时内、电话另约），不要默认承诺随时接电话。
- 边际成本低：模板、成本码、标注习惯复用后，多一单主要消耗时间而非资金；一个人 20–30 单/月是可产量的量级，再往上需要转月包或分包。
- 客户结构天然适合一人公司：中小承包商不愿养全职估算师（1st Estimator 估算中级全职全负担约 $124,000/年，行业站点按资深口径算到 $162,120/年），你的价值就是把固定成本变成按单/按月的可变成本。
- 责任边界清楚：只做投标支持文档，不签章、不上工地、不承担施工结果，风险比现场服务干净得多。

6. 潜在收益（谨慎，不承诺）

以下都是公开参考数据，不等于个人收入；实际取决于图纸质量、工种专长、客户数量与所在地区。

- 市场基准：美国 Census 数据显示 2026 年 10 月建筑支出折年率 $2.2157 万亿，但前 10 个月同比 -2.8%，说明市场很大且正在走弱，成熟机会偏向公共工程、电力与数据中心。
- 职业基准：美国劳工统计局（BLS）2025 年 5 月 cost estimators 年薪中位 $78,740（$37.86/小时），从业 226,400 人，2025–35 预计 -3%，但每年约 17,600 个补缺岗位。这是雇员口径，不是自由职业收入。
- 新手阶段：按 $150–$600/单、每周 1–2 单估算，月毛收入约 $600–$2,400；扣除工具、平台与税费后，净额可能只有 $400–$1,800。这个阶段主要买的是样本与评价，不要期待高时薪。
- 成熟阶段：3–5 个月包客户 × $1,499–$1,995/月，加上零散商业单（$1,000–$3,000/单），月毛收入区间可到 $4,500–$10,000；行业站点给出的净利率 35%–45% 是小机构口径，个人能否达到完全取决于可计费小时数。
- 反面参照：Upwork 当前可见 $10–$15/小时的离岸住宅 takeoff 报价，说明没有本地单价数据与信任背书的纯算量，价格会被迅速压到低端。

7. 主要风险

- 市场风险：住宅与私人商业支出下行（Census 前 10 月 -2.8%）；客户更换供应商的转换成本低，价格比价透明；离岸团队以 $10–$30/小时报价挤压低端；AI 工具（Togal 等）把纯测量工时进一步压缩。
- 技术风险：图纸版本混乱、addenda 晚到、扫描图质量差会直接导致漏算；规范里要求的检测、测试、施工方法常不画在图面上，纯按图计量会系统性遗漏；软件订阅与 AI 工具迭代快，去年有效的流程今年可能要改。
- 合规风险：只能做估算与文档整理，不给法律意见、不替客户签署或盖章法定文件、不冒充持牌造价师/工程师；图纸与报价高度敏感，必须签 NDA、最小权限访问、交付后按约删除；跨境收款、税务居民身份与数据出境要按自身情况处理。
- 现金流风险：客户投标急但付款常是 net-30/60；返工与「再加一个工种」的范围蔓延会吃掉利润；建议 50% 预付、固定范围、明示 1–2 轮修订、排除项写进合同、超过范围另报价。

8. 不适合的人群

- 没有工程/施工背景，也不愿意花几周读图纸、规格书和工种规则的人。
- 无法接受任何同步沟通、只想做完全离线被动收入的人——投标日支持虽是加分项，但彻底失联会失去高价值客户。
- 对数字敏感但受不了「算错一格可能让客户输标」这种责任压力的人。
- 想靠低价海量 QTO 走量、或指望 AI 全自动出结果不做人工复核的人。
- 需要本地执照/签章身份才能开展业务的人；本方向明确不覆盖法定签章业务。

9. 三个可验证的入门步骤

1) 1–3 天：选一个工种（推荐 drywall 或 painting），用 Bluebeam Core 试用或现有 PDF 工具，拿一套公开/自制小图纸做一份样本：标注 PDF + Excel 数量表（单位、公式、损耗）+ 一页澄清与排除项。验证标准：能否在 3 小时内完成、数量是否能逐项回溯、排除项是否写得让外行也看懂。

2) 1–2 天：在 Upwork 上架一个固定价单工种 QTO 服务（首单 $150–$300），并对 5 个真实 BOQ/takeoff 职位投标，记录回复率与对方是否要求本地供应商。验证标准：72 小时内至少 1 个真实询价，或明确得知「必须美国本地/必须有美国经验」——两种结果都能决定要不要继续。

3) 2–3 天：用 LinkedIn/Google 找 10 家美国区域小型分包商，发一封含脱敏样本、4 小时报价承诺、明确排除项与 NDA 的短邮件，争取 1 个付费试单。验证标准：是否有人愿意付 50% 预付；若 10 家里 0 回复，说明样本或定位要换，不要继续投入工具订阅。

10. 核验来源

- 美国劳工统计局 BLS Cost Estimators 职业手册（2025 年中位年薪 $78,740、2025–35 -3%、每年约 17,600 岗位空缺）：https://www.bls.gov/ooh/business-and-financial/cost-estimators.htm
- 美国 Census 2026 年 10 月建筑支出新闻稿（折年率 $2.2157 万亿、前 10 月同比 -2.8%）：https://www.census.gov/construction/c30/current/index.html
- Vortex Estimating 2026 定价指南（单工种 $149 起、全估算 $750–$4,500、工业土木 $1,500–$9,500、月包 $1,995/月）：https://vortexestimating.com/blog/construction-estimating-services-cost
- 1st Estimator 内部雇佣 vs 远程外包成本对比（外包 $150–$10,000+/项目、自由估算师 $35–$90/小时、盈亏平衡约 103 投标/年）：https://1stestimator.com/in-house-vs-remote-estimator-cost
- Togal.AI 官网（AI 自动算量、Growth $299/用户/月年付、Excel 导出、SOC 2 Type II；功能与效率为厂商口径）：https://www.togal.ai/
- Bluebeam Revu 官方定价页（Basics $260 / Core $330 / Complete $440 / Max $590 每用户每年）：https://www.bluebeam.com/pricing/
- Upwork construction estimating 实时职位页（可见 $500 / $550 固定价 BOQ 与 $10–$15/小时离岸报价）：https://www.upwork.com/freelance-jobs/construction-estimating/
"""

artifacts = [
    {"label": "美国劳工统计局 BLS：Cost Estimators 职业手册（2025 中位薪资与岗位预测）", "path": "https://www.bls.gov/ooh/business-and-financial/cost-estimators.htm"},
    {"label": "美国 Census：2026 年 10 月建筑支出新闻稿", "path": "https://www.census.gov/construction/c30/current/index.html"},
    {"label": "Vortex Estimating：2026 外包估算服务定价指南", "path": "https://vortexestimating.com/blog/construction-estimating-services-cost"},
    {"label": "1st Estimator：内部估算师 vs 远程外包成本对比", "path": "https://1stestimator.com/in-house-vs-remote-estimator-cost"},
    {"label": "Togal.AI：AI 自动算量工具与公开定价", "path": "https://www.togal.ai/"},
    {"label": "Bluebeam：Revu 官方订阅定价", "path": "https://www.bluebeam.com/pricing/"},
    {"label": "Upwork：construction estimating 实时职位与报价", "path": "https://www.upwork.com/freelance-jobs/construction-estimating/"},
]

next_steps = [
    "1–3 天：选一个工种（drywall/painting），用 Bluebeam 试用或 PDF 工具做一份样本——标注 PDF + Excel 数量表（单位/公式/损耗）+ 澄清与排除项；验证能否 3 小时内完成且数量可逐项回溯。",
    "1–2 天：在 Upwork 上架固定价单工种 QTO（首单 $150–$300），向 5 个真实 BOQ/takeoff 职位投标；验证 72 小时内是否有真实询价，或是否明确要求美国本地供应商。",
    "2–3 天：联系 10 家美国区域小型分包商，发含脱敏样本、4 小时报价承诺与 NDA 的短邮件，争取 1 个 50% 预付的付费试单；0 回复就换样本或定位。",
]

result = {
    "taskId": "niche-opc-industry",
    "taskName": "每日小众赚钱行业：建筑工程量清单与造价估算外包（Construction Estimating / QTO）",
    "status": "success",
    "startedAt": STARTED_AT,
    "finishedAt": FINISHED_AT,
    "summary": "建筑工程量清单与造价估算外包（QTO / Bid Estimate），是替北美中小承包商把招标图纸转成标注 PDF、分项工程量表与排除项清单，帮助他们在投标截止前完成报价。需求藏在投标流程里、术语抬高 perceived 门槛，夹在施工、造价软件与会计师之间，几乎没人把它当独立生意；交付全是文件、工具成本可压到数百美元，一个人远程异步即可闭环，适合有工程/造价背景的 OPC 与数字游民。",
    "details": details,
    "sourceThread": "workbuddy-daily-niche-research",
    "labels": [
        "daily",
        "niche-industry",
        "opc",
        "digital-nomad",
        "construction-estimating",
        "quantity-takeoff",
        "cross-border-services",
        "technical-consulting",
    ],
    "nextSteps": next_steps,
    "artifacts": artifacts,
}

out_dir = ROOT / "runs-workbuddy" / "2026-12-04"
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / "niche-opc-industry.json"
with out_path.open("w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=2)
    f.write("\n")

print(f"wrote {out_path} ({len(details)} chars details, {len(artifacts)} artifacts)")
