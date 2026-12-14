# AI 工具使用紀錄

這份網頁的製作有用到 AI 工具，下面記錄用在哪裡、怎麼查核。

## 用在哪裡

| 工作 | 工具 | 人工查核 |
|---|---|---|
| 版面、CSS、互動程式（說明框、頁碼框、公式欄同步、封面輪播） | Claude Code（Claude Opus 5.5） | 在瀏覽器逐頁操作，桌面 1600×900 與手機 375 寬都看過 |
| 名詞、符號、公式說明（`web/assets/data/gloss.json`）初稿 | Claude Code 子代理 | 每條對照論文出處；KaTeX 全部可渲染 |
| 投影片數字與說法對照論文 | Claude Code 子代理（逐表讀論文圖檔） | 修正 12 處，見 `CHANGELOG.md` 2.0.0 的 Fixed |
| 中文去 AI 腔 | human-writing-zh 的 hwlint 檢查 | 標記處逐句改寫 |
| 講稿、提問預測、EarCue | Claude Code 子代理，放在另一個 repo `Agri-CPJ-talk` | 由組員依自己的說話方式再修 |

## 沒有用 AI 的部分

- 論文本身的數字：全部取自期刊版論文（表 1–6、式 1–10），沒有用模型重跑實驗。
- 照片：Wikimedia Commons 的真實照片，沒有生成圖。

## 責任

投影片上的每個數字與說法由組員負責。發現錯誤請開 issue。
