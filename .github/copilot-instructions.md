# Copilot Instructions for Project_Orchestrator

> [!important]
> 每次新對話先讀 `00_Docs/PROJECT_CONTEXT.md`（AI 外掛記憶體）。

## 🎯 專案定位
- Nyver 的 QA → SDET 學習倉庫，核心哲學是 "Smart Lazy"（效率優先、自動化取代手動）。
- 主要素材集中在 `00_Docs/`，實作任務在 `01_Phase1_Survival/`。

## 🧭 必要閱讀規則
- 規劃任務/里程碑/排程：讀 `00_Docs/PROJECT_OVERVIEW.md`。
- 今日進度與 TODO：讀 `00_Docs/PROJECT_CONTEXT.md`。

## 🛠️ 工作流程與倉庫邊界
- 所有工作只在 `Project_Orchestrator` 倉庫內進行，不推到 DigitalGarden 主倉庫。
- 禁止在主倉庫根目錄執行 `git add -A` 或 `git add Project_Orchestrator/`。
- Commit 訊息規範遵循 `.github/prompts/GitRules.prompt.md`。

## 📂 內容與範例位置
- Python 練習在 `01_Phase1_Survival/Python_Basics/`，例如 `mission_01.py`～`mission_05.py`。
- 每日進度日誌放在 `00_Docs/Log/YYYYMMDD_Log.md`。
- Bug Report 與 DevTools 筆記分別在 `01_Phase1_Survival/Bug_Reports/`、`01_Phase1_Survival/Chrome_DevTools/`。

## 📝 Log 建立規則
- 新增日誌後，更新 `00_Docs/PROJECT_CONTEXT.md` 的「今日日誌」連結。
- 日誌需使用 Obsidian 語法（參考 `.github/prompts/NotesRules.instructions.md`）。

## 📄 README.md 更新規則
- README.md 是面試用作品集，每完成一個階段性成果需同步更新「學習進度」表格。
- 新增專案或技術時，更新「使用的工具與技術」段落。
- 保持語氣真誠但專業，避免過度謙虛的描述。

## ✍️ 語言與筆記格式
- 一律使用繁體中文，技術術語保持英文。
- 產出筆記需遵循 `.github/prompts/NotesRules.instructions.md`（Obsidian 格式、callout）。

## 🧩 工具偏好與技術選擇
- 自動化優先使用 Playwright (Python)；API 測試用 Requests。

## ⚙️ 配置檔案原則
- 僅建立必要設定，Phase 1 不需要 `build/`, `dist/`, `wheels/`, CI/CD, Docker。
- 不主動新增 `setup.py`, `pyproject.toml`, `Makefile`；除非任務明確需要。

## 🚫 避免事項
- 不給空泛建議（例如「寫測試」「處理錯誤」），必須對應本專案具體任務。
- 不使用簡體中文。

---

## 📂 資料夾結構

```
Project_Orchestrator/
├── 00_Docs/                      # 學習文檔與進度追蹤
│   ├── PROJECT_CONTEXT.md        # ⭐ AI 外掛記憶體（協議 + 地圖）
│   └── YYYYMMDD_Log.md          # 日誌追蹤
├── 01_Phase1_Survival/           # Phase 1：生存與偵查 (Month 1-3)
│   ├── Python_Basics/           # ✅ mission_01.py ~ mission_07.py
│   ├── Chrome_DevTools/         # DevTools 筆記區
│   └── Bug_Reports/             # Bug Report 練習區
├── 02_Phase2_Automation/         # Phase 2：自動化武裝 (Month 4-6)
├── 03_Phase3_Agent/             # Phase 3：指揮官覺醒 (Month 7-9)
└── Portfolio/                   # 成果展示（面試用）
```

---
