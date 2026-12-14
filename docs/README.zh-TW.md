<p align="center"><img src="banner-zh.jpg" alt="Agri-CPJ 論文導讀橫幅：左側為標題與組員，右側為小麥稈銹病照片" width="100%"></p>

# Agri-CPJ 論文導讀

[English](../README.md) · **繁體中文**

第五組課堂報告用的互動網頁。導讀的論文是：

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

用瀏覽器開 `web/agri_cpj.html`，不需要網路。

- 整份是一頁往下捲，每個單元用不同深淺的底色分開，內容捲到時會淡入滑進來。
- 公式欄在文字旁邊，中間的分隔線可以拖曳，雙擊還原。
- ← →、PageUp、PageDown 換段落；Home 回封面，End 到封底。右下角的小框顯示目前段落，點一下列出全部段落。
- 點左上角的 Agri-CPJ 回封面。
- 虛線底的詞、公式裡的符號、「說明」按鈕都可以點開解釋，說明框裡的詞還能再點。Esc 一層一層關。
- 拉動滑桿時，公式裡黃底的數字會一起變。

右上角的「設定」可以調：

| 設定 | 選項 | 按鍵 |
|---|---|---|
| 語言 | English（預設）、中文、EN + 中 | `L`，或 `` ` `` 中英互換 |
| 主題 | 跟系統、淺色、深色 | `T` |
| 公式欄跟著頁面 | 不同步、跟單元、跟段落 | `S` |
| 公式顯示 | 符號、即時數值 | `V` |
| 公式下方的符號表 | 預設收合、全部展開 | |
| 公式欄放在 | 左邊、右邊（另有「寬度還原」） | |
| 字級 | 閱讀、投影 | `P` |
| 動態效果 | 開啟、減少 | `M` |

設定會存在瀏覽器裡，也可以寫在網址上，例如 `?lang=zh&theme=dark`。

圖上的標籤：`PAPER` 是論文內容，`TOY` 是示範用的虛構輸入，`CHECK` 是本組自行驗算。

## 檔案

| 路徑 | 內容 |
|---|---|
| `index.html` | 轉址到導讀頁 |
| `web/agri_cpj.html` | 導讀本體：封面、20 個段落、封底、頁尾 |
| `web/agri_cpj_flow.html` | 〈流程詳解〉：每一步的輸入與輸出、提示詞原文 |
| `web/assets/css/tokens.css` | 淺色與深色的顏色、字型、間距，只在這裡定義 |
| `web/assets/css/report.css` | 版面 |
| `web/assets/js/ui.js` | 說明框、名詞標記、頁碼框、設定、捲動進場、封面輪播 |
| `web/assets/data/gloss.json` | 176 條名詞、符號、公式說明（中英），`gloss.js` 由它產生 |
| `web/assets/data/alias.js` | 文字與公式裡哪些寫法連到哪一條說明 |
| `web/assets/img/cover/` | 封面照片與出處 |
| `web/vendor/katex/` | KaTeX 0.19.1（MIT） |
| `流程詳解.md` | 〈流程詳解〉的文字版，含論文與作者程式碼的差異 |
| `docs/` | 設計規格、審查紀錄、AI 使用紀錄、本中文說明 |
| `tools/` | 建置腳本 |

## 修改之後

改了 `gloss.json`、CSS 或 JS，跑一次：

```
python -I tools/build.py
```

它會重產 `gloss.js`，並在本機 CSS、JS、字型連結加上內容雜湊（`?v=…`），避免瀏覽器和 GitHub Pages 用到舊檔。

中文標題有改，要重做標題字型子集。全字型不放在 repo，Windows 通常在使用者字型資料夾：

```
python -I tools/build.py --font "%LOCALAPPDATA%/Microsoft/Windows/Fonts/NotoSerifTC-SemiBold.ttf"
```

封面照片與 QR code 由 `tools/make_assets.py` 產生，兩張 README 橫幅由 `tools/make_banner.py` 產生。

推上 `main` 後，`.github/workflows/pages.yml` 會把 `index.html` 和 `web/` 發布到 GitHub Pages。

## 設計

- 版面參考 Apple 產品頁（apple.com/tw/iphone、/ipad-pro）：兩種底色交替的整寬區段（淺色 `#FFFFFF`／`#F5F5F7`，深色 `#000000`／`#161617`）、28 px 圓角卡片、毛玻璃單列頂欄。
- 強調色取自 John Deere：綠 `#367C2B`、黃 `#FFDE00`。黃色只標「目前位置」與跟著滑桿變的數字。
- 標題用 Distill〈Why Momentum Really Works〉的字型（Hoefler Text、Cochin、Georgia），中文配思源宋體（Noto Serif TC）。
- 封面副標從病斑的棕色漸變到黃化的黃綠色。
- 公式欄同步開關參考同課程另一份報告的舞台同步開關。

## 表 5 的驗算

論文表 5 有三列的「物種辨識」與「管理建議」兩欄疑似對調（GPT-5-Nano 的「＋描述」「＋評審」，Qwen-VL-Chat 的「＋評審」）。換回後，答對題數（準確率 × 題數）都是整數，加權平均也與論文一致。這是本組的推論，尚未經作者確認；論文自己的說明是各列平均可由四捨五入後的數字重算，誤差在 0.4 個百分點內。Qwen-VL-Chat 的「零樣本」那一列不論換不換都不是整數，網頁沒有列出。

## 授權

本組的程式碼與文字採 [MIT 授權](../LICENSE)。第三方內容依各自授權：

- 論文版權屬 Elsevier（All rights reserved），PDF 只放在本機，已用 `.gitignore` 排除；網頁上的圖表都是重畫。
- 封面照片取自 Wikimedia Commons，經裁切縮圖：Yue Jin／USDA ARS（公有領域）、Dwight Sipler（CC BY 2.0）、Chroanch（CC BY-SA 4.0，裁切後檔案同授權）、Scot Nelson（CC0）、Howard F. Schwartz／Colorado State University／Bugwood.org（CC BY 3.0 US）、B. Phalan（CC BY 4.0）。詳見 `web/assets/img/cover/CREDITS.md`。
- 單元 00 照片：[Wheat leaf rust on wheat](https://commons.wikimedia.org/wiki/File:Wheat_leaf_rust_on_wheat.jpg)，James Kolmer／USDA ARS，公有領域。
- 字型：思源宋體（Noto Serif TC）、IBM Plex Mono，SIL OFL 1.1。KaTeX：MIT。
