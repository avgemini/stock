---
trigger: always_on
description: ALPHA DESK 一級官方數據白名單防幻覺、純唯讀前端與月度同步共存鐵律
---

# 一級數據防幻覺與同步安全規則 (Primary-Source Anti-Hallucination Rules)

本規則萃取自 `scripts/monthly_sync_gatekeeper.py` 與 `README.md`，任何 AI 代理修改本倉庫時必須強制遵守：

1. **一級官方來源白名單鐵律**：
   - 所有寫入 `data/research.json` 的申報文件、臨床試驗進度與期權鏈數據，其來源 URL 必須通過 `WHITELIST_DOMAINS` 驗證：
     `sec.gov`、`clinicaltrials.gov`、`fda.gov`、`smmttx.com`、`investor.gamestop.com`、`marketdata.theocc.com`、`theocc.com`、`businesswire.com`。
   - **嚴禁憑模型記憶捏造數據、猜測申報日期或引用未經驗證的二手媒體報導**。
   - 若因新增標的（如 `SPCX`、`NVDA`）需要擴充白名單網域，必須於 PR 明確列出官方 IR 網域並由董事長拍板核准。
2. **純唯讀前端與零金鑰暴露紅線**：
   - `index.html` 維持純唯讀靜態前端，**嚴禁在前端或版本庫中硬編碼任何 API Key 或 GitHub Token**。
3. **鎖定欄位與既有月度同步保護**：
   - 修改 `scripts/monthly_sync_gatekeeper.py` 或 `data/research.json` 結構時，不得破壞既有鎖定欄位保護與相容性。
   - 總部巡檢與測試補齊一律透過獨立分支開 PR，**嚴禁直接寫入 `main`** 以免與既有的月度自動同步產生衝突。
4. **Git SHA-256 倉庫格式鐵律**：
   - 本倉使用 SHA-256 Git 物件格式；所有 `.github/workflows/*.yml` 必須使用原生 `git clone` 檢出，禁止使用不支援 SHA-256 PR 合併參照的 `actions/checkout@v4`。
