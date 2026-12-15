# 無損納管體檢報告：`stock` (ALPHA DESK)

- **總部項目 ID**：`stock`
- **納管分級**：`ACTIVE`
- **偵測技術棧**：`python`, `web-static`, `github-pages`
- **敏感憑證防洩密掃描**：**PASS ✅**（0 處明文金鑰或敏感檔案）
- **既有業務代碼改動行數**：**0 行**（嚴守無損納管鐵律，不干擾既有月度同步）

## 本次無損納管新增檔案
1. `.gitignore`：防範本機測試同步腳本時誤提交 `.env` 或 `__pycache__/`。
2. `AGENTS.md`：總部配額精算二順位分工與月度同步共存聲明。
3. `.agents/rules/primary-source-anti-hallucination.md`：一級官方數據白名單（SEC / ClinicalTrials / FDA / OCC）與純唯讀前端防錯規則。
4. `.github/workflows/minimax-qa.yml`：每次開立或更新 PR 時自動由 `MiniMax-M4` 對照本倉規則審碼並留言（未設 `MINIMAX_API_KEY` Secret 時自動安全略過）。
