<div align="center">

# China Enterprise ChatGPT & Gemini Procurement, 3% VAT Fapiao & OA Reimbursement Kit (2026–2027)

**Open-source compliance templates, accounting entries, procurement comparison forms, and a zero-dependency Python 3% VAT tax calculator built for China WFOEs, multinational subsidiaries, R&D teams, and university research grants.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit?color=0f766e&label=Release)](https://github.com/siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit/releases)
[![Last Commit](https://img.shields.io/github/last-commit/siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit?color=2563eb)](https://github.com/siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit/commits/main)
[![GitHub Stars](https://img.shields.io/github/stars/siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit?style=flat&color=f59e0b)](https://github.com/siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit/stargazers)
[![Python 3 Zero-Dep](https://img.shields.io/badge/Python-3.8%2B%20Zero--Dep%20CLI-3776ab.svg)](#local-cli-tax-comparison-calculator-python-3--zero-dependencies)

[简体中文](README.md) | [繁體中文](README_ZH-TW.md) | **English**

[Corporate Procurement & 3% VAT Fapiao](https://payforgpt.com/qiye-caigou) · [China Fapiao Guide](https://payforgpt.com/chatgpt-invoice-reimbursement) · [3% VAT Deduction Calculator](https://payforgpt.com/qiye-caigou#procurement-calculator) · [Cross-Border Tax Compare](https://payforgpt.com/tools/cross-border-tax-compare) · [Bid & Acceptance Generator](https://payforgpt.com/tools/procurement-bid-acceptance-generator)

</div>

---

## Why Foreign USD Invoices Fail China WFOE & Subsidiary Audits

When IT leads or finance managers at multinational China subsidiaries (WFOEs / joint ventures) or domestic R&D teams purchase ChatGPT (Plus / 5x / 20x / Codex) or Gemini (Pro / Google AI Ultra) via personal corporate cards or foreign credit cards, the resulting English USD `Invoice` / `Receipt` is frequently rejected during local tax audits and reimbursement reviews:

1. **Not a Recognized Mainland China Tax Voucher**: Under China's State Taxation Administration (STA) rules, deductible domestic business expenses require official China electronic VAT invoices (*ShuDian Fapiao*, 数电发票) verifiable in the national tax portal. Overseas USD commercial receipts lack a China 18-digit Tax ID (USCC) and cannot be credited for input VAT.
2. **Broken "Three-Flow Consistency" (三流合一)**: Auditors check that **Contract Flow**, **Fund Flow**, and **Invoice Flow** match the exact legal entity. Personal credit card reimbursements or mismatched billing emails often fail internal compliance checks.
3. **Cross-Border Withholding Tax Overhead**: Remitting USD overseas for IT services formally requires withholding 6% VAT plus local surtaxes (~12% of VAT), filing translated contracts, and completing cross-border tax filings—creating disproportionate administrative friction for software subscriptions.
4. **Improper Invoice Categories ("Office Supplies" Red Line)**: Mislabeling AI software subscriptions as "office supplies" or unrelated goods triggers Golden Tax Phase IV (金税四期) mismatch alerts and jeopardizes High-Tech Enterprise R&D super-deduction claims.

<p align="center">
  <img src="assets/01-zhihu-reimburse-3flow-flowchart.png" alt="Foreign USD Receipt Rejection vs Mainland China Electronic VAT Fapiao Three-Flow Compliance Flowchart" width="100%" />
</p>
<p align="center"><sub>Figure 1: Common rejection path with overseas USD receipts vs. compliant Mainland China Three-Flow (Contract + Bank Transfer or University Purchasing Card + Electronic VAT Fapiao) workflow</sub></p>

---

## Ready-to-Use Templates (Copy & Paste into DingTalk / Feishu / SAP / Weaver OA)

| # | File | Target Audience & Scope |
| :---: | :--- | :--- |
| 01 | [templates/01-oa-reimbursement-memos.md](templates/01-oa-reimbursement-memos.md) | **6 OA Approval & Reimbursement Memo Templates** covering R&D, Product, Marketing, Admin/IT, University Grants, and Executive sign-off |
| 02 | [templates/02-accounting-entries-and-tax-codes.md](templates/02-accounting-entries-and-tax-codes.md) | **PRC GAAP Accounting Entries & Tax Classification Codes**: R&D Expense vs. G&A, legitimate IT/software tax categories vs. red-line items, cross-border 6% VAT withholding vs. domestic 3% VAT special fapiao |
| 03 | [templates/03-university-grant-bid-and-acceptance.md](templates/03-university-grant-bid-and-acceptance.md) | **Three-Vendor Bid Comparison & Project Acceptance Forms** formatted for Chinese universities, NSFC grants, and enterprise audit archives |
| 04 | [templates/04-dev-team-5-20-50-budget-proposal.md](templates/04-dev-team-5-20-50-budget-proposal.md) | **5 / 20 / 50-Seat R&D Team Budget Model & Offboarding SOP**: Tiered ChatGPT Plus / 5x / 20x / Codex & Gemini Pro / Ultra seat allocation plus employee departure account handover checklist |

<p align="center">
  <img src="assets/03-b2b-december-closing-timeline.png" alt="Year-End December Closing Timeline for China Enterprise AI Procurement and VAT Fapiao" width="100%" />
</p>
<p align="center"><sub>Figure 2: Year-end financial closing timeline — reserve 3–5 business days for corporate bank transfer and Three-Flow verification</sub></p>

<p align="center">
  <img src="assets/04-b2b-dev-team-quota-budget-map.png" alt="5 / 20 / 50-Seat R&D Team AI Quota and Budget Allocation Map" width="100%" />
</p>
<p align="center"><sub>Figure 3: Tiered seat allocation across 5-person, 20-person, and 50-person engineering teams</sub></p>

---

## Local CLI Tax Comparison Calculator (Python 3 · Zero Dependencies)

Run [`scripts/vat_deduction_calc.py`](./scripts/vat_deduction_calc.py) completely offline to compare overseas USD direct billing (with theoretical 6% cross-border VAT withholding) against domestic 3% VAT special fapiao input-tax credit and corporate income tax deductions:

```bash
# General taxpayer (3% VAT special fapiao deduction), 5 seats x 12 months
python3 scripts/vat_deduction_calc.py --seats 5 --months 12 --taxpayer general

# Certified High-Tech Enterprise (3% VAT special fapiao + R&D super-deduction)
python3 scripts/vat_deduction_calc.py --seats 5 --months 12 --taxpayer hightech

# Full CLI options (general / hightech / small / university)
python3 scripts/vat_deduction_calc.py --help
```

---

## 5 Free Client-Side B2B Tools (No Login, Zero Data Upload)

| Tool | Purpose | Direct Link |
| :--- | :--- | :--- |
| **3% VAT Special Fapiao Calculator** | Calculate net ex-tax procurement cost for general taxpayers based on seat count and subscription tier | [Launch Calculator](https://payforgpt.com/qiye-caigou#procurement-calculator) |
| **Cross-Border vs. Domestic 3% VAT Compare** | Compare overseas USD billing / withholding tax against domestic 3% special fapiao net tax cost | [Launch Comparator](https://payforgpt.com/tools/cross-border-tax-compare) |
| **Three-Vendor Bid & Acceptance Generator** | Generate printable vendor comparison sheets and project acceptance forms locally in your browser | [Launch Generator](https://payforgpt.com/tools/procurement-bid-acceptance-generator) |
| **Reimbursement Compliance Self-Check** | Audit payment method, invoice title, tax category, and three-flow readiness before OA submission | [Launch Self-Check](https://payforgpt.com/tools/invoice-reimbursement-check) |
| **Procurement Memo & Contract Draft Generator** | Generate Chinese procurement justifications, draft service agreements, and settlement certificates | [Launch Generator](https://payforgpt.com/tools/procurement-docs-generator) |

---

## 🤝 Online Tools & Compliant Billing

This open-source repository is maintained by **[PayForGPT](https://payforgpt.com/)** to help China-based enterprises, WFOE finance teams, and research institutions obtain compliant China mainland electronic VAT invoices (*fapiao*) for AI subscriptions.

- **[PayForGPT invoicing](https://payforgpt.com/invoices)**　Standard mainland electronic VAT invoices are available on the same day at the listed price with no surcharge. A 3% special VAT invoice issued by a small enterprise carries an additional fee. For either type, confirm the legal name, service category, authorized payment account (corporate transfer or university purchasing card) and final total with the invoicing team before paying. Personal checkout payments cannot be reissued in an institution’s name.
- **Live Retail & Team Catalog**: For individual seats, small teams (1–4 seats), or Gemini plans, check live pricing directly on [PayForGPT Pricing](https://payforgpt.com/price) and [Gemini Pro / Ultra](https://payforgpt.com/gemini-pro).

### Transparency & Compliance Boundaries

1. **Independent Third-Party Provider**: PayForGPT is an independent third-party fulfillment and technical billing service—not an official subsidiary, agency, or affiliate of OpenAI, Google, or Anthropic.
2. **Payment methods**　For personal orders, follow the checkout options for Alipay or manual transfer. For institutional invoices, use the account confirmed in advance by the invoicing team. WeChat Pay and cryptocurrencies are unsupported.
3. **China Mainland VAT Invoices**: Issues genuine Mainland China electronic VAT normal invoices (数电普票) and 3% VAT special invoices (3% 增值税专用发票) strictly matching actual IT/technical services.
4. **Stock Availability**: Currently fulfills ChatGPT (Plus / 5x / 20x / Codex) and Gemini (Pro / Google AI Ultra). **No Claude Pro auto-delivery stock is currently available** (Claude articles are compliance references only).
5. **Scoped Refund Policy**: Full refund if top-up/provisioning fails (`充值失败全额退款`). For Gemini Turkey-region subscriptions: guaranteed subscription coverage with pro-rata refund for remaining days if non-violation drop occurs; account bans are not replaced (`质保订阅，非违规掉订阅按剩余天数按比例退款，封号不换`). See [Refund Policy](https://payforgpt.com/refund) for full terms.
6. **Disclaimer**: All accounting entries, tax codes, and templates are for operational reference only and do not constitute formal tax, CPA, or legal advice. Always confirm final treatment with your local finance team and competent tax authority.

---

## Sister Open-Source Repositories

| Repository | Focus | GitHub Pages |
| :--- | :--- | :--- |
| **[chatgpt-china-enterprise-reimbursement-kit](https://github.com/siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit)** (This Repo) | OA templates, PRC GAAP accounting entries, university bid forms & Python 3% VAT CLI | [Live Docs](https://siuserxiaowei.github.io/chatgpt-china-enterprise-reimbursement-kit/) |
| **[chatgpt-china-invoice-reimbursement-guide](https://github.com/siuserxiaowei/chatgpt-china-invoice-reimbursement-guide)** | Full Mainland China enterprise & university ChatGPT/Gemini invoice & compliance handbook | [Live Docs](https://siuserxiaowei.github.io/chatgpt-china-invoice-reimbursement-guide/) |
| **[hk-macau-chatgpt-guide-2026](https://github.com/siuserxiaowei/hk-macau-chatgpt-guide-2026)** | 2026 Hong Kong, Macau & Taiwan ChatGPT/Gemini payment, card troubleshooting & GBA billing guide | [Live Docs](https://siuserxiaowei.github.io/hk-macau-chatgpt-guide-2026/) |
