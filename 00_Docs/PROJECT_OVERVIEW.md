# Project Cipher - QA to SDET Learning Roadmap

**學習者**: Cipher
**目標職位**: 初階 QA 自動化測試工程師
**目標薪資**: 月薪 4-5 萬（台灣）
**時間規劃**: 6 個月（2026年2月 - 2026年8月）
**最後更新**: 2026-02-11

---

## 專案概述

這是一份以「專案驅動學習」為核心的 QA 轉職計畫。不同於傳統的「先學理論再實作」，本計畫採用「邊做邊學」的方式，透過測試真實的網站與 AI 工具，逐步建立測試思維、自動化能力與作品集。

### 核心理念

- **實戰優先**: 從第一天就開始找 bug、寫 Bug Report
- **專案導向**: 每個階段都有明確的交付成果
- **可展示**: 所有專案都會推到 GitHub，可在面試中展示
- **循序漸進**: 從手動測試 → 自動化測試 → API 測試 → CI/CD

---

## Phase 1: Foundation - Bug Hunting & Manual Testing

**時間**: Week 1-4（2026年2月）
**核心技能**: Chrome DevTools, Bug Report, 測試思維

### 專案 1: AcademyBugs Complete Testing Report

**專案簡介**:

AcademyBugs 是一個故意埋了 25 個真實 bug 的電商練習網站。這個專案的目標是用「QA 的眼光」找出所有 bug，並為每個 bug 撰寫專業的 Bug Report。

**網站**: https://testdev.tools/academy-bugs/

**專案目標**:

- 找出至少 20 個 bug（目標 25 個全找到）
- 每個 bug 都寫一份 JIRA 格式的 Bug Report
- 學會使用 Chrome DevTools 抓取錯誤訊息、Network 請求、Console log
- 建立個人的 Bug Report 範本

**測試場景**:

1. **登入/註冊流程**: 測試帳號驗證、密碼規則、錯誤訊息
2. **商品瀏覽**: 測試商品列表、篩選、排序功能
3. **購物車**: 測試加入購物車、數量調整、價格計算
4. **結帳流程**: 測試表單驗證、折扣碼、付款流程
5. **UI/UX**: 測試按鈕位置、文字顯示、跨瀏覽器相容性

**交付成果**:

- GitHub Repo: `cipher-academybugs-testing`
- 20-25 份 Bug Report（使用 JIRA 格式）
- README 說明測試策略與發現的 bug 類型
- Bug Report 範本（可重複使用）

**使用工具**:

- Chrome DevTools（Elements, Console, Network）
- 截圖工具（Snipping Tool / Lightshot）
- Markdown（撰寫 Bug Report）

**學習重點**:

- 如何「系統性地」找 bug（不是亂點）
- 如何寫出「開發者看得懂」的 Bug Report
- 如何用 DevTools 定位問題
- 如何分類 bug（UI bug, 功能 bug, 邊界條件, 效能問題）

**倉庫內連結**:

- Bug Report 存放: `01_Phase1_Survival/Bug_Reports/`
- DevTools 筆記: `01_Phase1_Survival/Chrome_DevTools/`

---

## Phase 2: Automation - Playwright & E2E Testing

**時間**: Week 5-10（2026年3月）
**核心技能**: Playwright, Python, pytest, 自動化測試思維

### 專案 2: The Internet Automation Framework

**專案簡介**:

The Internet (herokuapp) 是全球 QA 最常用的測試練習網站，包含各種「難搞的測試場景」。這個專案的目標是用 Playwright 寫自動化測試，挑戰 10 個最有技術難度的場景。

**網站**: http://the-internet.herokuapp.com/

**專案目標**:

- 挑選 10 個測試場景，寫完整的自動化測試
- 用 pytest 組織測試結構
- 產生 Allure 測試報告
- 加入 GitHub Actions（CI/CD）

**測試場景**（由簡到難）:

1. **Basic Auth**: 測試 HTTP 基本驗證
2. **Checkboxes**: 測試 checkbox 勾選狀態
3. **Dropdown**: 測試下拉選單選擇
4. **Dynamic Loading**: 測試動態載入元素（需要等待）
5. **File Upload**: 測試檔案上傳功能
6. **Drag and Drop**: 測試拖拉功能
7. **Hovers**: 測試滑鼠懸停效果
8. **Infinite Scroll**: 測試無限滾動載入
9. **JavaScript Alerts**: 測試 alert/confirm/prompt 彈窗
10. **Broken Images**: 測試圖片載入與驗證

**交付成果**:

- GitHub Repo: `cipher-automation-framework`
- 10 個自動化測試腳本（Python + Playwright）
- pytest 測試架構（conftest.py, fixtures）
- Allure 測試報告（HTML 格式）
- GitHub Actions workflow（自動跑測試）
- README 說明如何執行測試

**學習重點**:

- Playwright 基本操作（定位元素、點擊、輸入）
- 如何處理「不穩定的元素」（動態載入、等待策略）
- Page Object Model 設計模式
- pytest fixtures 與 parametrize
- 如何產生漂亮的測試報告
- CI/CD 基本概念（GitHub Actions）

---

## Phase 3: Real-World - AI Tools Testing

**時間**: Week 11-14（2026年4月上旬）
**核心技能**: AI 系統測試思維, 探索式測試, 跨平台測試

### 專案 3: Perplexity AI Testing Project

**專案簡介**:

Perplexity AI 是一個 AI 搜尋引擎，結合了搜尋與生成式 AI。這個專案的目標是測試一個「真實的 AI 產品」，包含手動測試、自動化測試與 bug 報告。

**網站**: https://www.perplexity.ai/

**專案目標**:

