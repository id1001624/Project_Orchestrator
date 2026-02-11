# Project Orchestrator — Nyver 的 QA 學習專案

> **學習期間**: 2026年2月 - 2026年8月  
> **目標職位**: 初階 QA 自動化測試工程師  
> **當前階段**: Phase 1 - Bug Hunting & Manual Testing  
> **Last Updated**: 2026-02-11

---

## 關於我（Nyver）

我叫 Nyver，目前是台北商業大學資訊管理科系的學生，QA 是我第一個想認真嘗試的職涯方向。

**為什麼選擇 QA？**  
因為我發現自己擅長「找出問題」和「系統性思考」，加上 AI 工具的出現，讓我有機會透過實際專案來建立自己的測試能力。我相信「做中學」比單純上課更有效，所以選擇用專案方式來驗證自己是否真的適合這條路。

**這個 repo 在做什麼？**  
這個 Project_Orchestrator 是我在 2026/02–2026/08 期間，學習 QA / 自動化測試的「學習總控台」與作品集核心。整個專案會以 5 個階段進行，從手動測試開始，慢慢走到自動化測試、API 測試、CI/CD，最後整理成可以給面試官看的作品。

> **專案狀態**: 目前還在進行中，很多內容會在學習的過程中慢慢補上。

---

## 學習階段規劃（2026/02–2026/08）

### Phase 1 – 手動測試與 Bug Report（Week 1-4）

**目標**: 學會基本的手動測試思維，以及寫出清楚的 Bug Report。

**實作內容**:
- 到 AcademyBugs 練習網站上，到處點、試不同操作，練習把看到的 bug 記錄下來
- 撰寫清楚的 Bug Report，並建立自己的 Bug Report 範本
- 使用 Chrome DevTools 紀錄錯誤、Network、Console 等資訊

**預期產出**: 
- 20-25 份完整 Bug Report
- Bug Report 範本（可重複使用）
- Chrome DevTools 學習筆記

**對應資料夾**: `01_Phase1_Survival/`
- Bug Report 範本與實際案例
- Chrome DevTools 使用筆記

---

### Phase 2 – UI 自動化與 E2E 測試（Week 5-10）

**目標**: 開始接觸自動化測試工具，練習寫簡單的 UI / E2E 測試。

**實作內容**:
- 使用 Playwright + Python + pytest 對練習網站進行自動化測試
- 在這一階段會開始接觸比較麻煩的畫面行為，例如會慢慢出現的元素、需要等待的畫面等等，順便學習一些基礎的測試程式結構（例如 Page Object Model）
- 產生測試報告，並嘗試接 GitHub Actions 做簡單 CI

**預期產出**: 
- 10 個自動化測試腳本
- pytest 測試框架
- 測試報告與 CI/CD workflow

**對應資料夾**: `02_Phase2_Automation/`
- Playwright 自動化腳本
- pytest 測試結構與設定
- 測試報告與 CI 設定檔

---

### Phase 3 – AI 產品測試（Week 11-14）

**目標**: 用一個真實的 AI 產品來練習功能測試、探索式測試與改進建議。

**實作內容**:
- 以 Perplexity AI 為測試對象，設計測試計畫與測試報告
- 把自己當成一般使用者去實際操作 Perplexity AI，觀察使用過程中的問題和感受，然後寫成 bug 或改進建議
- 視情況加入部分自動化測試腳本

**預期產出**: 
- Test Plan、Test Report
- 5-10 份 Bug / 改進建議紀錄
- 3-5 個自動化測試腳本（可能）

**對應資料夾**: `03_Phase3_AI_Testing/`

---

### Phase 4 – API 測試與 CI/CD（Week 15-20）

**目標**: 學會如何測試 API，並用簡單的自動化流程執行測試。

**實作內容**:
- 使用公開 API（例如 JSONPlaceholder、ReqRes）練習 GET / POST / PUT / DELETE 測試
- 這一階段主要是在練習「不用開網頁，只用程式去跟伺服器對話」，確認資料有沒有正確回來
- 使用 Python Requests + pytest 建立 API 測試套件與 JSON 驗證
- 簡單說就是用 Python 寫小程式，幫忙自動檢查 API 的回應內容，並整合 GitHub Actions 自動執行

**預期產出**: 
- API 測試腳本（Requests + pytest）
- JSON 驗證邏輯
- G技能與工具（預計 / 正在學）

這個專案會慢慢使用到、或正在學習的工具與技術：

