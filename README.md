# ALPHA DESK · 投資研究與催化劑儀表板 (`avgemini/stock`)

純唯讀靜態投資研究工作台，整合 **SMMT** 與 **GME**（後續擴充 **SPCX**、**NVDA**）官方申報、臨床管線、OCC 期權鏈與催化劑時間軸。

- **架構**：`index.html`（純唯讀前端）＋ `data/research.json`（結構化研究資料）
- **版本控制**：語意化標籤（`v1.0.0` 起）＋ `CHANGELOG.md`
- **自動更新**：由 Gemini「已安排」每月自動查核 SEC EDGAR、ClinicalTrials.gov 與 OCC 並推送更新，附防幻覺白名單與鎖定欄位保護。
- **GitHub Pages**：推送至 `main` 後由 `.github/workflows/pages.yml` 自動部署。
