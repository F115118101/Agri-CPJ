<p align="center"><img src="docs/banner.jpg" alt="Agri-CPJ 論文導讀橫幅：左側為標題與組員，右側為小麥稈銹病照片" width="100%"></p>

# Agri-CPJ 論文導讀

第五組課堂報告用的網頁投影片。導讀的論文是：

Zhang, W. et al. *Agri-CPJ: A training-free explainable framework for agricultural pest diagnosis using Caption-Prompt-Judge and LLM-as-a-Judge.*
Computers and Electronics in Agriculture 254 (2026) 112404. <https://doi.org/10.1016/j.compag.2026.112404>

作者程式碼：<https://github.com/CPJ-Agricultural/CPJ-Agricultural-Diagnosis>

| 組員 | 學號 |
|---|---|
| 李郅陞 | F115118101 |
| 張任沂 | F115118104 |

線上版：<https://f115118101.github.io/Agri-CPJ/web/agri_cpj.html>

講稿、教授提問預測與回答、EarCue 提詞檔放在另一個 repo `Agri-CPJ-talk`。

## 怎麼看

用瀏覽器開 `web/agri_cpj.html`，不需要網路（KaTeX 與字型都放在 repo 裡）。

- 左邊是公式欄，右邊是 4:3 投影片。中間的分隔線可以拖曳，雙擊還原。
- ← →、PageUp、PageDown 換頁；Home 回封面，End 到封底。右下角的頁碼框點一下會列出全部投影片。
- 點左上角的 Agri-CPJ 回封面。
- 有虛線底的詞、公式裡的符號、公式旁的「說明」都可以點，會跳出解釋；說明框裡的詞還能再點。Esc 一層一層關。
- 公式欄上方的按鈕（或按 `S`）切換公式欄的跟隨方式：不同步、跟單元、跟投影片。
- 投影片上拉動滑桿或切換選項時，公式裡黃底的數字會一起變。
- `` ` `` 或右上角切換中文／英文。

投影片上的標籤：`PAPER` 是論文內容，`TOY` 是為了示範而虛構的輸入，`CHECK` 是本組自行驗算。

## 檔案

| 路徑 | 內容 |
|---|---|
| `index.html` | 轉址到投影片 |
| `web/agri_cpj.html` | 投影片本體（20 張，另有封面與封底） |
| `web/agri_cpj_flow.html` | 〈流程詳解〉：每一步的輸入與輸出、提示詞原文 |
| `web/assets/css/tokens.css` | 顏色、字型、間距，全站只在這裡定義 |
| `web/assets/js/ui.js` | 說明框、名詞標記、右下頁碼框、公式欄同步、封面輪播 |
| `web/assets/data/gloss.json` | 176 條名詞、符號、公式說明（中英），`gloss.js` 由它產生 |
| `web/assets/data/alias.js` | 投影片文字與公式裡哪些寫法要連到哪一條說明 |
| `web/assets/img/cover/` | 封面照片（來源見下） |
| `web/vendor/katex/` | KaTeX 0.19.1（MIT） |
| `流程詳解.md` | 〈流程詳解〉的文字版，含論文與作者程式碼的差異 |
| `docs/redesign-spec.md` | 2026-12 改版的規格與決策 |
| `tools/` | 建置腳本 |

## 修改之後

改了 `gloss.json`、CSS 或 JS，跑一次：

```
python -I tools/build.py
```

它會重產 `gloss.js`，並在 HTML 的資源連結加上內容雜湊（`?v=…`），避免瀏覽器和 GitHub Pages 用到舊檔。

改了投影片上的中文標題，要重做標題字型子集（cwTeX Q 仿宋全字型不放在 repo，下載自 [l10n-tw/cwtex-q-fonts-TTFs](https://github.com/l10n-tw/cwtex-q-fonts-TTFs)）：

```
python -I tools/build.py --font 路徑/cwTeXQFangsong-Medium.ttf
```

封面照片與 QR code 由 `tools/make_assets.py` 產生，README 橫幅由 `tools/make_banner.py` 產生。

推上 `main` 後，`.github/workflows/pages.yml` 會把 `index.html` 和 `web/` 發布到 GitHub Pages。

## 設計

- 配色取自 John Deere 官網：白底、近黑文字、綠 `#367C2B`、黃 `#FFDE00`。黃色只用在「目前這一頁」和會跟著滑桿變的數字。
- 背景的斜向漸層參考 MLU-Explain 首頁（同樣的 217° 角落加底部漸層），紅色換成綠色。
- 標題字用 Distill〈Why Momentum Really Works〉的字型組合（Hoefler Text、Cochin、Georgia，字重 400），中文配 cwTeX Q 仿宋。
- 公式欄跟投影片的同步切換，參考同課程另一份報告（llmtac-li25-figures-report-v2）的舞台同步開關。

## 表 5 的驗算

論文表 5 有三列的「物種辨識」與「管理建議」兩欄疑似對調（GPT-5-Nano 的「＋描述」「＋評審」，Qwen-VL-Chat 的「＋評審」）。
換回後，答對題數（準確率 × 題數）都是整數，加權平均也與論文一致。這是本組的推論，尚未經作者確認；論文自己的說明是各列平均可由四捨五入後的數字重算，誤差在 0.4 個百分點內。
Qwen-VL-Chat 的「零樣本」那一列有四格不論換不換都不是整數，無法用這個方法判斷，所以網頁沒有列出。

## 版權與來源

- 論文版權屬 Elsevier（All rights reserved），PDF 只放在本機，已用 `.gitignore` 排除。網頁文字為導讀摘要，論文圖表都是重畫。
- 封面照片取自 Wikimedia Commons，經裁切縮圖：
  - 小麥稈銹病：Yue Jin, USDA ARS，公有領域
  - 番茄早疫病：Dwight Sipler，CC BY 2.0
  - 玉米大斑病：Chroanch，CC BY-SA 4.0（裁切後的檔案同樣以 CC BY-SA 4.0 釋出）
  - 番茄晚疫病：Scot Nelson，CC0
  - 馬鈴薯晚疫病：Howard F. Schwartz, Colorado State University, Bugwood.org，CC BY 3.0 US
  - 番茄斑枯病：B. Phalan，CC BY 4.0
- 單元 00 的小麥葉銹病照片：[Wheat leaf rust on wheat](https://commons.wikimedia.org/wiki/File:Wheat_leaf_rust_on_wheat.jpg)，James Kolmer／USDA ARS，公有領域。
- 字型：cwTeX Q 仿宋（GPL-2.0，見 `web/assets/fonts/LICENSE-cwTeX.txt`）、IBM Plex Mono（SIL OFL 1.1）。
