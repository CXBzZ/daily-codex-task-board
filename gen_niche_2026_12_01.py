import json
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
DATE = "2026-12-01"

sections = [
"""1. 行业是什么，为什么小众

一句话定义：SBOM（Software Bill of Materials，软件物料清单）与开源供应链合规服务，就是以独立顾问身份替中小软件厂商、IoT/嵌入式设备商、SaaS 和供应商，生成并持续维护机器可读的软件成分清单（SPDX / CycloneDX），核对开源许可证义务、关联 CVE 与 VEX，输出可用于客户采购问卷、CRA/NIST/政府采购合规的“可审计证据包”；它不卖安全平台、不出法律意见、不代替客户做 CE 合规声明。

它小众，首先因为术语黑话把需求藏了起来：SBOM、SPDX、CycloneDX、VEX、provenance、CRA 这些词在安全圈之外几乎没人主动搜索。真实客户不知道自己要“SBOM 服务”，他们只知道“大客户发来一份采购问卷要我们提供软件成分清单”“投标材料里要求附 SBOM”“Log4j 那类漏洞来了，我们不知道哪几个固件版本受影响”。搜索词高度分散在采购、投标、固件维护和法务问卷里。

其次，它夹在几个大行业之间：SCA/供应链安全平台（Snyk、Black Duck、Mend、JFrog）卖的是订阅工具，律所和知识产权代理做法律判断，认证咨询做体系文件，而“一个人帮你把清单跑出来、核准确、写成客户能收下的证据”这层中端落地服务长期空缺。第三，门槛被高估：外人以为必须懂二进制逆向和 GPL 判例才能碰，实际核心工作是“跑免费工具 + 逐字段核验 + 写清楚报告与边界”。

关键证据是“生成了但没用好”的巨大断层：Black Duck 2025 嵌入式报告称 70.8% 的组织已生成 SBOM；DZone 2025 调查中 63% 至少基础采用 SBOM，但只有 24% 真正把它当作合规或安全工具使用；CRA 合规调查里只有 14% 的企业启动较完整措施，12% 已完成全部产品 SBOM、32% 只做部分、25% 尚未开始。需求真实存在，只是没人把它当成一个独立可购买的职业服务。

与仪表盘已覆盖方向明确区分：这不是“AI 红队测试”（测模型应用安全）、不是“隐私合规搭建”（GDPR/CCPA Cookie 同意）、不是“代码审计/E2E 测试”（找 Bug）、不是“软件与 App 本地化”（翻译与 LQA），也不是“专利/IP 代理”（法律权利）。本方向交付的核心是“成分清单 + 许可证义务矩阵 + 漏洞关联 + 可审计证据链”。""",

"""2. 如何运作

典型客户与需求触发：①卖给欧盟的中小 IoT/工业设备/医疗器械制造商，CRA 报告义务已于 2026-09-11 生效、完整义务 2027-12-11 适用；②想进大企业或政府供应链的中小 SaaS 与独立开发者，被采购问卷要求提交 SBOM 与开源许可证说明；③被上游 OEM 要求提供 SBOM 的 Tier 2/3 汽车零部件供应商；④刚经历或担心 Log4Shell 类事件、需要快速回答“我们哪些产品受影响”的团队；⑤在做融资/并购尽调、被投资人追问开源合规风险的公司。触发点几乎都不是“想做安全”，而是“客户/合同/法规要求我交一份证明”。

核心交付物：①SPDX 2.2/2.3/3.0 或 CycloneDX 1.4–1.6 JSON 清单，按 CISA 2026 最低要素逐项齐备（组件名、版本、供应商、哈希、许可证、作者、工具名、生成上下文与依赖关系）；②清单质量核验报告（覆盖度、传递依赖比例、二进制/片段识别情况、哈希与版本准确性、生成时效）；③开源许可证义务矩阵（GPL/LGPL/AGPL/Apache-2.0/MIT/BSD/CC 等的义务、copyleft 风险点、需要的归因文本与源码提供判断）；④CVE 关联与 VEX/可达性说明（哪些漏洞在本产品中实际可达、哪些是可接受的误报）；⑤可审计证据包（构建命令、commit SHA、产物哈希、时间戳、签名、工具版本）；⑥客户问卷/投标应答模板与持续更新记录。

完整工作流：线索与筛选 → 免费 30 分钟诊断（客户给一个 repo、容器镜像或固件包）→ 界定范围与报价（按产品线/版本数/是否含固件）→ 签 NDA 与最小权限（只读仓库、指定 CI artifact、不接生产凭证）→ 用 Syft/Trivy/cdxgen 生成清单 → 人工核验传递依赖、vendored 代码、二进制组件与许可证冲突 → 用 NVD/OSV 关联 CVE 并按可达性写 VEX → 输出清单 + 核验报告 + 义务矩阵 + 证据包 → 客户确认后交付并按版本收更新费 → 进入月度 retainer（新版本清单、季度复核、问卷应答）。全程只做工程与证据，法律效力部分明确转介客户律师/合规官。

关键工具与平台：Syft（Anchore 开源，Apache-2.0，单二进制，支持 CycloneDX/SPDX，扫目录/镜像/文件系统）、Grype 与 Trivy（漏洞匹配与扫描）、cdxgen（OWASP CycloneDX 项目）、Microsoft SBOM Tool（MIT，可校验 SPDX）、GitHub 依赖图导出（各套餐免费）、ScanCode Toolkit（许可证与片段识别）、Dependency-Track（开源 SBOM 持续监控平台）、OSV/NVD 漏洞库、SPDX 与 CycloneDX 官方规范；商业选项 FOSSA、Snyk、Mend、Black Duck（客户可能已采购，需能对接其导出格式）；GPG/cosign 签名、Notion/Excel 报告模板、Stripe/PayPal 收款。""",

"""3. 盈利模式

收入来源与定价方式：①一次性诊断与首份清单（按产品/产品线）；②按版本或构建批次计费的持续更新；③开源许可证审计与整改 sprint（归因文本、依赖替换、CI 中加许可证门禁）；④CRA / 采购问卷就绪辅导（把法规映射成工程流程与文档，不出法律意见）；⑤月度托管 retainer（版本更新 + 季度复核 + 客户问卷应答 + 新 CVE 快速响应）；⑥供应商 SBOM 验收与差异比对。

公开可靠报价目前稀缺——本次调研没有找到可信的 SBOM 自由职业者平均时薪或项目单价样本，因此任何“行业均价”都应打折看待。可用的方向性锚点有两类：一是 Upwork 公开费率表（专业开发/AI/咨询类 75–150+ 美元/小时，DevOps 40–100、网络安全开发 40–90），说明相近技能的市场带；二是一位独立顾问公开自述的开源许可证合规业务，费率从 75 美元/小时（通用建议）→125（游戏行业专精）→200（含审计与整改的整体交付），并把服务分三层：许可证审计 2,000–5,000 美元、整改 sprint 5,000–15,000 美元、持续合规 retainer 3,000 美元/月——这是单一个例，不是市场均值。

综合来看，可按交付物而非工时定价：单产品线首份清单 + 核验报告 500–2,000 美元；后续版本更新 300–800 美元/版本；许可证审计 1,000–5,000 美元；整改 sprint 2,000–8,000 美元；托管 retainer 500–2,000 美元/月。以上为基于相邻技能与个例的建议区间，不是收入承诺。

利润空间：核心工具全部开源免费，现金支出主要是时间、少量云与签名成本（0–200 美元/月）、平台佣金（约 10–20%）和税负。若有效费率落在 60–150 美元/小时，扣除工具后服务毛利大致 60–85%；真正压利润的是人工核验（传递依赖、二进制、许可证冲突）与返工，低估这部分会让报价立刻亏损。市场结构在向服务倾斜：Mordor 预计开源风险管理中的服务业务 2026–2031 年 CAGR 约 23.43%；另一口径预计软件供应链安全中软件占 2025 年收入 71%、服务占 29%，服务 CAGR 约 18.5%。

复购与长期合同：天然强复购——每次构建、每个新版本、每个新 CVE 都会让旧清单过期；CRA 的报告与更新义务是持续的；客户问卷会反复来。因此 6–12 个月 retainer + 有限 SLA 比一次性交付更理想，也更容易排期。""",

"""4. 入门门槛

技能：需要会看至少一种依赖树（npm / Maven / pip / Go modules / cargo）、Docker 与 CI 基础（GitHub Actions 或 GitLab CI）、读懂常见许可证条款（GPL/LGPL/AGPL 的 copyleft 边界、Apache-2.0 专利授权、MIT/BSD 归因、CC-NC 陷阱）、理解 CVE/CVSS 与 VEX 基本概念、能写结构清晰的核验报告。按每天 1–2 小时，2–6 周可达到“生成合格清单 + 基础核验 + 报告”水平；复杂判定（动态链接与 LGPL、二进制片段匹配、CRA 条款映射）需要数月项目经验，初期应明确转介边界。

工具：起步 0 美元——Syft、Trivy、Grype、cdxgen、Microsoft SBOM Tool、ScanCode、Dependency-Track 均为开源免费，SPDX/CycloneDX 规范公开；GitHub 依赖图导出已含在各套餐中。可选商业工具/平台年费 0–6,000 美元，等有稳定客户再上。

资金：约 ¥0–3,000（域名邮箱、NDA 与合同模板、作品集站点、少量云与代码签名），不需要库存、场地或重型设备。切勿垫付客户商业工具许可或法律的合规认证费用。

时间：从零到第一单约 2–8 周。前 2 周做 2–3 个公开项目的样板清单与报告，第 3–6 周在开发者社区/Upwork/LinkedIn 定向发布固定价首单，第 6–8 周拿到第一个付费试单。""",

"""5. 为什么适合 OPC / 数字游民

异步交付、时区不敏感：工作对象是客户给的仓库、镜像或固件包与生成的清单文件，全程不需要同步会议；客户在美国、欧盟或日本，你按自己的作息交付，紧急 CVE 响应靠约定 SLA 和轮值窗口解决，不靠坐在办公室。

客户天然全球：CRA 管的是所有卖进欧盟的带数字元素产品，美国联邦采购与 NIST SSDF、日本 2026 财年启动的供应链评价体系都在推同类要求；客户不关心你在哪，只关心清单是否达标、证据是否可复核。

边际成本低、可复用：开源工具零许可费，清单生成自动化，人工集中在核验与报告；从第二个客户起主要复制同一套 SOP、检查表与报告模板，新增交付不增加固定资产。

可产品化但不依赖招人：把核验清单、义务矩阵模板、问卷应答库沉淀成可售的自助模板，或只保留高价值复核环节自己把关，是典型的“一人公司放大”路径；供货商验收与持续 retainer 让少量客户即可支撑全职收入。

高客单、低频率、强黏性：一次审计 2,000–5,000 美元、月度 retainer 500–2,000 美元，3–6 个稳定客户即可达到可观收入；切换供应商意味着重建清单与证据链，客户黏性高于普通文案/设计类自由职业。""",

"""6. 潜在收益（谨慎，不承诺）

重要前提：以下均为公开行业数据、平台区间与个例自述，不是对任何个人收入的预测或承诺；不同机构口径差异可达数倍，不能相加。

市场规模（参考）：Mordor Intelligence 口径下开源风险管理市场 2025 年 24.6 亿美元、2026 年 29.3 亿美元、2031 年 78.3 亿美元，CAGR 21.72%；Strategic Revenue Insights 预计软件供应链安全市场 2025 年 24 亿美元、2035 年 148.6 亿美元，CAGR 20.0%，其中 SBOM Management 是最快增长子品类（CAGR 25.4%），服务占 2025 年收入 29% 且 CAGR 18.5%；Meticulous Research 口径为 2025 年 29.5 亿美元→2036 年 175.1 亿美元，CAGR 17.4%。

需求侧（参考）：Black Duck 2025 年 70.8% 组织已生成 SBOM、39.4% 因客户与伙伴要求而生成（高于法规驱动的 31.5%）；DZone 2025 年 63% 基础采用、仅 24% 真正用于合规/安全；Anchore 2024 年仅 49% 为自研软件、45% 为使用的开源项目做 SBOM、41% 向供应商索取，但 78% 计划未来 18 个月扩大使用；CRA 调查中 29% 把 SBOM 建立与持续监控列为主要挑战。

收入参考（参考，非承诺）：Upwork 公开费率表显示专业开发/咨询类约 75–150+ 美元/小时；一位独立顾问自述开源许可证合规费率从 75→125→200 美元/小时、审计 2,000–5,000 美元、整改 5,000–15,000 美元、retainer 3,000 美元/月（个例，不可外推）。本次调研未找到可靠的 SBOM 自由职业者平均收入样本。

分阶段的条件性区间：新手阶段（0–6 个月，2–3 个小客户、以首份清单与审计为主）月收入约 1,000–3,000 美元，前提是能稳定拿到试单并通过核验；成熟阶段（6–18 个月，3–6 个 retainer 客户 + 1–2 个审计大单、有口碑与内容渠道）月收入约 5,000–15,000 美元。这些区间高度依赖客户规模、交付深度与获客能力，绝大多数人会落在区间下沿甚至低于下沿。""",

"""7. 主要风险

市场风险：Syft/Trivy 一条命令即可生成清单，GitHub 依赖图原生导出，Snyk/Black Duck 等平台把 SBOM 当订阅附赠功能，单份“生成清单”会被迅速商品化、价格锚定到极低；只有核验质量、许可证判断与证据链能保住溢价。另一方面，法规执行节奏若放缓（CRA 全面义务 2027-12-11 才适用），客户紧迫感可能低于预期。

技术风险：传递依赖（约 64%）与需二进制/片段识别的组件（约 16%）容易被 manifest-only 工具漏掉；vendored 代码、嵌套 JAR、静态链接、固件提取都会让清单“看起来完整但不可用”；新构建让旧清单立即过期；VEX/可达性判断错误会误导客户处置优先级；AI 生成代码扩大未跟踪依赖，进一步抬高举证难度。

合规风险：不得输出法律意见、代替客户签署 CE 符合性声明或承担公告机构职责；CRA 细则与标准仍在演进，2026-09-11 的报告义务与 2027-12-11 的全面义务要区分清楚；客户源码与固件属高敏感数据，必须 NDA + 最小权限 + 加密存储 + 交付后删除约定；面向受制裁地区或受出口管制技术的客户要筛查；跨境服务的税务居民身份、常设机构与发票合规需专业会计确认。

现金流风险：企业账期常见 30–90 天，审计交付周期 2–6 周；获客高度依赖口碑与技术内容，冷邮件转化率低（有从业者自述不足 2%，且付费广告 Zero qualified leads 的个例）；持续维护意味着长期投入，若按固定价承接无限次更新会被拖垮，必须在合同中写死版本数、复核轮次与 SLA。""",

"""8. 不适合的人群

- 完全不懂依赖管理与构建流程的人：不会核验工具输出，就无法对清单质量负责。
- 想靠“持证/签字”赚钱的人：本方向不替代律师、公告机构或合规认证签字，需要资质的人应走律所或认证机构路线。
- 追求快速现金的人：从零到第一单通常 2–8 周，建立信任与案例需要更久。
- 不愿处理保密源码、不愿签 NDA 或无法做最小权限隔离的人：一次泄露就足以毁掉业务。
- 只想跑脚本交付、不愿做人工核验与书面报告的人：那部分价值会被免费工具彻底替代。
- 期待被动收入、不愿持续跟进新 CVE 与版本更新的人：这是“持续合规”生意，不是一次性倒卖。""",

"""9. 三个可验证的入门步骤

步骤 1（1 天，验证技术可行性）：选一个真实开源项目（如一个你熟悉的 npm 或 Python 项目）与一个公开容器镜像，用 Syft 生成 CycloneDX 和 SPDX 两份清单，用 Trivy 做一次漏洞关联，然后逐项对照 CISA 2026 最低要素勾验（组件、版本、供应商、哈希、许可证、作者、工具名、生成上下文、依赖关系）。验证信号：能生成两份格式正确、字段齐全、可被 Dependency-Track 导入的清单，并能说清哪些字段缺失。

步骤 2（1–2 天，验证交付物价值）：对同一项目做一次迷你许可证审计——用 Syft/ScanCode 输出许可证清单，人工核对 10 个高频许可证的义务与 copyleft 风险，写一份 1 页报告（含“哪些依赖要注意、为什么、建议怎么处理、哪些结论超出我的边界”）。验证信号：报告能让一个开发者的具体疑问被回答，而不是泛泛的“建议咨询律师”。

步骤 3（1–3 天，验证付费意愿）：定向列出 10 家“卖欧盟/做 IoT 或嵌入式/近期在投标”的中小公司，给其中 5 家发一份基于步骤 1–2 的免费 SBOM 诊断 offer；同时在开发者社区或 LinkedIn 发一篇短文（主题如“CRA 报告义务已生效：你的产品 SBOM 缺了哪几个字段”），看是否有 inbound 咨询。继续信号：至少 1 家愿意提供仓库/镜像做试做，或 3 条具体报价反馈；否则换细分客户群重测。""",

"""10. 核验来源

[1] CISA：2026 Minimum Elements for a Software Bill of Materials（2026 版最低要素，替代 2021 NTIA 版；AI/SaaS 可能需要额外要素）— https://www.cisa.gov/resources-tools/resources/2026-minimum-elements-software-bill-materials-sbom
[2] 欧盟委员会：Cyber Resilience Act 官方专题（2024-12-10 生效；2026-09-11 起报告义务；2027-12-11 起主要义务）— https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act
[3] Mordor Intelligence（经 GII 发布）：Open Source Risk Management Market 2026–2031（2025 年 24.6 亿美元→2031 年 78.3 亿美元，CAGR 21.72%；CRA 与人才缺口驱动）— https://www.giiresearch.com/report/moi2155669-open-source-risk-management-market-share-analysis.html
[4] Strategic Revenue Insights：Software Supply Chain Security Market 2026–2035（2025 年 24 亿美元→2035 年 148.6 亿美元；SBOM Management CAGR 25.4%；服务占 29%）— https://strategicrevenueinsights.com/industry/software-supply-chain-security-market
[5] CyberSecurityStats 转载 Black Duck《The State of Embedded Software Quality and Safety 2025》（70.8% 组织生成 SBOM；39.4% 因客户/伙伴要求）— https://cybersecuritystats.com/reports/black-duck/the-state-of-embedded-software-quality-and-safety-2025
[6] SD Times：Anchore 2024 软件供应链安全调查（49% 为自研软件做 SBOM、41% 向供应商索取、78% 计划扩大使用）— https://sdtimes.com/security/report-only-1-in-5-organizations-have-full-visibility-into-their-software-supply-chain
[7] Anchore Syft 官方 GitHub 仓库（免费开源 SBOM 生成器，Apache-2.0，支持 SPDX/CycloneDX）— https://github.com/anchore/syft
[8] SPDX 官方站点（Linux Foundation 项目，ISO/IEC 5962:2021 许可证合规标准）— https://spdx.dev/""",
]

