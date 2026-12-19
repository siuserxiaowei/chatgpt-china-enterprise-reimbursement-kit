<div align="center">

# ChatGPT & Gemini 企业采购、国内增值税开票与 OA 报销开源模板库（2026-2027 实务版）

**面向中国大陆企业（研发 / 产品 / 市场 / 行政 / 管理层）与高校课题组（国自然 / 省部级纵向 / 企业横向课题）的 AI 订阅合规采购、国内数电普票与增值税专用发票开票、会计分录、三方比价与 OA 报销一站式开源工具箱**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit?color=0f766e&label=Release)](https://github.com/siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit/releases)
[![Last Commit](https://img.shields.io/github/last-commit/siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit?color=2563eb)](https://github.com/siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit/commits/main)
[![GitHub Stars](https://img.shields.io/github/stars/siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit?style=flat&color=f59e0b)](https://github.com/siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit/stargazers)
[![Python 3 Zero-Dep](https://img.shields.io/badge/Python-3.8%2B%20Zero--Dep%20CLI-3776ab.svg)](#本地命令行税负对比工具python-3--零依赖)
[![Templates](https://img.shields.io/badge/Templates-4%20套%20OA%2F财务%2F高校模板-10b981.svg)](#模板目录可直接复制使用)

**简体中文** | [繁體中文](README_ZH-TW.md) | [English](README_EN.md)

[企业对公采购](https://payforgpt.com/qiye-caigou) · [高校科研报销](https://payforgpt.com/lab) · [开票说明](https://payforgpt.com/invoices)

</div>

---

## 📂 2026-12 核心财务合规与报销专篇目录（articles/ 独立索引）

> **PayForGPT 开票说明（2026-12-19）**　国内数电普票票面税率 1%，专票票面税率 3%，含票实付金额另行报价（付款前书面确认抬头、类目与开票时间）。请通过[开票与客服](https://payforgpt.com/invoices)微信 **siuserxiaowei（小伟）** 核对对公转账或高校公务卡账户。站内个人私账付款无法补开单位抬头。

| 专篇序号 | 独立子文索引（`./articles/*.md`） | 适用读者与核心解决痛点 | 配套站内深度专页 |
| :---: | :--- | :--- | :--- |
| **01** | **[2026 国内 ChatGPT 代充能开发票吗？数电普票、增值税专票、境外英文 Invoice 与三流合一避坑核验指南](./articles/chatgpt-daichong-fapiao-zhuanpiao-2026.md)** | 客观对比市面 4 类凭证模式（英文 Receipt / 仅普票 / 境外壳代开 / 境内三流合一专票）及国税查验平台 5 步验真 | [国内增值税发票 vs 英文 Receipt 三流合一审计专文](https://payforgpt.com/blog/china-chatgpt-daichong-vat-invoice-vs-english-receipt-three-flow-audit-2026) · [开票说明](https://payforgpt.com/invoices) |
| **02** | **[2026 企业采购 ChatGPT Plus / Pro / Business 完整流程：对公转账、采购合同、三方比价与验收清单](./articles/chatgpt-qiye-caigou-duigong-hetong-2026.md)** | 2–50 人团队分层选型（Plus / 5x 对齐 Pro 100 / 20x 对齐 Pro 200 / Business 混配解锁 Skydive）、同口径询价与离职回收 | [企业对公采购专区](https://payforgpt.com/qiye-caigou) · [标准采购合同](https://payforgpt.com/company-ai-procurement-contract) |
| **03** | **[AI 订阅年底对公采购：开票时间、2027 分批开通与金蝶/用友分录](./articles/december-2026-fengzhang-ai-prepayment-kingdee-yonyou.md)** | 日常报销关闸 vs 对公合同锁单窗口、跨年预付账款分期摊销会计分录、年底紧急提单 6 要素表 | [12 月封账急救实操](https://payforgpt.com/blog/company-december-20-25-financial-closing-ai-prepayment-invoice-2026) · [金蝶/用友分录指南](https://payforgpt.com/blog/enterprise-ai-subscription-kingdee-yonyou-accounting-entries-amortization-2026) |
| **04** | **[高校课题组与科研实验室报销 ChatGPT / Codex / Gemini 实操：公务卡、学校对公转账与科研经费验收五步法](./articles/university-lab-gongwuka-nsfc-ai-reimbursement-2026.md)** | 高校计财处退单 5 大雷区、高校公务卡合规通道与学校对公电汇、国自然/横向课题验收归档清单 | [高校科研报销中心](https://payforgpt.com/lab) · [高校年底封账与公务卡指南](https://payforgpt.com/blog/university-december-year-end-closing-ai-reimbursement-card-guide-2026) |
| **05** | **[ChatGPT Skydive 企业试用表｜飞书、WPS、金蝶只画圈指路不代点](./articles/chatgpt-skydive-feishu-wps-kingdee-mac-windows-2026.md)** | Mac 与 Windows 分岗验收、TCC 和 TUN 工单、可复制的 OA 询价单 | [企业操作边界](https://payforgpt.com/blog/chatgpt-skydive-feishu-wps-kingdee-erp-draw-guide-china-enterprise-sop-2026) · [混编团队选型](https://payforgpt.com/blog/chatgpt-skydive-premiere-illustrator-shortcuts-vs-deepseek-windows-agent-2026) |

> **国家自然科学基金项目**　[国科金发诚〔2026〕764 号文](https://www.nsfc.gov.cn/p1/2871/2874/2884/145959.html)自 **2027-01-01** 起施行。支出须有与项目相关的真实科研用途，留存合规票据和验收材料。不得把订阅虚列为办公用品，不得列支论文润色、编辑、翻译或修改费用，也不得借预付、预存等方式变相转移项目资金。

- **2026-12 财务审计参考**：[2026 国内 ChatGPT 代充增值税发票 vs 境外英文 Receipt 与三流合一审计避坑指南](https://payforgpt.com/blog/china-chatgpt-daichong-vat-invoice-vs-english-receipt-three-flow-audit-2026)

---

> 所有模板均可直接复制粘贴到**钉钉、飞书、泛微、企业微信、金蝶/用友**或**高校计财处系统**中使用；配套零依赖 Python 3 本地税负测算 CLI 与 5 款免登录浏览器端 B2B 交互工具。

**报销前先核对三份材料**　将采购合同的签约主体、服务期和金额，与付款回单的收款方、发票的销售方及价税合计逐项核对，另附交付记录。

---

## 目录

- [📂 2026-12 核心财务合规与报销专篇目录（articles/ 独立索引）](#-2026-12-核心财务合规与报销专篇目录articles-独立索引)
- [为什么海外英文 USD Invoice 在国内财务与高校审计中经常卡单？](#为什么海外英文-usd-invoice-在国内财务与高校审计中经常卡单)
- [2026 年底关账与研发团队席位配比图谱](#2026-年底关账与研发团队席位配比图谱)
- [模板目录（可直接复制使用）](#模板目录可直接复制使用)
- [本地命令行税负对比工具（Python 3 · 零依赖）](#本地命令行税负对比工具python-3--零依赖)
- [5 款免费浏览器端 B2B 交互工具（免登录、零上传、纯本地计算）](#5-款免费浏览器端-b2b-交互工具免登录零上传纯本地计算)
- [核心实务参考指南](#核心实务参考指南)
- [🤝 Online Tools & Compliant Billing（在线工具与合规开票服务）](#-online-tools--compliant-billing在线工具与合规开票服务)
- [合规边界与服务说明](#合规边界与服务说明)
- [关联开源文档矩阵](#关联开源文档矩阵)
- [贡献、健康监测与 Star History](#贡献健康监测与-star-history)

---

## 为什么海外英文 USD Invoice 在国内财务与高校审计中经常卡单？

许多团队在自行用个人信用卡订阅海外 AI 工具后，拿着一份英文 `Invoice` / `Receipt` 去报销，常常在财务初审或年度审计环节被退回，核心原因集中在四个合规痛点：

1. **区分所得税凭证与增值税抵扣凭证**　境外采购可按[《企业所得税税前扣除凭证管理办法》第十一条](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5194804/content.html)留存境外发票或具有发票性质的收款凭证及相关税费缴纳凭证。境外收据本身不能直接用于抵扣国内增值税进项税。
2. **三流不一致（合同流 / 资金流 / 发票流）**：员工用个人信用卡或第三方虚拟卡付款、账单抬头为个人邮箱而非公司全称、缺少对应的服务协议或验收凭据，极易触发财务“三流不一致”预警或高校科研经费抽查问询。
3. **跨境采购的税务核对**　购买境外服务时，先请财务根据实际交易核实增值税扣缴义务和对外支付备案要求，再准备合同、付款记录和税费凭证。
4. **税目与开票品名踩红线**：部分非正规渠道以“办公用品”“日用品”“咨询费（无佐证）”等不实品名代开，一旦遇到金税四期品名比对、高企研发费用加计扣除核查或科研经费专项审计，容易产生税务调整与合规隐患。

### 合规“三流一致”实操路径

| 环节 | 核心要求 | 建议留存材料 |
| :--- | :--- | :--- |
| **合同流 / 业务流** | 明确采购标的为“信息技术服务 / 软件技术服务 / AI 算力与订阅技术支持”及服务周期 | 采购说明 / 服务协议 / OA 审批单 / 三方比价表（高校或大额） / 项目验收单 |
| **资金流** | 付款前由开票专线确认对公转账或高校公务卡账户 | 对公银行回单或高校公务卡付款凭证，核对收款人、日期和含票金额 |
| **发票流** | 取得中国大陆正规数电普通发票或 **增值税专用发票**，税目与真实业务匹配 | 数电发票 PDF/OFD/XML 原件（购买方名称与 18 位纳税人识别号准确无误） |

---

## 2026 年底关账与研发团队席位配比图谱

年末预算关账与研发团队多档位席位（ChatGPT Plus / 5x / 20x / Codex 与 Gemini Pro / Ultra）立项，可参考以下标准节奏与配比模型：

**年底关账**　先核对财务截止日和席位需求，再书面确认含票报价与开票时间。按合同付款后，核验发票并归档验收记录。请为审批和转账预留时间。

| 研发团队人数 | 基础席位 | 进阶席位 | 高配席位 |
| ---: | ---: | ---: | ---: |
| 5 | 3 | 2 | 0 |
| 20 | 12 | 6 | 2 |
| 50 | 30 | 15 | 5 |

---

## 模板目录（可直接复制使用）

| 序号 | 模板文件 | 适用场景与核心内容 |
| :---: | :--- | :--- |
| 01 | [templates/01-oa-reimbursement-memos.md](templates/01-oa-reimbursement-memos.md) | **6 套 OA 报销附言与立项说明模板**（钉钉 / 飞书 / 泛微 / 企业微信），覆盖研发、产品、市场、行政、高校课题组、管理层 |
| 02 | [templates/02-accounting-entries-and-tax-codes.md](templates/02-accounting-entries-and-tax-codes.md) | **会计分录、合法税收分类编码与跨境税负对比**：管理费用 vs 研发支出（高企加计扣除辅助账要点）、合法税目 vs“办公用品”红线、境外代扣增值税 vs 国内增值税专票对比 |
| 03 | [templates/03-university-grant-bid-and-acceptance.md](templates/03-university-grant-bid-and-acceptance.md) | **高校/国自然/横向课题采购归档模板**：《三方比价与选型说明表》与《AI 技术服务项目验收单》（含预算科目对齐清单） |
| 04 | [templates/04-dev-team-5-20-50-budget-proposal.md](templates/04-dev-team-5-20-50-budget-proposal.md) | **5 / 20 / 50 人研发团队年度预算测算方案与离职交接 SOP**：ChatGPT Plus / 5x / 20x / Codex（及可选 Gemini Pro / Ultra）分层配置模型、公式化预算表与员工离职回收清单 |

---

## 本地命令行税负对比工具（Python 3 · 零依赖）

除了在线网页工具外，本仓库提供纯本地命令行脚本 [`scripts/vat_deduction_calc.py`](./scripts/vat_deduction_calc.py)，一键测算「海外美元无票直付（跨境代扣假设情景）」与「国内合规主体增值税专票进项抵扣 / 高企研发费用加计扣除」的示例成本并输出 Markdown 汇总表。请用 `--unit-cny` 输入付款前书面确认的含票单价。跨境示例包含假设性附加费用，可能重复计入代扣税额，不能据此认定实际税负。

```bash
# 示例 1：5 席 × 12 个月，一般纳税人（增值税专票进项抵扣净成本测算参考）
python3 scripts/vat_deduction_calc.py --seats 5 --months 12 --taxpayer general

# 示例 2：5 席 × 12 个月，高新技术企业（增值税专票 + 研发费用税前加计扣除）
python3 scripts/vat_deduction_calc.py --seats 5 --months 12 --taxpayer hightech

# 查看全部参数（支持 general / hightech / small / university）
python3 scripts/vat_deduction_calc.py --help
```

---

## 5 款免费浏览器端 B2B 交互工具（免登录、零上传、纯本地计算）

如果你需要自动套用公式测算税负、生成带格式的打印版比价表 / 验收单 / 财务情况说明，可直接使用 PayForGPT 提供的 5 款免费纯前端交互工具（**无需注册登录、数据不上传服务器、打开即用**）：

| 工具名称 | 核心用途 | 直达链接 |
| :--- | :--- | :--- |
| **增值税专票抵扣试算器** | 按团队人数、订阅档位与一般纳税人进项抵扣规则，实时测算企业不含税真实采购成本 | [打开增值税专票抵扣试算器](https://payforgpt.com/qiye-caigou#procurement-calculator) |
| **跨境无票 vs 国内增值税专票真实税负对比计算器** | 对比海外直付（无国内发票 / 代扣代缴场景）与国内增值税专票采购在增值税、企业所得税下的真实综合成本 | [打开跨境税负对比计算器](https://payforgpt.com/tools/cross-border-tax-compare) |
| **高校与企业 AI 采购三方比价表与项目验收单一键生成器** | 在线填写项目名称、课题编号、三方报价与验收指标，一键导出可打印的比价表与项目验收单 | [打开比价表与验收单生成器](https://payforgpt.com/tools/procurement-bid-acceptance-generator) |
| **报销开票合规自查与财务说明单生成器** | 自查付款方式、抬头、税目与三流一致性，自动生成附在 OA 报销单后的财务情况说明 | [打开报销合规自查生成器](https://payforgpt.com/tools/invoice-reimbursement-check) |
| **科研/企业采购验收单与情况说明生成器** | 面向科研课题与企业行政，快速生成软件/信息技术服务采购情况说明与阶段性交付验收单 | [打开采购验收单生成器](https://payforgpt.com/tools/procurement-docs-generator) |

> **2026-12 新增免登录辅助工具（研发 ROI 与风控自查）**：[Codex 与双模型订阅 ROI 计算器](https://payforgpt.com/tools/codex-pro-roi-calculator) · [额度重置倒计时雷达](https://payforgpt.com/tools/quota-reset-tracker) · [AI 订阅 KYC 与封号风险自查](https://payforgpt.com/tools/kyc-ban-risk-check) · [境外付款失败排查与多币种预算](https://payforgpt.com/tools/payment-decline-check) · [ChatGPT Session JSON 本机安全检查](https://payforgpt.com/tools/session-inspector)

---

## 核心实务参考指南

如需进一步查阅开票流程、会计处理细节、科研经费科目归类或平台开票对比，可参考以下公开实务文档：

- **2026-12-16 新增：12 月底财务封账、金蝶/用友入账与各类企业集中采购 8 大指南**
  - [公司财务封账前如何确认开票排期与跨年分批交付](https://payforgpt.com/blog/company-december-20-25-financial-closing-ai-prepayment-invoice-2026)
  - [企业采购 ChatGPT / Codex / Gemini 财务怎么入账？技术服务费、预付账款会计分录与年底封账准则（金蝶/用友实操）](https://payforgpt.com/blog/enterprise-ai-subscription-kingdee-yonyou-accounting-entries-amortization-2026)
  - [年底封账员工买 ChatGPT / Cursor 只有英文 Invoice 报销被驳回怎么办？退单原因与转企业对公集中采购方案](https://payforgpt.com/blog/year-end-closing-english-invoice-rejected-corporate-procurement-switch-2026)
  - [国企、央企与上市公司采购 ChatGPT 怎么过内控审计？小额零星采购阈值、三方比价单与项目验收单实操](https://payforgpt.com/blog/soe-listed-company-chatgpt-procurement-internal-control-three-quotes-acceptance-2026)
  - [企业研发团队批量采购 ChatGPT Pro 200 / Pro 500 怎么开增值税专票？席位配比、对公合同与进项抵扣算账](https://payforgpt.com/blog/enterprise-rd-chatgpt-pro-200-pro-500-bulk-procurement-special-vat-invoice-2026)
  - [公司买 Cursor / Claude Code 没法对公转账开国内发票？2026 研发团队 AI 编程订阅集中采购与数电专票方案](https://payforgpt.com/blog/cursor-claude-code-no-china-fapiao-enterprise-codex-claude-max-procurement-2026)
  - [外贸、出海与设计团队企业采购 Google AI Ultra / Gemini Pro 怎么开国内发票？对比 Workspace 代理门槛与原号对公直采](https://payforgpt.com/blog/foreign-trade-design-google-ai-ultra-gemini-pro-enterprise-fapiao-vs-workspace-2026)
  - [高企与科技型中小企业采购 ChatGPT / Codex 能计入研发费用加计扣除吗？合规数电发票归集与税务备查资料清单](https://payforgpt.com/blog/tech-sme-high-tech-rd-super-deduction-ai-subscription-invoice-archive-2026)
- **2026-12-16 新增：OpenAI ChatGPT Skydive（GPT-6.1 Terra 实时桌面控屏）8 篇实战与企采选型矩阵**
  - [ChatGPT Skydive Mac 上手指南：系统门槛、辅助功能权限与基础用法](https://payforgpt.com/blog/chatgpt-skydive-mac-guide)
  - [ChatGPT Skydive 额度掉得太快？Pro 100/200/500 每周时长、Fastest 9 倍消耗与省配额实战指南](https://payforgpt.com/blog/chatgpt-skydive-quota-drain-pro-100-200-500-fastest-credits-guide-2026)
  - [买 ChatGPT Business 为什么没有 Skydive？Standard 与 Premium（$125）席位混配对比个人 Pro 及国内企业开票采购指南](https://payforgpt.com/blog/chatgpt-business-premium-vs-pro-skydive-seat-mixing-china-invoice-2026)
  - [ChatGPT Skydive 看网页邮件会被提示词注入吗？GPT-6.1 Terra 双层安全栈、防误触与 Custom Instructions 模板](https://payforgpt.com/blog/chatgpt-skydive-gpt-6-1-terra-prompt-injection-safety-custom-instructions-2026)
  - [ChatGPT Skydive 四大桌面工作流实战：Excel 年底财务对账、PPT/Figma 画圈改稿与终端排错指令手册](https://payforgpt.com/blog/chatgpt-skydive-mac-workflows-excel-figma-terminal-browser-playbook-2026)
  - [OpenAI Skydive、旧版 Computer Use、ChatGPT Dots 与 Codex 持久模式差在哪？2026 桌面 Agent 选型指南](https://payforgpt.com/blog/chatgpt-skydive-vs-computer-use-dots-claude-desktop-2026)
  - [ChatGPT Skydive 支持 Windows 吗？macOS 26 门槛、欧英区限制与 50% 额度暂停排障指南](https://payforgpt.com/blog/chatgpt-skydive-windows-macos26-eea-50-percent-pause-fix-2026)
  - [企业与高校实验室敢开 ChatGPT Skydive 看屏幕吗？零音视频留存边界、防误发红线与合规开票采购指南](https://payforgpt.com/blog/enterprise-lab-chatgpt-skydive-screen-privacy-invoice-guide-2026)
- **2026-12 最新企业开票实务与模型选型对比（2026-12-05 新增）**
  - [ChatGPT 开票必读：个人转账不能补开单位票，对公与公务卡合规开票指南](https://payforgpt.com/ai-subscriptions/chatgpt-personal-advance-reissue-domestic-vat-invoice-guide)
  - [企业年底采购的开票说明与咨询入口](https://payforgpt.com/invoices)
  - [企业跨年采购 ChatGPT：一次付款开票后的预付核对、分批开通台账与月末交接](https://payforgpt.com/ai-subscriptions/cross-year-ai-subscription-prepaid-invoice-accounting-guide)
  - [国自然与高校科研经费结题报销 ChatGPT、Gemini：发票品名与公务卡凭证清单](https://payforgpt.com/ai-subscriptions/nsfc-research-fund-chatgpt-gemini-invoice-category-guide)
  - [企事业单位电子签采购 AI 订阅：OA 立项、签署授权、对公付款与逐席验收归档](https://payforgpt.com/ai-subscriptions/e-signature-contract-ai-subscription-oa-approval-guide)
  - [2027 Q1 企业 AI 年度预算立项模板：GPT-6.2、Codex、Gemini 混采测算](https://payforgpt.com/ai-subscriptions/2027-q1-enterprise-ai-budget-proposal-template-guide)
  - [AI 代充平台发票合规横向对比清单](https://payforgpt.com/compare/daichong-invoice-compliance)
  - [GPT-6.2 Astra/Sol 与 Claude Fable 5.2/Opus 5.5 怎么选？写代码与防封对比](https://payforgpt.com/blog/gpt-6-2-astra-sol-vs-claude-fable-5-2-opus-5-5-guide-2026)
  - [GPT-6.2 Astra/Sol 与 Gemini 4 Neon/Carbon 怎么选？榜单实测与订阅决策指南](https://payforgpt.com/blog/gpt-6-2-astra-sol-vs-gemini-4-neon-carbon-guide-2026)
  - [GPT-6.2 Astra 与 DeepSeek V4.1 Flash 怎么选？免费版够用吗与高频工作对比](https://payforgpt.com/blog/gpt-6-2-astra-vs-deepseek-v4-1-flash-free-enough-2026)
- **企业报销与开票总览**
  - [ChatGPT 企业报销与国内开票全流程指南](https://payforgpt.com/chatgpt-invoice-reimbursement)
  - [国内增值税数电普票 / 增值税专票开票说明](https://payforgpt.com/invoices)
  - [企业对公采购与团队批量开通说明](https://payforgpt.com/qiye-caigou)
  - [Gemini Pro / Ultra 企业与个人合规订阅说明](https://payforgpt.com/gemini-pro)
- **财税与科研深度实务专栏**
  - [跨境 AI 账单代扣代缴增值税 vs 国内增值税专用发票深度对比](https://payforgpt.com/ai-subscriptions/cross-border-ai-invoice-vat-withholding-vs-domestic-special-invoice)
  - [AI 订阅服务会计分录与高企研发费用加计扣除辅助账实操指南](https://payforgpt.com/ai-subscriptions/ai-subscription-accounting-entries-rd-super-deduction-guide)
  - [高校科研经费采购 AI 服务的预算科目归类与合同模板要点](https://payforgpt.com/ai-subscriptions/university-research-grant-ai-budget-categories-contract-template)
  - [主流 AI 代充/采购平台能否开具中国大陆增值税发票横向对比](https://payforgpt.com/ai-subscriptions/which-ai-recharge-platforms-issue-china-vat-invoice-comparison)

---

## 🤝 Online Tools & Compliant Billing（在线工具与合规开票服务）

本开源模板库由 **[PayForGPT](https://payforgpt.com/)** 持续整理与维护，旨在帮助中国大陆企业财务、研发团队及高校科研课题组以低摩擦方式完成 AI 订阅合规采购与报销归档。

| 采购场景 | 开票与结算支持 | 政策与入口 |
| :--- | :--- | :--- |
| **企业与研发团队批量采购** | 对公银行转账 + 电子/盖章采购合同 + 数电普票或增值税专用发票 | 普票票面税率 1%，专票票面税率 3%，含票实付金额另行报价 → [企业对公采购专区](https://payforgpt.com/qiye-caigou) |
| **高校课题组与科研经费报销** | 学校对公转账 / 高校公务卡通道 + 三方比价与项目交付验收单 | 付款前请先联系开票专线确认抬头、票种与付款账户 → [高校科研报销中心](https://payforgpt.com/lab) · [开票与样票说明](https://payforgpt.com/invoices) |
| **零成本预算测算与 OA 归档工具** | 浏览器纯本地运行，免注册登录，不上传企业数据 | [企采预算试算器](https://payforgpt.com/qiye-caigou#procurement-calculator) · [比价表与验收单生成器](https://payforgpt.com/tools/procurement-bid-acceptance-generator) |

---

## 合规边界与服务说明

为确保信息透明与合规使用，请在使用本模板库及关联工具前知悉以下边界声明：

1. **独立第三方定位**：PayForGPT 为独立第三方技术服务与采购履约服务提供方，与 OpenAI、Google、Anthropic 等海外服务商无官方隶属、授权代理或合资关系。
2. **支付方式边界**　个人订单以结算页显示的支付宝或人工转账为准。单位抬头须在付款前通过开票专线确认对公转账或高校公务卡账户。不支持微信支付或加密货币结算。
3. **发票与税种边界**：开具中国大陆正规增值税电子发票（数电普通发票或增值税专用发票），发票内容须与真实采购的技术服务业务一致，严禁虚开或套开不实品名。
4. **库存与品类边界**：当前支持 ChatGPT（Plus / 5x / 20x / Codex）与 Gemini（Pro / Google AI Ultra）合规履约与开票；**暂不提供 Claude Pro 自动发货库存**（相关文档仅作企业报销合规边界科普）。
5. **退款政策边界**：常规订单遵循**充值失败全额退款**原则；针对 Gemini 土耳其区订阅遵循**质保订阅，非违规掉订阅按剩余天数按比例退款，封号不换**规则。完整判定标准与时效请以 [PayForGPT 退款政策](https://payforgpt.com/refund) 公示条款为准。
6. **免责声明**：本开源仓库中的 OA 模板、会计分录示例、税收分类编码参考及预算模型均基于中国大陆常规企业与高校财税实务整理，**不构成正式税务师、注册会计师或法律意见**。实际入账科目、研发加计扣除认定及科研经费列支口径，请以贵单位财务制度、主管税务机关及高校计财处最新规定为准；实际零售价格请以 [官网实时价格目录](https://payforgpt.com/price) 及 [Gemini 专区](https://payforgpt.com/gemini-pro) 为准。

---

### 2026-12 口径更新与延伸入口

> **2026-12-19 开票与客服更新**　国内数电普票票面税率 1%，专票票面税率 3%，含票实付金额另行报价（付款前书面确认抬头、类目与开票时间）。[开票与客服](https://payforgpt.com/invoices)微信 **siuserxiaowei（小伟）**。

- 开通前核对服务边界、临时 Session 处理方式与售后规则：[PayForGPT 信任与安全说明](https://payforgpt.com/trust)
- Codex 额度、Plus / Pro 5x / Pro 20x 档位怎么选：[Codex 充值与档位说明](https://payforgpt.com/codex)

## 关联开源文档矩阵

| 开源仓库 | 核心定位 | 适合人群 | 在线阅读（GitHub Pages） |
| :--- | :--- | :--- | :--- |
| **[chatgpt-china-enterprise-reimbursement-kit](https://github.com/siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit)**（本仓库） | OA 报销附言、会计分录、高校比价验收模板 + Python 增值税专票税负试算 CLI | 企业财务、研发负责人、高校科研助理 | [打开网页版](https://siuserxiaowei.github.io/chatgpt-china-enterprise-reimbursement-kit/) |
| **[chatgpt-china-invoice-reimbursement-guide](https://github.com/siuserxiaowei/chatgpt-china-invoice-reimbursement-guide)** | 国内企业与高校科研 ChatGPT & Gemini 采购报销与合规开票全量自查手册 | 一般纳税人企业、小规模/工作室、高校师生 | [打开网页版](https://siuserxiaowei.github.io/chatgpt-china-invoice-reimbursement-guide/) |
| **[hk-macau-chatgpt-guide-2026](https://github.com/siuserxiaowei/hk-macau-chatgpt-guide-2026)** | 2026 港澳台（香港・澳門・台灣 + 香港英文）ChatGPT & Gemini 實戰與報帳手冊 | 香港/澳門/台灣個人與大灣區跨境團隊 | [打開網頁版](https://siuserxiaowei.github.io/hk-macau-chatgpt-guide-2026/) |
| **[chatgpt-env-pow-doctor](https://github.com/siuserxiaowei/chatgpt-env-pow-doctor)** | 零依赖 Node.js / Python CLI + Agent Skill：实测 ChatGPT / Codex / Gemini 降智 PoW、IP/ASN 风险与节点延迟 | 开发者、港澳台与内地重度 AI 用户 | [打开仓库](https://github.com/siuserxiaowei/chatgpt-env-pow-doctor) |
| **[ai-subscription-codex-invoice-handbook](https://github.com/siuserxiaowei/ai-subscription-codex-invoice-handbook)** | 2026 AI 订阅档位、Codex CLI 配置模板、国内增值税专票核对与港澳台排障速查手册 | 终端开发者、研发主管、采购人员 | [打开仓库](https://github.com/siuserxiaowei/ai-subscription-codex-invoice-handbook) |

---

## 贡献、健康监测与 Star History

- **欢迎贡献**：欢迎企业财务、研发管理者、高校科研助理提交 Issue 或 Pull Request，补充不同 OA 系统（如金蝶云星瀚、用友 BIP、泛微 e-cology、高校天财/复翼系统）的字段适配经验。本仓库采用 [MIT License](LICENSE) 开源。
- **每周自动巡检**：仓库已配置 GitHub Actions 每周一自动校验 Python CLI 脚本与核心工具链接可达性，最新巡检报告见 [`HEALTH.md`](HEALTH.md)。

<a href="https://star-history.com/#siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit&type=Date" />
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit&type=Date" width="100%" />
  </picture>
</a>
