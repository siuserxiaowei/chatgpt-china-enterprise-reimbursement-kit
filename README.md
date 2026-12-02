# ChatGPT 企业采购、国内增值税开票与 OA 报销开源模板库（2026-2027 实务版）

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Scope](https://img.shields.io/badge/Scope-中国大陆企业与高校财务实务-0f766e.svg)](#模板目录)
[![Invoice](https://img.shields.io/badge/VAT-中国大陆数电普票%20%2F%206%25%20专票-2563eb.svg)](#核心实务参考指南)

面向中国大陆企业（研发 / 产品 / 市场 / 行政 / 管理层）与高校课题组（国自然 / 省部级纵向 / 企业横向课题）的 **ChatGPT（Plus / 5x / 20x / Codex）及 Gemini（Pro / Ultra）合规采购、国内增值税开票、会计分录与 OA 报销开源模板库**。所有模板均可直接复制粘贴到钉钉、飞书、泛微、企业微信或高校计财处系统中使用。

---

## 为什么海外英文 USD Invoice 在国内财务与高校审计中经常卡单？

许多团队在自行用个人信用卡订阅海外 AI 工具后，拿着一份英文 `Invoice` / `Receipt` 去报销，常常在财务初审或年度审计环节被退回，核心原因集中在四个合规痛点：

1. **非中国大陆合法税前扣除凭证**：根据国家税务总局《企业所得税税前扣除凭证管理办法》，境内支出一般需取得中国大陆税务机关监制的增值税发票；海外商户出具的英文商业收据（Invoice）既无国内税务监制章，也无法直接在电子税务局勾选认证抵扣进项税。
2. **三流不一致（合同流 / 资金流 / 发票流）**：员工用个人信用卡或第三方虚拟卡付款、账单抬头为个人邮箱而非公司全称、缺少对应的服务协议或验收凭据，极易触发财务“三流不一致”预警或高校科研经费抽查问询。
3. **跨境代扣代缴隐性税负与申报成本**：若企业试图按“境外服务采购”走正规对公付汇并税前扣除，往往需要自行向税务局办理代扣代缴 6% 增值税及附加税费、备齐英文合同翻译件与对外支付税务备案，单笔合规人工成本高，且若未妥善处理可能面临补税与滞纳金风险。
4. **税目与开票品名踩红线**：部分非正规渠道以“办公用品”“日用品”“咨询费（无佐证）”等不实品名代开，一旦遇到金税四期品名比对、高企研发费用加计扣除核查或科研经费专项审计，容易产生税务调整与合规隐患。

### 合规“三流一致”实操路径

| 环节 | 核心要求 | 建议留存材料 |
| :--- | :--- | :--- |
| **合同流 / 业务流** | 明确采购标的为“信息技术服务 / 软件技术服务 / AI 算力与订阅技术支持”及服务周期 | 采购说明 / 服务协议 / OA 审批单 / 三方比价表（高校或大额） / 项目验收单 |
| **资金流** | 企业对公银行转账，或经授权的支付宝实名支付后凭合规票据报销 | 对公银行回单或支付宝付款凭证（付款时间、金额与发票金额一致） |
| **发票流** | 取得中国大陆正规数电普通发票或 **6% 增值税专用发票**，税目与真实业务匹配 | 数电发票 PDF/OFD/XML 原件（购买方名称与 18 位纳税人识别号准确无误） |

---

## 模板目录（可直接复制使用）

| 序号 | 模板文件 | 适用场景与核心内容 |
| :---: | :--- | :--- |
| 01 | [templates/01-oa-reimbursement-memos.md](templates/01-oa-reimbursement-memos.md) | **6 套 OA 报销附言与立项说明模板**（钉钉 / 飞书 / 泛微 / 企业微信），覆盖研发、产品、市场、行政、高校课题组、管理层 |
| 02 | [templates/02-accounting-entries-and-tax-codes.md](templates/02-accounting-entries-and-tax-codes.md) | **会计分录、合法税收分类编码与跨境税负对比**：管理费用 vs 研发支出（高企加计扣除辅助账要点）、合法税目 vs“办公用品”红线、境外代扣 6% 增值税 vs 国内 6% 专票对比 |
| 03 | [templates/03-university-grant-bid-and-acceptance.md](templates/03-university-grant-bid-and-acceptance.md) | **高校/国自然/横向课题采购归档模板**：《三方比价与选型说明表》与《AI 技术服务项目验收单》（含预算科目对齐清单） |
| 04 | [templates/04-dev-team-5-20-50-budget-proposal.md](templates/04-dev-team-5-20-50-budget-proposal.md) | **5 / 20 / 50 人研发团队年度预算测算方案与离职交接 SOP**：ChatGPT Plus / 5x / 20x / Codex（及可选 Gemini Pro / Ultra）分层配置模型、公式化预算表与员工离职回收清单 |

---

## 5 款免费浏览器端 B2B 交互工具（免登录、零上传、纯本地计算）

如果你需要自动套用公式测算税负、生成带格式的打印版比价表 / 验收单 / 财务情况说明，可直接使用 PayForGPT 提供的 5 款免费纯前端交互工具（**无需注册登录、数据不上传服务器、打开即用**）：

| 工具名称 | 核心用途 | 直达链接 |
| :--- | :--- | :--- |
| **6% 专票抵扣试算器** | 按团队人数、订阅档位与一般纳税人 6% 进项抵扣规则，实时测算企业不含税真实采购成本 | [打开 6% 专票抵扣试算器](https://payforgpt.com/qiye-caigou#procurement-calculator) |
| **跨境无票 vs 国内 6% 专票真实税负对比计算器** | 对比海外直付（无国内发票 / 代扣代缴场景）与国内 6% 专票采购在增值税、企业所得税下的真实综合成本 | [打开跨境税负对比计算器](https://payforgpt.com/tools/cross-border-tax-compare) |
| **高校与企业 AI 采购三方比价表与项目验收单一键生成器** | 在线填写项目名称、课题编号、三方报价与验收指标，一键导出可打印的比价表与项目验收单 | [打开比价表与验收单生成器](https://payforgpt.com/tools/procurement-bid-acceptance-generator) |
| **报销开票合规自查与财务说明单生成器** | 自查付款方式、抬头、税目与三流一致性，自动生成附在 OA 报销单后的财务情况说明 | [打开报销合规自查生成器](https://payforgpt.com/tools/invoice-reimbursement-check) |
| **科研/企业采购验收单与情况说明生成器** | 面向科研课题与企业行政，快速生成软件/信息技术服务采购情况说明与阶段性交付验收单 | [打开采购验收单生成器](https://payforgpt.com/tools/procurement-docs-generator) |

---

## 核心实务参考指南

如需进一步查阅开票流程、会计处理细节、科研经费科目归类或平台开票对比，可参考以下公开实务文档：

- **企业报销与开票总览**
  - [ChatGPT 企业报销与国内开票全流程指南](https://payforgpt.com/chatgpt-invoice-reimbursement)
  - [国内增值税数电普票 / 6% 专票开票说明](https://payforgpt.com/invoices)
  - [企业对公采购与团队批量开通说明](https://payforgpt.com/qiye-caigou)
  - [Gemini Pro / Ultra 企业与个人合规订阅说明](https://payforgpt.com/gemini-pro)
- **财税与科研深度实务专栏**
  - [跨境 AI 账单代扣代缴增值税 vs 国内 6% 增值税专用发票深度对比](https://payforgpt.com/ai-subscriptions/cross-border-ai-invoice-vat-withholding-vs-domestic-special-invoice)
  - [AI 订阅服务会计分录与高企研发费用加计扣除辅助账实操指南](https://payforgpt.com/ai-subscriptions/ai-subscription-accounting-entries-rd-super-deduction-guide)
  - [高校科研经费采购 AI 服务的预算科目归类与合同模板要点](https://payforgpt.com/ai-subscriptions/university-research-grant-ai-budget-categories-contract-template)
  - [主流 AI 代充/采购平台能否开具中国大陆增值税发票横向对比](https://payforgpt.com/ai-subscriptions/which-ai-recharge-platforms-issue-china-vat-invoice-comparison)

---

## 合规边界与服务说明

为确保信息透明与合规使用，请在使用本模板库及关联工具前知悉以下边界声明：

1. **独立第三方定位**：PayForGPT 为独立第三方技术服务与采购履约服务提供方，与 OpenAI、Google 等海外服务商无官方隶属、授权代理或合资关系。
2. **支付方式边界**：仅支持 **支付宝（Alipay）** 与 **中国大陆企业对公银行转账**；**不支持微信支付**，亦不支持 USDT 等任何加密货币结算。
3. **发票与税种边界**：开具中国大陆正规增值税电子发票（数电普通发票或 6% 增值税专用发票），发票内容须与真实采购的技术服务业务一致，严禁虚开或套开不实品名。
4. **退款政策边界**：退款仅适用于约定情形（如服务开通失败或符合服务协议的按比例退费规则），具体判定标准与时效请以 [PayForGPT 退款政策](https://payforgpt.com/refund) 公示条款为准。
5. **免责声明**：本开源仓库中的 OA 模板、会计分录示例、税收分类编码参考及预算模型均基于中国大陆常规企业与高校财税实务整理，**不构成正式税务师、注册会计师或法律意见**。实际入账科目、研发加计扣除认定及科研经费列支口径，请以贵单位财务制度、主管税务机关及高校计财处最新规定为准；实际产品价格以官网实时页面报价为准。

---

## 贡献与反馈

欢迎企业财务、研发管理者、高校科研助理提交 Issue 或 Pull Request，补充不同 OA 系统（如金蝶云星瀚、用友 BIP、泛微 e-cology、高校天财/复翼系统）的字段适配经验。本仓库采用 [MIT License](LICENSE) 开源。

---

## 本地命令行税负对比工具（Python 3 · 零依赖）

除了在线网页工具外，本仓库提供纯本地命令行脚本 [`scripts/vat_deduction_calc.py`](./scripts/vat_deduction_calc.py)，一键测算「海外美元无票直付（含理论跨境 6% 增值税代扣参考）」与「国内合规主体 6% 专票进项抵扣 / 高企 100% 研发加计扣除」的综合净成本并输出 Markdown 汇总表：

```bash
# 示例：5 席 × 12 个月，高新技术企业（6% 专票 + 100% 研发加计扣除）
python3 scripts/vat_deduction_calc.py --seats 5 --months 12 --taxpayer hightech

# 查看全部参数（支持 general / hightech / small / university）
python3 scripts/vat_deduction_calc.py --help
```

---

## 关联开源文档矩阵

- **国内企业开票与高校报销全量指南**：[siuserxiaowei/chatgpt-china-invoice-reimbursement-guide](https://github.com/siuserxiaowei/chatgpt-china-invoice-reimbursement-guide)（[网页版](https://siuserxiaowei.github.io/chatgpt-china-invoice-reimbursement-guide/)）
- **2026 港澳台（香港・澳門・台灣 + 香港英文）ChatGPT & Gemini 實戰手冊**：[siuserxiaowei/hk-macau-chatgpt-guide-2026](https://github.com/siuserxiaowei/hk-macau-chatgpt-guide-2026)（[網頁版](https://siuserxiaowei.github.io/hk-macau-chatgpt-guide-2026/)）
