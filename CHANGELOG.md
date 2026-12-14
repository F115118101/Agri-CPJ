# Changelog

格式依 [Keep a Changelog](https://keepachangelog.com/zh-TW/1.1.0/)，版本號依 [Semantic Versioning](https://semver.org/lang/zh-TW/)。

## [Unreleased]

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
