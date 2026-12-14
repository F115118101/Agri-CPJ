# Agri-CPJ

## 參考論文

Zhang, W. et al. *Agri-CPJ: A training-free explainable framework for agricultural pest diagnosis using Caption-Prompt-Judge and LLM-as-a-Judge.*
Computers and Electronics in Agriculture 254 (2026) 112404. https://doi.org/10.1016/j.compag.2026.112404

作者程式碼：https://github.com/CPJ-Agricultural/CPJ-Agricultural-Diagnosis

## 內容

| 檔案 | 說明 |
|---|---|
| `index.html` | 轉址到下面的網頁 |
| `web/agri_cpj.html` | 投影片版互動導讀（左邊公式、右邊 4:3 投影片，中英切換）。直接用瀏覽器開啟即可；公式用 KaTeX CDN，需要網路 |
| `web/agri_cpj_flow.html` | `流程詳解.md` 的投影片版：每一步的輸入與輸出，提示詞可點開看原文（中文） |
| `web/img/` | 網頁用的照片 |
| `流程詳解.md` | 每一步的輸入與輸出範例，以及論文和作者程式碼的差異 |

操作：往下捲，或按 ← → 換頁；中間的分隔線可以拖曳；按 `` ` `` 切換語言。

標籤：`PAPER` 是論文內容，`TOY` 是虛構輸入，`CHECK` 是本頁自行驗算。

## 表 5 的驗算

論文表 5 有三列的「物種辨識」與「管理建議」疑似對調（GPT-5-Nano 的「＋描述」「＋評審」，Qwen-VL-Chat 的「＋評審」）。
換回後，答對題數都是整數，加權平均也與論文一致。這是推論，尚未經作者確認。
Qwen-VL-Chat 的「零樣本」那一列有四格不論換不換都不是整數，無法用這個方法判斷，所以網頁沒有列出。

## 版權

論文版權屬 Elsevier（All rights reserved），不是 CC 授權，所以 PDF 只放在本機，已用 `.gitignore` 排除，不會進版本庫。
網頁文字為導讀摘要，圖為重畫。

單元 00 的小麥葉銹病照片不是論文原圖：[Wheat leaf rust on wheat](https://commons.wikimedia.org/wiki/File:Wheat_leaf_rust_on_wheat.jpg)，James Kolmer／USDA ARS，公共領域。
