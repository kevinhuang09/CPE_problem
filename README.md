# CPE-Problem-To-PDF 🎓📄

一個實用的自動化工具，專門用於抓取 CPE（大學程式能力檢定）的歷屆題目，並將其自動轉換與合併為單一的 PDF 檔案，方便離線閱讀、列印與複習。

---

## ✨ 功能特點

* **自動化抓取**：一鍵獲取 CPE 官方或相關來源的題目內容。
* **格式完美轉換**：將抓取到的題目內容（網頁/Markdown/HTML）完美轉換為標準 PDF 格式。
* **智慧 PDF 合併**：支援將多個題目的 PDF 自動合併為單一檔案，省去手動合併的麻煩。
* **清晰排版**：優化 PDF 輸出排版，自動過濾網頁雜亂廣告與不必要的導覽列。

---

## 🚀 快速開始

### 1. 環境需求
請確保你的電腦已安裝以下環境：
* Python 3.8+
* 相關瀏覽器驅動或 PDF 轉換工具（如適用）

### 2. 安裝與設定
請打開終端機（Terminal / CMD）並依序執行以下指令：

```bash
# 複製此專案到本地端
git clone [https://github.com/kevinhuang09/CPE_problem.git](https://github.com/kevinhuang09/CPE_problem.git)

# 進入專案資料夾
cd CPE_problem

# 安裝必備的 Python 套件
pip install -r requirements.txt