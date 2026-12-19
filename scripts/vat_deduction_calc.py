#!/usr/bin/env python3
"""
ChatGPT / Gemini 企业采购 3% 增值税专票抵扣与跨境税负对比计算器（本地 CLI 版）

纯本地运行，不上传任何企业信息。测算结果仅供企业内部预算立项与财税初步评估参考，
实际入账科目、增值税进项抵扣与研发费用加计扣除请以贵司财务及主管税务机关核定为准。

在线互动网页版（免登录）：
- 3% 专票抵扣试算器：https://payforgpt.com/qiye-caigou#procurement-calculator
- 跨境无票 vs 国内 3% 专票税负对比：https://payforgpt.com/tools/cross-border-tax-compare
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass

# 国内专票按票面税率拆分已确认的含票报价。跨境假设单独计算。
VAT_SPECIAL_RATE = 0.03
CROSS_BORDER_WITHHOLDING_VAT_RATE = 0.06
SURTAX_RATE = 0.12  # Legacy hypothetical charge, not a statutory cross-border surtax.


@dataclass(frozen=True)
class TaxCompareResult:
    seats: int
    months: int
    unit_cny: float
    unit_usd: float
    fx_rate: float
    taxpayer: str
    cit_rate: float
    overseas_base_cny: float
    overseas_withholding_vat: float
    overseas_surtax: float
    overseas_total_cash: float
    overseas_no_invoice_cit_risk: float
    domestic_gross: float
    domestic_vat_deduction: float
    domestic_pretax_cost: float
    domestic_cit_saving: float
    domestic_net_cost: float


def compute(
    *,
    seats: int,
    months: int,
    unit_cny: float,
    unit_usd: float,
    fx_rate: float,
    taxpayer: str,
    cit_rate: float,
) -> TaxCompareResult:
    total_units = seats * months

    # Path A: Overseas direct USD billing (no China VAT invoice)
    overseas_base_cny = unit_usd * fx_rate * total_units
    # Hypothetical VAT withholding for the overseas scenario only.
    overseas_withholding_vat = overseas_base_cny / (1.0 + CROSS_BORDER_WITHHOLDING_VAT_RATE) * CROSS_BORDER_WITHHOLDING_VAT_RATE
    overseas_surtax = overseas_withholding_vat * SURTAX_RATE
    overseas_total_cash = overseas_base_cny + overseas_withholding_vat + overseas_surtax
    # Potential CIT adjustment exposure if unable to substantiate pre-tax deduction
    overseas_no_invoice_cit_risk = overseas_base_cny * cit_rate

    # Path B: Domestic compliant China VAT invoice (general/high-tech 3% special invoice; small-scale ordinary invoice)
    domestic_gross = unit_cny * total_units
    if taxpayer in ("general", "hightech"):
        domestic_pretax_cost = domestic_gross / (1.0 + VAT_SPECIAL_RATE)
        domestic_vat_deduction = domestic_gross - domestic_pretax_cost
    else:
        domestic_pretax_cost = domestic_gross
        domestic_vat_deduction = 0.0

    # Corporate Income Tax saving (high-tech R&D super-deduction 100% extra = 200% deduction)
    if taxpayer == "hightech":
        domestic_cit_saving = domestic_pretax_cost * 2.0 * cit_rate
    elif taxpayer in ("general", "small"):
        domestic_cit_saving = domestic_pretax_cost * cit_rate
    else:
        domestic_cit_saving = 0.0

    domestic_net_cost = domestic_gross - domestic_vat_deduction - domestic_cit_saving

    return TaxCompareResult(
        seats=seats,
        months=months,
        unit_cny=unit_cny,
        unit_usd=unit_usd,
        fx_rate=fx_rate,
        taxpayer=taxpayer,
        cit_rate=cit_rate,
        overseas_base_cny=overseas_base_cny,
        overseas_withholding_vat=overseas_withholding_vat,
        overseas_surtax=overseas_surtax,
        overseas_total_cash=overseas_total_cash,
        overseas_no_invoice_cit_risk=overseas_no_invoice_cit_risk,
        domestic_gross=domestic_gross,
        domestic_vat_deduction=domestic_vat_deduction,
        domestic_pretax_cost=domestic_pretax_cost,
        domestic_cit_saving=domestic_cit_saving,
        domestic_net_cost=domestic_net_cost,
    )


def format_markdown(r: TaxCompareResult) -> str:
    taxpayer_labels = {
        "general": "一般纳税人（3% 专票抵扣）",
        "hightech": "高新技术企业（3% 专票 + 100% 研发加计扣除）",
        "small": "小规模纳税人 / 工作室（1% 数电普票，不抵扣）",
        "university": "高校 / 科研课题组（按 1% 数电普票入账，不抵扣）",
    }
    return f"""# AI 订阅采购税负对比测算摘要（本地计算）