- 找出 5-10 個真實的 bug 或改進建議
- 寫完整的測試計畫（Test Plan）
- 用 Playwright 寫 3-5 個自動化測試
- 測試跨平台一致性（Web vs Mobile Web）

**測試面向**:

### 1. 功能測試

- **搜尋功能**: 輸入 query → 驗證結果相關性
- **Citations**: 檢查引用來源是否正確、可點擊
- **模型切換**: 測試 Pro / Reasoning 模型的差異
- **圖片上傳**: 測試圖片解析功能
- **多輪對話**: 測試上下文理解

### 2. UI 測試

- **按鈕互動**: 檢查按鈕是否會重疊、錯位
- **下拉選單**: 測試模型選擇器
- **響應式設計**: 測試不同螢幕尺寸
- **Loading 狀態**: 測試載入動畫與錯誤處理

### 3. 邊界條件測試

- **空白搜尋**: 測試無輸入情況
- **超長 query**: 測試 1000+ 字元的輸入
- **特殊字元**: 測試 emoji、中文、日文、符號
- **網路中斷**: 測試離線情況的錯誤處理

### 4. 跨平台測試

- **瀏覽器**: Chrome, Firefox, Safari
- **裝置**: Desktop, Mobile Web
- **一致性**: 相同 query 在不同平台的結果是否一致

**交付成果**:

- GitHub Repo: `perplexity-ai-testing`
- Test Plan 文件（測試策略、範圍、風險）
- 5-10 份 Bug Report 或改進建議
- 3-5 個自動化測試腳本（搜尋流程、UI 互動）
- 測試報告（Test Report）
- Demo 影片（3-5 分鐘，展示測試過程）

**學習重點**:

- 如何測試「AI 系統」（輸出不確定性、如何驗證正確性）
- 探索式測試方法
- 如何寫「產品改進建議」而不只是 bug
- 如何測試「搜尋引擎」的相關性
- 如何展示測試成果（影片 demo）

---

## Phase 4: API & CI/CD

**時間**: Week 15-20（2026年4月下旬-5月）
**核心技能**: API 測試, Python Requests, CI/CD, pytest

### 專案 4: API Testing Framework

**專案簡介**:

使用公開 API（例如 JSONPlaceholder 或 ReqRes）建立完整的 API 測試框架，包含 GET/POST/PUT/DELETE 測試、資料驗證與 CI/CD 整合。

**測試 API**:

- https://jsonplaceholder.typicode.com/
- https://reqres.in/

**專案目標**:

- 測試所有 HTTP methods（GET, POST, PUT, PATCH, DELETE）
- 驗證 status code, response body, headers
- 測試錯誤處理（401, 404, 500）
- 整合 CI/CD（每次 push 自動跑測試）

**測試場景**:

1. **GET**: 取得資源列表、單一資源
2. **POST**: 建立新資源、驗證回傳資料
3. **PUT**: 更新完整資源
4. **PATCH**: 部分更新資源
5. **DELETE**: 刪除資源、驗證刪除後狀態
6. **驗證**: JSON schema 驗證、資料型別檢查
7. **錯誤處理**: 測試無效 ID、缺少欄位、權限錯誤

**交付成果**:

- GitHub Repo: `cipher-api-testing`
- API 測試套件（Python + Requests + pytest）
- JSON schema 驗證
- 測試報告（Allure）
- GitHub Actions workflow
- README 說明 API 測試策略

**技術架構**:

```python
def test_get_all_users():
   response = requests.get(f"{BASE_URL}/users")
   assert response.status_code == 200
   assert isinstance(response.json(), list)

def test_create_user():
   payload = {"name": "Cipher", "job": "QA"}
   response = requests.post(f"{BASE_URL}/users", json=payload)
   assert response.status_code == 201
   assert response.json()["name"] == "Cipher"
```

**學習重點**:

- Python Requests 套件使用
- API 測試策略（CRUD 完整測試）
- JSON 處理與驗證
- pytest parametrize（資料驅動測試）
- CI/CD 完整流程

---

## Phase 5: Portfolio & Job Hunting

**時間**: Week 21-24（2026年6月-7月）
**核心技能**: 作品集整理, 履歷撰寫, 面試準備

### 目標: 完整的 GitHub Portfolio

**整理內容**:

### 1. GitHub Profile 優化

- README.md: 自我介紹、技能清單、專案連結
- Pinned Repositories: 精選 4-6 個最好的專案
- Consistent Commit History: 展現持續學習

### 2. 專案 README 統一格式

每個專案都要有完整的 README，包含：

- 專案簡介（1-2 句話）
- 測試目標
- 技術架構
- 如何執行測試
- 測試報告連結
- 螢幕截圖或 Demo 影片

### 3. 履歷撰寫

**技能清單**:

- Programming: Python
- Testing Tools: Playwright, Selenium, Postman
- Testing Types: Functional, Regression, E2E, API
- Tools: Git, GitHub Actions, pytest, Allure
- Methodologies: Agile, Bug Tracking

**專案經歷**（寫在履歷上）:

- AcademyBugs Testing Project（找出 25 個 bug）
- The Internet Automation Framework（10 個自動化測試場景）
- Perplexity AI Testing（AI 工具測試）
- API Testing Framework（完整 API 測試套件）

### 4. 面試準備

**技術問題準備**:

- 什麼是 regression testing?
- 你如何處理 flaky tests?
- 解釋 Page Object Model
- API 測試 vs UI 測試的差異
- 如何設計測試用例?

**行為問題準備**:

- 為什麼想當 QA?
- 遇到開發者不認同

---

## 連結與配置

- AI 外掛記憶體: `00_Docs/PROJECT_CONTEXT.md`
- 專案說明: `README.md`
