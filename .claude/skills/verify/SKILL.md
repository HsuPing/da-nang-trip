---
name: verify
description: 改完行程頁後自我驗證。任何功能修改、bug 修復、重構、行程或店家內容更新完成後使用，在回報完成之前必須跑完。驗證失敗就自己修，修到全過為止。
---

# Verify

這個專案是單檔靜態網站：`index.html`（HTML、CSS、JS 都在裡面）加 `images/`，由 GitHub Pages 從 `main` 直接發佈。沒有 build、沒有測試框架、沒有 lint 設定，也沒有 CI，所以 push 到 `main` 就是上線，上線前只有這份驗證把關。

## 原則
- 不准只說「應該可以了」。每一項都要有實際執行結果。
- 驗證失敗先自己修，修完重跑全部，不要只重跑失敗的那項。
- 修不好就停下來回報：哪一項失敗、錯誤訊息、你試過什麼。
- 不要為了讓驗證通過而改檢查、刪檢查、放寬條件，除非使用者同意。這包括 `check.py`。

## 步驟

以下指令都在 repo 根目錄執行。

### 1. Build
沒有 build 步驟，回報寫「不適用」。

### 2. 靜態檢查（代替 test 和 lint）
```bash
python3 .claude/skills/verify/check.py
```
檢查標籤配對、重複 id、頁內連結、Google Maps 連結格式、圖片、價格和 `data-vnd` 是否一致、JS 語法、email／卡號／金鑰、殘留 debug。需要 `node`。

訂位代號和簽證碼沒有固定格式，腳本抓不到，要在第 5 步看 diff 時自己確認。

### 3. 實際啟動
```bash
python3 -m http.server 8765 --bind 127.0.0.1
```
在背景跑，或用瀏覽器預覽工具啟動。用 `http://localhost:8765/` 開，不要用 `file://`。驗完把它關掉。

### 4. 行為驗證
用手邊的瀏覽器工具（內建瀏覽器、Chrome 或 Playwright）。針對這次改的功能實際操作一次，再看下面幾項：

- **手機 375×812、桌機 1280×800 各截一張圖**。改到地圖按鈕或圖例時，加看 320×640。確認 `document.documentElement.scrollWidth` 不大於 `innerWidth`。
- 按鈕和圖例的文字沒有被擠成兩行。桌機也要看，不要只看手機。
- **console 沒有 error。**
- **地圖**：捲到地圖才會載入。不要只等固定秒數：預覽分頁在背景時動畫會暫停。先截一張，等 3 秒再截一張，直到看得到街道圖磚、marker 位置不再變。圖磚還是空白時 marker 會疊在一起，那是動畫中途，不能拿來判斷有沒有重疊。
  - 每個圖例按一次，確認數量正確、marker 沒有互相蓋住。
  - 地圖邊緣的方向按鈕沒有擠在一起或超出地圖。
  - 點一個這次新增或修改的 marker，popup 有名稱、分類、日期和「開啟 Google Maps」。
- **這次新增或修改的 Google Maps 連結，每個都要真的點開**，確認店名和地址是對的那家。Google 對壞連結一樣回 200，所以 curl 檢查不出來。
- **深色和淺色模式**：改到顏色或 CSS 時兩種都看。

### 5. 回歸檢查
```bash
git status --short
git diff
```
- 只改到該改的檔案，沒有留下暫存檔。
- 行程事實（日期、時間、航班、住宿、費用）沒有被動到，除非這次就是要改它。
- 沒有訂位代號、簽證碼、卡號、公司 email。這個 repo 是公開的，commit 作者 email 也會公開。
- `TODO.md` 做完的項目有打勾。

### 6. 上線後（只有這次有 push 到 main 才做）
等 Pages 建置完，確認線上版和本機一致：
```bash
gh api repos/HsuPing/da-nang-trip/pages/builds/latest --jq '.status+" "+.commit'
curl -s "https://hsuping.github.io/da-nang-trip/?t=$(date +%s)" | cmp - index.html && echo 一致
```

## 回報格式
- ✅/❌ 每一項的結果，附關鍵輸出（不要整段 log）
- 行為驗證實際做了什麼、看到什麼
- 還沒驗證到的部分，明確說出來，不要假裝驗過
