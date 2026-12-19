<div align="center">

# ChatGPT & Gemini 內地企業採購、中國大陸增值稅開票與 OA 報銷開源模板庫（2026-2027 實務版）

**專為大灣區跨境團隊、港資／台資內地分公司、研發部門及高校課題組打造的 ChatGPT（Plus / 5x / 20x / Codex）與 Gemini（Pro / Ultra）中國大陸合規採購、數電普票／3% 增值稅專用發票開票、會計分錄與 OA 報銷開源工具箱**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit?color=0f766e&label=Release)](https://github.com/siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit/releases)
[![Last Commit](https://img.shields.io/github/last-commit/siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit?color=2563eb)](https://github.com/siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit/commits/main)
[![GitHub Stars](https://img.shields.io/github/stars/siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit?style=flat&color=f59e0b)](https://github.com/siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit/stargazers)

[简体中文](README.md) | **繁體中文** | [English](README_EN.md)

[企業對公採購](https://payforgpt.com/qiye-caigou) · [高校科研報銷](https://payforgpt.com/lab) · [開票說明](https://payforgpt.com/invoices)

</div>

---

## 為什麼大灣區港資／台資企業在中國大陸分公司報銷 AI 訂閱常被財務退件？

許多總部位於香港、澳門或台灣，並在深圳、廣州、上海、蘇州等地設有內地子公司（外商獨資 WFOE 或合資主體）的研發與營運團隊，若直接以境外信用卡刷卡訂閱 ChatGPT 或 Gemini，在內地分公司做帳與報銷時常遇四大關卡：

1. **區分所得稅憑證與增值稅抵扣憑證**　境外採購可按[《企業所得稅稅前扣除憑證管理辦法》第十一條](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5194804/content.html)留存境外發票或具有發票性質的收款憑證及相關稅費繳納憑證。僅憑海外收據無法直接抵扣內地增值稅進項稅。
2. **「三流合一」審計核查**：內地財務與會計師事務所審計時，重點查核**合同流（採購協議／驗收單）**、**資金流（公對公銀行轉帳／高校公務卡）**與**發票流（數電普票或 3% 專票）**三者主體及金額完全一致。
3. **跨境採購的稅務核對**　購買境外服務時，請財務依實際交易核實增值稅扣繳義務和對外支付備案要求，並備妥合同、付款紀錄和稅費憑證。
4. **嚴禁套開「辦公用品」紅線**：以不實貨物品名替票會觸發金稅四期品名比對預警，影響高新技術企業研發費用加計扣除及年度審計。

**報帳前先核對三份資料**　將採購合同的簽約主體、服務期和金額，與付款回單的收款方、發票的銷售方及價稅合計逐項核對，另附交付紀錄。

---

## 開源模板目錄（支援釘釘／飛書／企業微信／泛微／SAP 內地 OA）

| 序號 | 模板文件 | 適用場景與核心內容 |
| :---: | :--- | :--- |
| 01 | [templates/01-oa-reimbursement-memos.md](templates/01-oa-reimbursement-memos.md) | **6 套 OA 報銷附言與立項說明模板**：覆蓋研發、產品、市場、行政、高校課題組與管理層審批話術 |
| 02 | [templates/02-accounting-entries-and-tax-codes.md](templates/02-accounting-entries-and-tax-codes.md) | **內地會計分錄、合規稅收分類編碼與跨境稅負對比**：研發支出與管理費用區分、合法技術服務類目 vs 紅線類目 |
| 03 | [templates/03-university-grant-bid-and-acceptance.md](templates/03-university-grant-bid-and-acceptance.md) | **高校／科研課題與國企採購歸檔模板**：《三方比價與選型說明表》及《AI 技術服務項目驗收單》 |
| 04 | [templates/04-dev-team-5-20-50-budget-proposal.md](templates/04-dev-team-5-20-50-budget-proposal.md) | **5 / 20 / 50 人研發團隊年度預算與員工離職帳號回收 SOP**：ChatGPT Plus / 5x / 20x / Codex 與 Gemini 分層配比模型 |

> **國家自然科學基金項目**　[國科金發誠〔2026〕764 號文](https://www.nsfc.gov.cn/p1/2871/2874/2884/145959.html)自 **2027-01-01** 起施行。支出須有與項目相關的真實科研用途及合規票據。不得把訂閱虛列為辦公用品，不得列支論文潤色、編輯、翻譯或修改費用，也不得以預付或預存等方式變相轉移項目資金。

**年底關帳**　先核對財務截止日和席位需求，再書面確認含票報價與開票時間。按合同付款後，核驗發票並歸檔驗收紀錄。請為審批和轉帳預留時間。

| 研發團隊人數 | 基礎席位 | 進階席位 | 高階席位 |
| ---: | ---: | ---: | ---: |
| 5 | 3 | 2 | 0 |
| 20 | 12 | 6 | 2 |
| 50 | 30 | 15 | 5 |

---

## 本機命令列稅負試算工具（Python 3 · 零依賴）

直接於本機終端執行 [`scripts/vat_deduction_calc.py`](./scripts/vat_deduction_calc.py)，無須連網即可對比「海外美元無票直付（跨境代扣假設情境）」與「內地主體 3% 增值稅專票抵扣」的示例成本。請用 `--unit-cny` 輸入付款前書面確認的含票單價。跨境示例包含假設性附加費用，可能重複計入代扣稅額，不能據此認定實際稅負。

```bash
# 內地一般納稅人分公司（5 席 × 12 個月，3% 專票進項抵扣）
python3 scripts/vat_deduction_calc.py --seats 5 --months 12 --taxpayer general

# 內地高新技術企業（3% 專票 + 研發費用稅前加計扣除）
python3 scripts/vat_deduction_calc.py --seats 5 --months 12 --taxpayer hightech
```

---

## 5 款免費瀏覽器端 B2B 互動工具（免登入、純本機運算）

| 工具名稱 | 核心用途 | 直達連結 |
| :--- | :--- | :--- |
| **3% 專票抵扣試算器** | 依團隊人數與訂閱方案，即時測算內地一般納稅人不含稅實際採購成本 | [開啟試算器](https://payforgpt.com/qiye-caigou#procurement-calculator) |
| **跨境無票 vs 內地 3% 專票稅負對比計算器** | 量化比較海外直刷（含代扣情境）與內地 3% 專票在增值稅及所得稅下的綜合成本 | [開啟對比工具](https://payforgpt.com/tools/cross-border-tax-compare) |
| **三方比價表與項目驗收單一鍵生成器** | 線上填寫項目資訊，一鍵匯出可列印之比價表與項目驗收單 | [開啟生成器](https://payforgpt.com/tools/procurement-bid-acceptance-generator) |
| **報銷合規自檢與財務情況說明生成器** | 核對付款方式、發票抬頭與三流一致性，自動產出 OA 附件說明 | [開啟自檢工具](https://payforgpt.com/tools/invoice-reimbursement-check) |
| **科研／企業採購驗收單與合同草稿生成器** | 快速產生內地採購立項說明、服務協議草稿與結算證明 | [開啟文檔生成器](https://payforgpt.com/tools/procurement-docs-generator) |

> 若需查閱 **香港公司／澳門公司信用卡拒付、MPay、台灣統一編號 5% 營業稅與大灣區跨境報帳**，請同步參閱姐妹倉庫 [hk-macau-chatgpt-guide-2026](https://github.com/siuserxiaowei/hk-macau-chatgpt-guide-2026) 與 [香港及澳門公司採購 ChatGPT 與大灣區內地發票對接指南](https://payforgpt.com/zh-hant/region/hong-kong-macau-company-chatgpt-procurement-guide)。

---

## 🤝 Online Tools & Compliant Billing（線上工具與內地合規開票服務）

本開源模板庫由 **[PayForGPT](https://payforgpt.com/)** 持續維護，協助跨境企業內地分公司、國內企業財務及科研單位合規完成 AI 訂閱採購：

- **[PayForGPT 開票說明](https://payforgpt.com/invoices)（2026-12-19）**　國內數電普票票面稅率 1%，專票票面稅率 3%，含票實付金額另行報價（付款前書面確認抬頭、類目與開票時間）。開票與客服微信 **siuserxiaowei（小伟）**。付款前請確認對公轉帳或高校公務卡帳戶。站內個人私帳付款無法補開單位抬頭。
- **即時價格目錄**：個人／1–4 席／Gemini 方案即時報價請以 [即時價格頁](https://payforgpt.com/price) 與 [Gemini Pro / Ultra 專區](https://payforgpt.com/gemini-pro) 為準。

### 合規邊界與透明聲明

1. **獨立第三方定位**：PayForGPT 為獨立第三方數位訂閱與採購履約服務提供方，並非 OpenAI、Google 或 Anthropic 官方機構或授權代理。
2. **付款方式**　個人訂單依結帳頁顯示使用支付寶或人工轉帳。單位抬頭須事先向開票專線確認對公轉帳或高校公務卡帳戶。不支援微信支付或加密貨幣。
3. **發票與庫存邊界**：開具中國大陸正規數電增值稅普通發票或 **3% 增值稅專用發票**，嚴禁虛開不實品名；**目前暫無 Claude Pro 自動發貨庫存**（相關文章僅作合規報銷邊界科普）。
4. **退款政策邊界**：一般訂單適用**充值失敗全額退款**；Gemini 土耳其區訂閱適用**質保訂閱，非違規掉訂閱按剩餘天數按比例退款，封號不換**。詳細條款見 [退款政策](https://payforgpt.com/refund)。
5. **免責聲明**：本倉庫內容僅供財稅流程參考，不構成正式會計師、稅務師或法律意見，實際入帳與抵扣口徑請以貴公司財務及主管稅務機關核定為準。

---

## 關聯開源文檔矩陣

| 開源倉庫 | 核心定位 | 線上網頁版（GitHub Pages） |
| :--- | :--- | :--- |
| **[chatgpt-china-enterprise-reimbursement-kit](https://github.com/siuserxiaowei/chatgpt-china-enterprise-reimbursement-kit)**（本倉庫） | 內地 OA 報銷附言、會計分錄、高校比價驗收模板 + Python 3% 專票稅負試算 CLI | [開啟網頁版](https://siuserxiaowei.github.io/chatgpt-china-enterprise-reimbursement-kit/) |
| **[chatgpt-china-invoice-reimbursement-guide](https://github.com/siuserxiaowei/chatgpt-china-invoice-reimbursement-guide)** | 中國大陸企業與高校科研 ChatGPT & Gemini 採購報銷與合規開票全量自查手冊 | [開啟網頁版](https://siuserxiaowei.github.io/chatgpt-china-invoice-reimbursement-guide/) |
| **[hk-macau-chatgpt-guide-2026](https://github.com/siuserxiaowei/hk-macau-chatgpt-guide-2026)** | 2026 港澳台（香港・澳門・台灣 + 香港英文）ChatGPT & Gemini 付款與報帳實戰手冊 | [開啟網頁版](https://siuserxiaowei.github.io/hk-macau-chatgpt-guide-2026/) |
