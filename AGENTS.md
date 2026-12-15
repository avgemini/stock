# AGENTS.md — ALPHA DESK 投資研究與催化劑儀表板 (`stock`)

> 本倉庫已納入 **AI 公司總部 (`ai-company-hq`)** 統籌治理（分級：`active`｜無損納管）。

## 1. 項目概況與共存聲明
- **架構**：`index.html`（純唯讀靜態前端）＋ `data/research.json`（結構化研究資料）＋ `scripts/monthly_sync_gatekeeper.py`（SEC EDGAR / ClinicalTrials.gov / OCC 一級官方數據白名單同步腳本）＋ `.github/workflows/pages.yml`（GitHub Pages 部署）。
- **月度自動同步共存原則**：本倉既有的「每月自動查核並推送 `data/research.json`」流程照常運作，總部任何納管或巡檢工作**嚴禁干擾或中斷既有月度排程**。

## 2. 配額精算·二順位部門分工
- **核心大腦（Gemini #1 → MiniMax #2）**：一級數據解析邏輯、新標的（如 SPCX / NVDA）資料契約設計、防幻覺驗證規則強化 → `gemini-4-neon (medium/high)`。
- **非核心外判（MiniMax #1 → Gemini 輕量 #2）**：靜態儀表板 UI 樣板調整、`is_whitelisted()` 與 JSON Schema 單元測試補齊、文檔與 `CHANGELOG.md` 維護 → `MiniMax-M3.1-Flash`（5h 重置池）。
- **高階決策顧問（僅 L4 高危變更）**：涉及白名單放寬或自動推送機制變更時，由 `claude-opus-5-5`（`<20%` 由 `gemini-4-carbon` 替補）出具 ≤500 字審批建議。
- **獨立異構質檢（④ 質檢部）**：Gemini 寫核心由 `MiniMax-M4` 審查，MiniMax 外判改動由 `gemini-4-hydrogen`（高危升 `carbon`）審查。

## 3. 協作與發布紅線
1. 所有功能與測試變更須在獨立分支或 Stably Orca `git worktree` 進行，**嚴禁人工代理直接推送 `main`**。
2. 任何涉及 `data/research.json` 或 `scripts/monthly_sync_gatekeeper.py` 的修改，必須強制遵守 `.agents/rules/primary-source-anti-hallucination.md`。