details = "\n\n".join(sections)

data = {
    "taskId": "niche-opc-industry",
    "taskName": "每日小众赚钱行业：SBOM 与开源供应链合规服务（Software Bill of Materials / Open Source Compliance）",
    "status": "success",
    "startedAt": "2026-12-01T09:13:16+08:00",
    "finishedAt": datetime.now(ZoneInfo("Asia/Shanghai")).isoformat(timespec="seconds"),
    "summary": "SBOM 与开源供应链合规服务，是替中小软件厂商、IoT/嵌入式设备商与 SaaS 生成并持续维护机器可读的软件成分清单（SPDX/CycloneDX），核对开源许可证义务、关联 CVE 与 VEX，输出可供客户采购问卷与 CRA/NIST 合规使用的可审计证据包。需求被藏在采购问卷、投标材料和法规期限里，很多人已生成清单却不会持续维护与核验；工具开源免费、交付 100% 异步、客户全球且复购强，是典型的一人公司/数字游民方向。",
    "details": details,
    "sourceThread": "workbuddy-daily-niche-research",
    "labels": [
        "daily",
        "niche-industry",
        "opc",
        "digital-nomad",
        "sbom",
        "open-source-compliance",
        "software-supply-chain",
        "cra-readiness",
    ],
    "nextSteps": [
        "1 天：用 Syft 对 1 个开源项目和 1 个公开镜像生成 CycloneDX + SPDX 清单，Trivy 关联 CVE，并对照 CISA 2026 最低要素逐项勾验，确认字段齐全且可导入 Dependency-Track。",
        "1–2 天：做一份迷你开源许可证审计样板——输出许可证清单、人工核对 10 个高频许可证义务，写 1 页风险报告并明确写出“哪些结论超出我的边界”。",
        "1–3 天：向 10 家卖欧盟/做 IoT 嵌入式/近期投标的中小公司定向发送免费 SBOM 诊断 offer，并发一篇 CRA 期限相关的技术短文；以 1 个愿意提供仓库试做的回复或 3 条具体报价反馈为继续信号。",
    ],
    "artifacts": [
        {"label": "CISA：2026 SBOM 最低要素（替代 2021 NTIA 版）", "path": "https://www.cisa.gov/resources-tools/resources/2026-minimum-elements-software-bill-materials-sbom"},
        {"label": "欧盟委员会：Cyber Resilience Act 官方专题与时间线", "path": "https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act"},
        {"label": "Mordor Intelligence：开源风险管理市场 2025–2031 规模与 CAGR", "path": "https://www.giiresearch.com/report/moi2155669-open-source-risk-management-market-share-analysis.html"},
        {"label": "Strategic Revenue Insights：软件供应链安全市场与 SBOM 增速", "path": "https://strategicrevenueinsights.com/industry/software-supply-chain-security-market"},
        {"label": "Black Duck 2025 嵌入式报告：70.8% 组织已生成 SBOM", "path": "https://cybersecuritystats.com/reports/black-duck/the-state-of-embedded-software-quality-and-safety-2025"},
        {"label": "SD Times / Anchore 2024 调查：SBOM 采用与索取比例", "path": "https://sdtimes.com/security/report-only-1-in-5-organizations-have-full-visibility-into-their-software-supply-chain"},
        {"label": "Anchore Syft：免费开源 SBOM 生成器（Apache-2.0）", "path": "https://github.com/anchore/syft"},
        {"label": "SPDX 官方站点：许可证合规与 ISO/IEC 5962 标准", "path": "https://spdx.dev/"},
    ],
}

out = ROOT / "runs-workbuddy" / DATE / "niche-opc-industry.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"wrote {out} ({len(details)} chars in details)")
