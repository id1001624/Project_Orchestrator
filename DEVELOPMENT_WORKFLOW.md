# Project_Orchestrator 開發工作流規則

> [!important]
> 所有 Cipher 的學習與專案開發工作都應該在此倉庫進行。不應再向 DigitalGarden 主倉庫推送此項目的內容。

---

## 📋 倉庫結構與分工

### DigitalGarden（主倉庫）
- **用途**: 知識筆記、AI 工具資源、通用文檔
- **不包含**: Project_Orchestrator 的任何檔案
- **規則**: `.gitignore` 已設定 `/Project_Orchestrator`，防止誤加

### Project_Orchestrator（此倉庫）
- **用途**: Cipher 的 9 個月學習戰役、代碼、進度記錄
- **範疇**:
  - Phase 1-3 的課程與任務  
  - Python/Playwright 練習代碼
  - 日誌與進度追蹤
  - QA/SDET 相關實戰項目

---

## ✅ 正確的開發流程

### 日常開發步驟

```bash
# 1. 進入子倉庫
cd Project_Orchestrator

# 2. 建立或修改檔案
# 例如：更新進度、新增代碼、撰寫筆記

# 3. Stage 與 Commit（遵循 GitRules 規範）
git add <file>
git commit -m "feat: 新功能或任務"

# 4. 推送到這個倉庫的遠端
git push origin main
```

### 禁止操作

❌ **不要** 進入主倉庫根目錄，執行 `git add -A` 或 `git add Project_Orchestrator/`  
❌ **不要** 在主倉庫中 commit Project_Orchestrator 的檔案  
❌ **不要** 把工作跨越兩個倉庫

---

## 📝 Commit 訊息規範

同樣遵循 [DigitalGarden 的 GitRules](https://github.com/id1001624/DigitalGarden/blob/updated-ui/.github/prompts/GitRules.prompt.md)：

### 基本格式
```
<type>(<scope>): <subject>

<body>（可選）
```

### Type 前綴
| Type | 使用情況 | 例子 |
|------|---------|-----|
| `feat` | 新功能 / 新任務 | `feat(python): 完成 mission_06` |
| `fix` | 修復 bug | `fix(test): 修復斷言失效問題` |
| `docs` | 文檔與進度 | `docs: 更新 20260210_Log.md` |
| `refactor` | 代碼重構 | `refactor(project): 重組資料夾結構` |
| `test` | 測試代碼 | `test(playwright): 新增登入流程測試` |
| `chore` | 維護與配置 | `chore: 更新依賴版本` |

### 範例
```bash
# 好的 commit
git commit -m "feat(python): 完成自動抽籤機功能

- 支援 CSV 檔案匯入
- 實現 random.shuffle 演算法
- 提供命令列界面"

# 不好的 commit
git commit -m "Update files"  # ❌ 無前綴、訊息不清楚
```

---

## 📁 資料夾規範

```
Project_Orchestrator/
├── 00_Docs/                 # 文檔與進度日誌
│   ├── PROJECT_CONTEXT.md   # 協議與地圖
│   ├── PROJECT_OVERVIEW.md  # 專案總覽
│   ├── YYYYMMDD_Log.md      # 日誌（按日期建立）
│   └── GAMIFIED_LEARNING_PROTOCOL.md  # 遊戲化學習協議
│
├── 01_Phase1_Survival/      
│   ├── Python_Basics/       # Python 練習代碼（mission_01.py 等）
│   ├── Chrome_DevTools/     # 工具筆記與截圖
│   └── Bug_Reports/         # 真實 Bug Report 範例
│
├── 02_Phase2_Automation/    # Playwright / Git / Linux（未來）
├── 03_Phase3_Agent/         # API / LangChain / CI/CD（未來）
│
├── Portfolio/               # 面試成果展示
├── .gitignore               # 倉庫忽略規則
├── LICENSE                  # 開源協議
├── README.md                # 倉庫說明
└── requirements.txt         # Python 依賴
```

---

## 🔄 GitHub 推送檢查清單

推送前確認：

- [ ] 確認在 `Project_Orchestrator` 目錄（而非父級 DigitalGarden）
- [ ] 執行 `git remote -v` 確認遠端是 `https://github.com/id1001624/Project_Orchestrator.git`
- [ ] `git status` 無意外的 DigitalGarden 檔案
- [ ] Commit 訊息遵循規範（type 前綴、繁體中文、50 字以內）
- [ ] 執行 `git push origin main` 才推送到此倉庫

---

## 🚫 常見錯誤與修正

### 錯誤 1：誤推到 DigitalGarden
```bash
# 如果執行在主倉庫根目錄
git add Project_Orchestrator/  # ❌
git commit -m "update"         # ❌
git push                       # ❌ 推到 DigitalGarden

# 修正：
cd Project_Orchestrator
git add <file>
git commit -m "feat: ..."
git push  # 這次是推到 Project_Orchestrator
```

### 錯誤 2：忘記進入子倉庫
```bash
# ❌ 在 DigitalGarden 根目錄
git log Project_Orchestrator/  # 看不到子倉庫的 commit

# ✅ 正確
cd Project_Orchestrator
git log  # 看到此倉庫的 commit
```

### 錯誤 3：分支混亂
```bash
# 確認當前分支與遠端
git branch -a
git remote -v

# Project_Orchestrator 應該是 main
# 遠端應該是 https://github.com/id1001624/Project_Orchestrator.git
```

---

## 📚 相關資源

- [DigitalGarden GitRules](https://github.com/id1001624/DigitalGarden/blob/updated-ui/.github/prompts/GitRules.prompt.md)
- [DigitalGarden SubmoduleRules](https://github.com/id1001624/DigitalGarden/blob/updated-ui/.github/prompts/SubmoduleRules.instructions.md)
- [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md) — 9 個月學習地圖

---

## ⚡ 快速指令速查

```bash
# 進入子倉庫
cd Project_Orchestrator

# 查看狀態
git status
git remote -v

# 新增與提交
git add <file>
git commit -m "type(scope): subject"

# 推送
git push origin main

# 查看日誌
git log --oneline -10
git log --oneline -5 --all  # 包括所有分支

# 返回主倉庫
cd ..
```