### 目前已使用
- **Python 3.8+** — 核心程式語言
- **Git / GitHub** — 版本控制與作品集管理
- **Chrome DevTools** — 瀏覽器開發者工具
- **Markdown** — 文件撰寫與筆記

### 預計學習
- **Playwright** — UI 自動化測試（Phase 2）
- **pytest** — Python 測試框架（Phase 2）
- **Allure** — 測試報告產生（Phase 2）
- **GitHub Actions** — CI/CD 自動化（Phase 2）
- **Python Requests** — API 測試（Phase 4）

> **備註**: 這一區會在學習過程中更新，當某個工具真的有實作成果時，會加上對應的連結。

---

## 學習進度追蹤

| 階段 | 狀態 | 完成時間 |
|------|------|---------|
| Python 基礎 | ✅ 完成 | 2025-12-14 |
| Phase 1 | 🔄 進行中 | 預計 2026-03 |
| Phase 2 | ⏳ 規劃中 | 預計 2026-04 |
| Phase 3 | ⏳ 規劃中 | 預計 2026-05 |
| Phase 4 | ⏳ 規劃中 | 預計 2026-06 |
| Phase 5 | ⏳ 規劃中 | 預計 2026-07 |

---

## 給未來面試官 / 讀者的導航

> **狀態**: 目前這個專案還在起步階段，下面是未來預計會提供的導覽方式。

想快速找到特定內容？可以這樣看：

- **手動測試與 Bug Report 範例** → `01_Phase1_Survival/`
- **UI 自動化 / Playwright 測試腳本** → `02_Phase2_Automation/`
- **AI 產品（Perplexity AI）的測試計畫與改進建議** → `03_Phase3_AI_Testing/`
- **API 測試與 CI/CD 設定** → `04_Phase4_API/`
- **整體成果與履歷相關內容** → `05_Phase5_Portfolio/`

目前這些內容多半還在規劃和學習中，完成後會在這裡加上更多具體連結與說明。

---

## 專案資料夾結構

```
Project_Orchestrator/
├── 00_Docs/                      # 學習文檔、進度日誌、學習規劃
│   ├── Log/                     # 每日學習日誌
│   ├── PROJECT_CONTEXT.md       # 當前進度與 TODO
│   └── PROJECT_OVERVIEW.md      # 完整學習路線圖
├── 01_Phase1_Survival/           # Phase 1: 手動測試與 Bug Report
│   ├── Python_Basics/           # Python 基礎練習（已完成）
│   ├── Chrome_DevTools/         # DevTools 學習筆記（規劃中）
│   └── Bug_Reports/             # Bug Report 練習（規劃中）
├── 02_Phase2_Automation/         # Phase 2: Playwright 自動化（規劃中）
├── 03_Phase3_AI_Testing/         # Phase 3: AI 產品測試（規劃中）
├── 04_Phase4_API/                # Phase 4: API 測試與 CI/CD（規劃中）
└── 05_Phase5_Portfolio/          # Phase 5: 作品集整理（規劃中）
```
---

## 🎯 為什麼選擇 QA？

我發現自己擅長「找出問題」和「系統性思考」，而 QA 正是需要這些特質的工作。透過這個專案，我不只是在學技術，更是在驗證自己是否真的適合這條路。

我相信好的 QA 不只是會用工具的人，更要能夠：
- 站在使用者角度思考
- 系統性地設計測試策略
- 清楚溝通問題與影響範圍
- 持續學習新的測試方法與工具

這些能力，我正透過每一個 Phase 的實作專案逐步建立。

---

## 📖 如何使用這個 Repo

如果你想參考我的學習路線或範例：

1. **查看學習路線圖**: [00_Docs/PROJECT_OVERVIEW.md](00_Docs/PROJECT_OVERVIEW.md)
2. **追蹤當前進度**: [00_Docs/PROJECT_CONTEXT.md](00_Docs/PROJECT_CONTEXT.md)
3. **參考每日學習紀錄**: [00_Docs/Log/](00_Docs/Log/)
4. **Python 基礎練習**: [01_Phase1_Survival/Python_Basics/](01_Phase1_Survival/Python_Basics/)

---

## 📬 聯絡方式

如果你對我的學習歷程有興趣，或有任何建議，歡迎透過 GitHub Issues 與我交流。

---聯絡方式

如果你對我的學習歷程有興趣，或有任何建議，歡迎透過 GitHub Issues 與我交流。

---

## License

MIT License — 詳見 [LICENSE](./LICENSE)

---

**Last Updated**: 2026-02-11