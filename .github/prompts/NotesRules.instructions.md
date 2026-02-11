---
applyTo: 'always'
---

# Obsidian 筆記撰寫規範

產出的筆記必須遵循以下格式，確保在 Obsidian 中美觀且可互相關聯。

---

## 📐 基本結構

每份筆記應包含以下區塊：

```markdown
---
tags:
  - phase1
  - python
aliases:
  - 別名
---

# [主題名稱]

(一句話說明這份筆記的用途)

> [!summary] 本章重點
> - 重點一
> - 重點二
> - 重點三

---

## 內容區塊

(正文內容)

---

> [!link] 關聯筆記
> - [[相關筆記A]]
> - [[相關筆記B]]

^uniqueBlockId
tags:
  - phase1
  - python
aliases:
  - 別名
---

# [主題名稱]

(一句話說明這份筆記的用途)

> [!summary] 本章重點
> - 重點一
> - 重點二
> - 重點三

---

## 內容區塊

(正文內容)

---

> [!link] 關聯筆記
> - [[相關筆記A]]
> - [[相關筆記B]]

^uniqueBlockId
```
---

## 🎨 Callout 完整類型表

### 資訊類
| Callout | 別名 | 用途 |
|---------|------|------|
| `> [!note]` | - | 一般備註 |
| `> [!info]` | - | 補充資訊 |
| `> [!abstract]` | `summary`, `tldr` | 摘要、概述 |
| `> [!todo]` | - | 待辦事項 |

### 提示類
| Callout | 別名 | 用途 |
|---------|------|------|
| `> [!tip]` | `hint`, `important` | 實用技巧 |
| `> [!success]` | `check`, `done` | 完成、正確做法 |
| `> [!question]` | `help`, `faq` | 問題、FAQ |
| `> [!quote]` | `cite` | 引用、模型框架 |

### 警告類
| Callout | 別名 | 用途 |
|---------|------|------|
| `> [!warning]` | `caution`, `attention` | 注意事項 |
| `> [!failure]` | `fail`, `missing` | 錯誤示範 |
| `> [!danger]` | `error` | 危險操作 |
| `> [!bug]` | - | Bug、已知問題 |

### 範例類
| Callout | 用途 |
|---------|------|
| `> [!example]` | 程式碼範例 |
| `> [!link]` | 關聯筆記導航 (自訂) |

### 進階用法

```markdown
> [!tip]+ 可展開的 Callout (預設展開)
> 內容

> [!warning]- 可折疊的 Callout (預設收起)
> 內容

> [!question] 嵌套 Callout
> > [!success] 內層 Callout
> > 支援多層嵌套
```

---

## 🔗 連結語法大全

### 基本連結
```markdown
[[筆記名稱]]                    # 基本連結
[[筆記名稱|顯示文字]]           # 別名連結
[[筆記名稱#標題]]               # 連結到標題
[[筆記名稱#^blockId]]           # 連結到區塊
```

### 進階連結
```markdown
[[#本筆記標題]]                 # 同筆記內標題跳轉
[[##搜尋標題]]                  # 全庫搜尋標題
![[嵌入筆記]]                   # 嵌入整份筆記
![[筆記#標題]]                  # 嵌入特定段落
![[圖片.png]]                   # 嵌入圖片
```

### 區塊 ID（用於精準引用）
```markdown
這是重要段落。 ^importantPara

> [!example] 核心指令集 ^linuxCmds

- 列表項目 ^listItem
```

---

## 🏷️ Tags 使用規範

### 階層式標籤
```markdown
tags:
  - phase1/python/basics      # 階層結構
  - status/in-progress        # 狀態標記
  - type/note                 # 類型分類
```

### 標籤 vs 連結選擇
| 情境 | 使用 |
|------|------|
| 分類、篩選、計數 | `#tag` |
| 概念關聯、導航 | `[[link]]` |
| 狀態追蹤 | `#status/done` |
| 知識網路 | `[[MOC]]` |

---

## 📑 Properties (Frontmatter)

```yaml
---
tags:
  - phase1
  - python
aliases:
  - Python 基礎
  - Py 入門
cssclasses:
  - wide-page
date: 2025-12-14
status: in-progress
---
```

| Property | 用途 |
|----------|------|
| `tags` | 分類標籤 |
| `aliases` | 筆記別名 (搜尋/連結用) |
| `cssclasses` | 自訂樣式 |
| `date` | 建立日期 |

---

## 🗺️ MOC (Map of Content) 結構

大型主題使用 MOC 作為導航中心：

```markdown
# Python 學習 MOC

> [!abstract] 學習地圖
> 這是 Python 學習的導航頁面

## 基礎
- [[變數與資料型別]]
- [[流程控制]]
- [[函式基礎]]

## 進階
- [[物件導向]]
- [[錯誤處理]]

## 專案
- [[自動抽籤機]]
```

---

## 📝 程式碼區塊規範

```markdown
> [!example] 範例標題 ^codeBlockId
> ```python
> # 簡潔註解說明用途
> def example():
>     return "可直接執行的程式碼"
> ```
```

**規則**：
- 程式碼必須可直接執行
- 附上簡潔的中文註解
- 技術術語保持英文 (e.g., `Function`, `Variable`)

---

## ✅ 檢查清單

產出筆記前確認：
- [ ] 有 Frontmatter (tags, aliases)
- [ ] 開頭有 `> [!summary]` 摘要
- [ ] 結尾有 `> [!link]` 關聯筆記
- [ ] 重要區塊有 `^blockId` 標記
- [ ] 程式碼放在 `> [!example]` 內
- [ ] 使用繁體中文，術語保持英文
- [ ] 階層式標籤命名一致