- **采购规模**：{r.seats} 席 × {r.months} 个月（共 {r.seats * r.months} 席·月）
- **单位身份**：{taxpayer_labels.get(r.taxpayer, r.taxpayer)}（参考所得税率 {r.cit_rate * 100:.0f}%）
- **国内含票单价输入**：¥{r.unit_cny:,.2f} / 席·月｜**海外参考单价**：US${r.unit_usd:,.2f} × 汇率 {r.fx_rate:.2f}

| 对比维度 | 路径 A：海外美元直付（假设情景） | 路径 B：国内采购（按含票报价） |
| :--- | ---: | ---: |
| 账面支出金额 | ¥{r.overseas_base_cny:,.2f} | ¥{r.domestic_gross:,.2f} |
| 跨境代扣增值税（假设） | +¥{r.overseas_withholding_vat:,.2f} | ¥0.00 |
| 假设额外费用（代扣额的 12%） | +¥{r.overseas_surtax:,.2f} | ¥0.00 |
| 专票进项抵扣试算（符合条件时） | ¥0.00 | -¥{r.domestic_vat_deduction:,.2f} |
| 合规税前扣除 / 研发加计节税估算 | 若无合规扣除凭证，可能调增（约 ¥{r.overseas_no_invoice_cit_risk:,.2f}） | -¥{r.domestic_cit_saving:,.2f} |
| **综合实际净成本参考（假设算例）** | **¥{r.overseas_total_cash:,.2f}（未含调增风险）** | **¥{r.domestic_net_cost:,.2f}** |

> **测算限制**　默认单价仅为算例。海外情景加计了假设的额外费用，且可能重复计入已包含在原价中的代扣税额，不能据此认定实际税负或判断哪种采购方式更便宜。入账与抵扣以财务核定为准。
>
> **PayForGPT 开票说明**　国内数电普票票面税率 1%，专票票面税率 3%，含票实付金额另行报价（付款前书面确认抬头、类目与开票时间）。开票与客服微信 siuserxiaowei（小伟）。
> 在线互动版：https://payforgpt.com/tools/cross-border-tax-compare
"""


def main() -> None:
    parser = argparse.ArgumentParser(
        description="ChatGPT / Gemini 企业采购 3% 专票抵扣与跨境税负对比计算器（纯本地零上传）"
    )
    parser.add_argument("--seats", type=int, default=5, help="采购席位数（默认 5）")
    parser.add_argument("--months", type=int, default=12, help="采购月数（默认 12）")
    parser.add_argument("--unit-cny", type=float, default=1520.0, help="国内含票单价 CNY（默认 1520 仅为演示，请输入付款前书面确认的报价）")
    parser.add_argument("--unit-usd", type=float, default=200.0, help="海外官方美元参考单价 USD（默认 200）")
    parser.add_argument("--fx", type=float, default=7.25, help="美元兑人民币参考汇率（默认 7.25）")
    parser.add_argument(
        "--taxpayer",
        choices=["general", "hightech", "small", "university"],
        default="general",
        help="单位纳税人身份：general / hightech / small / university（默认 general）",
    )
    parser.add_argument("--cit-rate", type=float, default=None, help="企业所得税率（默认 general=0.25, hightech=0.15, small=0.05, university=0.0）")
    args = parser.parse_args()

    default_cit = {"general": 0.25, "hightech": 0.15, "small": 0.05, "university": 0.0}[args.taxpayer]
    cit_rate = default_cit if args.cit_rate is None else args.cit_rate

    res = compute(
        seats=max(1, args.seats),
        months=max(1, args.months),
        unit_cny=max(0.0, args.unit_cny),
        unit_usd=max(0.0, args.unit_usd),
        fx_rate=max(1.0, args.fx),
        taxpayer=args.taxpayer,
        cit_rate=max(0.0, min(0.5, cit_rate)),
    )
    print(format_markdown(res))


if __name__ == "__main__":
    main()
