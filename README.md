# Project_Orchestrator — Cipher's 9-Month SDET Career Path

> **Status**: 🟢 Phase 1 (Survival & Reconnaissance) — In Progress  
> **Last Updated**: 2025-12-14  
> **Python Progress**: Mission 1-7 Complete ✅

---

## 🎭 Mission Statement

成為 **Agentic Workflow Architect**，透過 9 個月戰役從 QA 轉向 SDET，目標公司依優先級：

1. 🥇 **BotBonnie (S+)** — AI Chatbot 測試框架
2. 🥈 **IronYun (S)** — 硬派自動化技術
3. 🥉 **CyberLink (A)** — QA 邏輯基礎

**核心哲學**: "Smart Lazy" — 效率優先，自動化取代手動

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

## 🧱 Tech Stack & Architecture

- **角色定位**: 本倉庫是學習戰役的主控台與文檔中心，實作任務依 Phase 放在對應資料夾。
- **技術棧**: Python, Playwright, Requests, pytest, Git, GitHub Actions (Phase 2 之後)。
- **產出流向**:
	- 筆記與規則 → `00_Docs/`
	- 任務實作 → `01_Phase1_Survival/` 起，依 Phase 擴充
	- 成果展示 → `Portfolio/`
- **路線圖**: 詳見 `00_Docs/PROJECT_OVERVIEW.md`
- **AI 記憶與 TODO**: 詳見 `00_Docs/PROJECT_CONTEXT.md`

---

## 🟢 Phase 1：生存與偵查 (Month 1-3)

**目標**: CyberLink 等級的 QA 邏輯  
**心法**: "Think like a Tester"

### 技能樹

| 領域 | 內容 | 進度 |
|------|------|------|
| **邏輯** | STLC、Bug Report (Jira 格式) | 📝 進行中 |
| **工具** | Chrome DevTools (Network, Elements) | ⏳ 待開始 |
| **語言** | Python 基礎 | ✅ 完成 7/7 missions |

### ✅ Python Basics 完成清單

- [x] **mission_01.py** — Hello World (變數初始化)
- [x] **mission_02.py** — Input & f-string (互動程式)
- [x] **mission_03.py** — Exception Handling (錯誤處理)
- [x] **mission_04.py** — While Loop & If/Else (流程控制)
- [x] **mission_05.py** — List & For Loop (資料結構)
- [x] **mission_06.py** — HTTP Requests (網路請求)
- [x] **mission_07.py** — JSON Parsing & API (API 解析)

### 預期產出

- [ ] Bug Report (真實網站抓 Bug)
- [ ] Python「自動抽籤機」程式

---

## 🟡 Phase 2：自動化武裝 (Month 4-6)

**目標**: IronYun 等級的硬派技術  
**心法**: "Don't Repeat Yourself"

| 技能 | 內容 |
|------|------|
| 自動化 | Playwright (Python) |
| 系統 | Linux 基礎 (ls, cd, grep, tail) |
| 協作 | Git (add, commit, push) |

### 預期產出

- [ ] 自動登入腳本 (Playwright)
- [ ] GitHub 綠格子

---

## 🔴 Phase 3：指揮官覺醒 (Month 7-9)

**目標**: 拿下 BotBonnie S+ Offer  
**心法**: "Test the Brain"

| 技能 | 內容 |
|------|------|
| API | Python Requests |
| AI | LangChain 概念 |
| 整合 | CI/CD 概念 |

### 預期產出

- [ ] AI Chatbot 測試框架

---

## 🚀 快速開始

### 環境設定

```bash
# Clone 此儲存庫
git clone https://github.com/id1001624/Project_Orchestrator.git
cd Project_Orchestrator

# 建立虛擬環境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安裝依賴
pip install -r requirements.txt
```

### 執行 Python Missions

```bash
cd 01_Phase1_Survival/Python_Basics

# 執行任何 mission
python mission_01.py
python mission_02.py
# ... 依此類推
```

---

## 📝 筆記與文檔

- **PROJECT_CONTEXT.md** — AI 外掛記憶體，包含完整的協議與 9 個月地圖
- **Daily Logs** — 每日學習紀錄 (`00_Docs/YYYYMMDD_Log.md`)
- **Obsidian 連結** — 所有筆記使用 Obsidian 語法，支援雙向連結

---

## 📊 進度追蹤

### 當前進度

- **Phase**: 1 - 生存與偵查
- **Focus**: Python 基礎 ✅ 完成
- **Next**: Chrome DevTools、Bug Report、自動抽籤機

### 時間軸

```
2025-12
├── Week 1: Project Setup + Python Basics (mission 1-7) ✅
├── Week 2-3: Chrome DevTools + Bug Report
├── Week 4: Python 自動抽籤機
2026-01-03
├── Phase 2: Playwright + Linux + Git
2026-04-03
├── Phase 3: API Testing + LangChain + CI/CD
```

---

## 🛠️ 技術棧

| 工具 | 版本 | 用途 |
|------|------|------|
| Python | 3.8+ | 核心語言 |
| Requests | 2.28+ | HTTP 請求 |
| Playwright | (Phase 2) | 網頁自動化 |
| Git | Latest | 版本控制 |

---

## 📖 相關資源

- [PROJECT_CONTEXT.md](./00_Docs/PROJECT_CONTEXT.md) — 完整的學習協議
- [Daily Logs](./00_Docs/) — 日誌追蹤
- [GitHub Repo](https://github.com/id1001624/Project_Orchestrator) — 公開儲存庫

---

## 📜 License

MIT License — 詳見 [LICENSE](./LICENSE)

---

## 🤝 About

**Author**: Cipher  
**Goal**: Agentic Workflow Architect (QA → SDET)  
**Philosophy**: Smart Lazy — 效率優先，自動化取代手動

*Last Updated: 2025-12-14*
