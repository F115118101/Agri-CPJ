# Changelog

格式依 [Keep a Changelog](https://keepachangelog.com/zh-TW/1.1.0/)，版本號依 [Semantic Versioning](https://semver.org/lang/zh-TW/)。

## [Unreleased]

### Added
- `.env.example`：本機執行時的 API key 範本（`GEMINI_API_KEY`、`OPENAI_API_KEY`、`IAI_API_KEY`、`OPENROUTER_API_KEY`）；`.gitignore` 排除 `.env`。
- notebook 在本機執行時，第一格用 `python-dotenv` 讀專案根目錄的 `.env`（只找目前資料夾和上一層，已經設定的環境變數優先）。Colab 照舊讀 Secrets。
- `experiments/CODE_VS_AUTHORS.md`：把 P1 和作者程式碼（commit `f9abd8f`）逐步並排，列出兩邊實際組出的 request。主要差異：作者每則 user 訊息都附圖，寫描述的範例答案是 user 角色，另設取樣參數。`tools/dump_cpj_requests.py`、`tools/summarize_cpj_requests.py` 不呼叫模型就能重產這些 request。
- `experiments/PAPER_COMPARISON.md`：把 2026-12-27 的 100 題結果和論文表 1–3、補充資料表 14–16 並排，比較每一步的效果方向、評審、成本，以及論文沒做的對照組。

- notebook 每次執行在 `OUT_DIR` 寫出抽樣清單 `sample_manifest.csv`（另存一份到 `manifests/<指紋>.csv`），列出抽樣順序、`qid`、圖片路徑與 SHA-256、作物、病害和問題。
- notebook 寫出執行資訊 `run_meta.json`，並在 `runs.jsonl` 每次附加一行，內容包括資料集版本、parquet 的 SHA-256、模型設定和抽樣指紋 `sample_sha256`。指紋和上一次不同時會提示。
- notebook 把失敗或沒跑到的題目附加到 `failures.csv`，涵蓋主要架構、範例數量、回答模型大小三段，包括 strong 額度用完、連續失敗而停下的情況。

### Changed
- 資料集固定在 Hugging Face `Project-AgML/CDDM` 的 commit `4c7e60e`（2026-10-21 起的 main，和 2026-12-27、28 的實驗同一版），parquet 和圖片 zip 都從這個版本讀取。之前沒有指定版本，資料集一旦更新，同樣的 `SEED` 會抽到不同的題目。
- `PAPER_COMPARISON.md` 納入 2026-12-28「回答模型大小」的結果：弱模型加上寫名稱的描述時，病害準確率的進步和論文的 Qwen-VL-Chat 相近；更新總結與下一步。
- `PAPER_COMPARISON.md` 新增第 8 節「未來方向」：用各代回答模型做雙向消融，看 CPJ 哪些步驟會隨模型進步失去作用。只是構想，沒有新實驗。

## [3.0.1] - 2026-12-15

### Fixed
- 頂欄高度會不停長高：`.bar-in` 的高度取自 `--bar-h`，而腳本又把頂欄實際高度（含 1px 底線）寫回 `--bar-h`，互相回饋每次多 1px。改成固定 52px。
- 區段的全寬背景撐出水平捲軸（頁面寬 1754px、視窗 819px）。`html`、`body` 改用 `overflow-x: clip`。
- 窄螢幕時公式群組的黏頂標題沒有底色，壓在公式文字上。
- `body` 的不透明底色蓋住了區段底色與漸層。

### Changed
- 內頁背景改成 MLU-Explain 式的單一綠色漸層，固定在視窗上，跨段落連續；兩種底色仍交替。
- 淺色封面遮罩改為銀白漸向青色；README 橫幅同步。
- 慢速或快速跳轉時，捲動停下後把已進入畫面的內容直接顯示，不會卡在淡入前的狀態。

## [3.0.0] - 2026-12-15

### Changed
- 版面從 4:3 投影片改成 Apple 產品頁式長頁面：各單元以兩種底色交替區隔、不畫分隔線，圖與卡片改為 28px 圓角卡片，內容捲到時淡入滑入。
- 封面與封底改成整頁式。淺色主題封面用白青綠遮罩、黑字；深色主題用深綠遮罩、白字；副標以病斑棕到黃化黃綠漸層。
- 頂欄改成單列：品牌（拿掉「論文導讀」）、目錄、流程詳解、設定。
- 右下頁碼框縮小，封面時隱藏；拿掉每段落角落的小頁碼。
- 中文標題字型由 cwTeX Q 仿宋改為思源宋體（Noto Serif TC SemiBold 子集）。
- 網頁預設英文。
- README 改為英文主版並配英文橫幅，中文版移到 `docs/README.zh-TW.md`。

### Added
- 深色主題，可跟系統或手動切換；圖表顏色改由主題變數提供。
- 兩種主題的區段都有 MLU 式綠色漸層背景：A 底色從右上角、B 底色從左側與底部帶出微光。
- 設定面板：語言（English／中文／EN + 中）、主題、公式欄跟隨、公式顯示（符號／即時數值）、符號表展開、公式欄左右、字級（閱讀／投影）、動態效果；對應快捷鍵 L、T、S、V、P、M。
- 完整頁尾：關於、本頁連結、論文與授權、原始碼。
- MIT 授權（`LICENSE`），註明第三方內容各自的授權。

### Removed
- 封底「歡迎提問：可以指定任何一頁、任何一個數字」。

## [2.0.0] - 2026-12-15

### Added
- 封面：Wikimedia Commons 病害照片輪播（6 張，附作者與授權）、第五組組員、QR code。
- 封底：致謝、組員、QR code、論文與程式碼出處、照片出處。
- 右下角固定頁碼框：大字頁碼、單元名、上一頁／下一頁，點頁碼列出全部投影片。
- 左上角 Agri-CPJ 可點回封面。
- 名詞、符號、公式的點擊說明框（176 條，中英），說明框內的詞可再點開；Esc 逐層關閉，手機改從底部彈出。
- 公式欄同步切換：不同步／跟單元／跟投影片（按 `S`）。
- 公式裡會跟著滑桿改變的數字以黃底標示，改變時閃一下。
- `tools/build.py`：產生 `gloss.js`、標題字型子集、資源版本戳。
- README 橫幅、`docs/redesign-spec.md`。

### Changed
- 整體改為淺色：John Deere 官網配色，MLU-Explain 式綠色斜向漸層背景，標題用 Distill 的 Hoefler Text／Georgia 加 cwTeX Q 仿宋。拿掉深色霓虹、漸層文字與左側色條。
- 〈流程詳解〉頁換成同一套視覺。
- KaTeX 改為自架 0.19.1，不再依賴 CDN。
- 投影片文字重寫：問句標題改成直述，用詞改成台灣口語。

### Fixed
- MIRAGE 長條標籤：Qwen2.5-72B 改為 Qwen2.5-VL-72B（表 6）。
- 總覽：「進步大多來自描述」只對 GPT-5-Nano 成立，Qwen-VL-Chat 主要靠範例（§4.4）。
- 式 (7)：論文分數是 0–5（五項各 0–1 相加），不是「平均 × 5」的說法。
- 成本：標明 0.0014 美元是 GPT 組合；Qwen 組合四捨五入後顯示 0.00054（表 1 為 0.00053）。
- 評審：寫出評審模型（GPT-5-mini；Qwen 組合為 Qwen2.5-VL-72B），只讀文字。
- 改寫：「不再評分」改為「不再拿 τ 檢查」（§3.2）。
- 35% 隱性線索多為「C4 型禾草」這類粗略推論。
- 73% 對 51% 補上範圍（CDDMBench 病害分類，396 組）。
- 03 第二張：GPT-5-Nano 加範例在 GPT-5-mini 描述下問答分降 8 分，標題改為「反而退步」。
- 05、08 的互動圖由 TOY 改標 CHECK：起始值來自論文數字，其他設定是本組推算。
- 06：Qwen-VL-Chat＋GPT-5-mini 那一組沒有零樣本列，註明沿用另一組的基準。
- 評審模型照表 1 與 §4.1 的原文並列。
- 依 Gemini 4 Carbon 審查（`docs/research/carbon-review-1.md`）：總覽分清大模型寫描述、小模型回答；4.8 次註明是 CDDMBench 平均；06 長條標籤改為「＋描述（改寫後）」，問答分改用 QA 符號、一位小數；整數檢查式改為四捨五入容許誤差；MIRAGE 圖註補「含評審」與 Qwen-VL 全名；限制頁改為「控制條件的分布外測試」。
- gloss：範例 Aⱼ 不避作物名與病名；圖 1 只寫「銹病」，詞條改為小麥銹病；原始描述、少樣本等補上對應的描述模型；τ 8.5 的成本是「改寫相關」成本。

## [1.0.0] - 2026-12-14

### Added
- 投影片版互動導讀、〈流程詳解〉頁與 `流程詳解.md`、GitHub Pages 部署。
