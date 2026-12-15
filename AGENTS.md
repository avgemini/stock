# AGENTS.md — ALPHA DESK 投資研究與催化劑儀表板 (`stock`)

> 本倉庫納入 **AI 公司總部 (`avgemini/ai-company-hq`)** 統籌治理（分級：`active`｜無損納管）。

## 1. 項目概況與月度同步共存聲明
- **架構**：`index.html`（純唯讀靜態前端）＋ `data/research.json`（結構化研究資料）＋ `scripts/monthly_sync_gatekeeper.py`（SEC EDGAR / ClinicalTrials.gov / OCC 一級官方數據白名單同步腳本）＋ GitHub Pages (`pages.yml`)。
- **共存鐵律**：本倉既有的每月自動同步流程照常運行，任何開發或測試工作**嚴禁干擾或中斷既有月度排程**。

## 2. 配額精算·二順位分工
- **核心大腦（Antigravity 原生 Gemini）**：一級數據解析邏輯、新標的（如 SPCX / NVDA）資料契約設計與防幻覺閘道強化。
- **非核心外判（MiniMax 5h 池 `scripts/minimax.py offload`）**：`is_whitelisted()` 與 JSON Schema 單元測試補齊、靜態前端樣板調整與文檔維護。
- **獨立異構質檢**：PR 開立後由 `.github/workflows/minimax-qa.yml` 自動呼叫 `MiniMax-M4` 對照 `.agents/rules/` 審查留言。

## 3. 發布紅線
1. 一律於獨立分支修改並開立 PR 交由董事長合併，**嚴禁人工代理直接推送 `main`**。
2. 任何涉及 `data/research.json` 或 `scripts/monthly_sync_gatekeeper.py` 的修改，必須遵守 `.agents/rules/primary-source-anti-hallucination.md`。
