# 無損納管體檢報告：`stock` (ALPHA DESK)

- **總部項目 ID**：`stock`
- **納管分級**：`ACTIVE`（活躍開發）
- **偵測技術棧**：`python`, `web-static`（唯讀靜態儀表板 + SEC/ClinicalTrials/OCC 同步腳本 + GitHub Pages）
- **檔案規模**：6 檔
- **敏感憑證防洩密掃描**：**PASS ✅**（0 處明文金鑰或敏感檔案）
- **既有業務代碼改動行數**：**0 行**（嚴守無損納管鐵律）

## 本次無損納管注入清單
1. `.gitignore`：補齊缺失的基礎忽略清單（防範本機測試同步腳本時誤提交 `.env` 或 `__pycache__/`）。
2. `AGENTS.md`：總部配額精算二順位分工與既有月度自動同步共存聲明。
3. `.agents/rules/primary-source-anti-hallucination.md`：萃取自 `scripts/monthly_sync_gatekeeper.py` 的一級官方數據白名單與純唯讀前端防錯規則。
4. `orca.yaml`：Stably Orca 隔離 `git worktree` 配置。

## 後續建議（交由 MiniMax 5h 池獨立開 PR 補齊）
- 為 `scripts/monthly_sync_gatekeeper.py` 補齊 `is_whitelisted()` 邊界單元測試與 `data/research.json` Schema 完整性檢驗（透過獨立 PR 提交，不干擾月度排程）。
