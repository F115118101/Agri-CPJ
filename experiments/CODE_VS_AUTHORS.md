# 本實驗的 P1 與作者程式碼的比較

[`RESULTS.md`](RESULTS.md) 裡的 P1 標為「作者程式碼版 CPJ」。它的 prompt 文字確實照抄作者的 repo，但訊息的組法和呼叫參數是我們自己寫的。這份文件把兩邊的程式碼並排，再列出兩邊實際組出來、要送給 API 的 request，說明哪裡不一樣。

## 怎麼比的

- 作者程式碼：<https://github.com/CPJ-Agricultural/CPJ-Agricultural-Diagnosis>，commit `f9abd8f`，只看辨識題的四支程式。
- 本實驗：[`agri_cpj_bench.ipynb`](agri_cpj_bench.ipynb) 第 13 格（prompt）、第 15 格（`caption_msgs`、`answers_msgs`、`judge_msgs`、`run_cpj`）、第 7 格（`user_msg`、`chat`）。
- [`tools/dump_cpj_requests.py`](../tools/dump_cpj_requests.py) 直接執行兩邊的程式，組出每一步的 request，**不呼叫任何模型**。作者那邊用作者 `requirements.txt` 鎖定的 `langchain==0.1.0`、`langchain-openai==0.0.5`；另外用 0.3 版跑過一次，訊息內容完全相同，只有參數不同（見步驟 2、3）。
- 兩邊用同一張圖（CDDM `Strawberry,Leaf Scorch/plant_481.jpg`，256×256）、同一題（`Is this peach leaf healthy?`）、同一段示範描述和示範回答，所以文字差異只來自程式本身。
- 模型名稱：作者那邊照程式碼或論文填（寫描述 `qwen2.5-vl-72b-instruct`，回答 `gpt-5-nano`，評審 `gpt-5-mini`）；我們那邊是實驗用的模型。模型不同本來就知道，這裡比的是同一個模型會收到什麼。

[`tools/summarize_cpj_requests.py`](../tools/summarize_cpj_requests.py) 把 request 整理成下面的摘要。`img=1` 表示這則訊息附了一張圖；文字只列前 70 個字。

## 總表

| 步驟 | 一樣的地方 | 不一樣的地方 | 可能的影響 |
|---|---|---|---|
| 1a 寫描述 | 系統提示詞（格式說明除外）、3 個範例、指令 | **作者附 7 張圖，我們附 1 張**；作者的範例答案是 user 訊息；作者另設 `top_p`、兩個 penalty、`max_tokens=400`；格式說明的寫法 | 大 |
| 1b 打分 | 提示詞、門檻 8、不看圖、溫度 0 | 格式說明的寫法；範例裡的不換行連字號 | 小 |
| 1c 重寫 | 提示詞、不看圖、溫度 0 | 範例裡的不換行連字號 | 很小 |
| 2 兩個回答 | 系統提示詞（格式說明除外）、5 個範例、一次呼叫輸出兩個 | **作者附 6 張圖，我們附 1 張**；溫度；格式說明的寫法；範例裡的不換行連字號 | 大 |
| 3 評審 | 提示詞、3 個範例、訊息逐字相同、不看圖 | 溫度在 GPT-5-mini 上不一定有送出；解析失敗時的備援寫法 | 小 |
| 全部 | | 我們開了 API 的 JSON 模式；圖片重新壓成 JPEG，放在文字前面 | 很小 |

## 步驟 1a：寫描述

### 程式碼

作者（`step1_caption_generation and refinement/caption_generation.py`）：

```python
example_human = HumanMessagePromptTemplate.from_template("{input}")
example_ai = HumanMessagePromptTemplate.from_template("{output}")  # Changed to AIMessagePromptTemplate for accuracy
...
model = ChatOpenAI(model="qwen2.5-vl-72b-instruct",
    temperature=0.1, max_tokens=400, top_p=0.8,
    frequency_penalty=0.3, presence_penalty=0.2, max_retries=3)
...
# main 迴圈：每一則 HumanMessage 都附上目前這張圖
for msg in text_messages:
    if isinstance(msg, HumanMessage):
        messages.append(HumanMessage(content=[
            {"type": "text", "text": str(msg.content)},
            {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{image_data}"}}]))
    else:
        messages.append(msg)
```

本實驗（notebook 第 15 格）：

```python
def caption_msgs(img):
    m = [{"role": "system", "content": SYS_CAPTION}]
    for s in CAP_SHOTS:
        m += [{"role": "user", "content": CAP_INSTR},
              {"role": "assistant", "content": json.dumps({"image_caption": s})}]
    return m + [user_msg(CAP_INSTR, img)]          # 只有最後一則附圖
...
r = chat(cap_role, caption_msgs(img), "caption", temperature=0.1, json_mode=True)   # max_tokens 預設 800
```

### 輸出

```text
--- authors: params={'model': 'qwen2.5-vl-72b-instruct', 'n': 1, 'temperature': 0.1, 'top_p': 0.8,
                     'frequency_penalty': 0.3, 'presence_penalty': 0.2, 'max_tokens': 400}
    messages=8  images=7
    [0] system    img=0  You are an expert agricultural assistant specializing in describing pl…
    [1] user      img=1  Describe the visual features of the plant and any disease symptoms in …
    [2] user      img=1  {"image_caption": "The plant has long, slender leaves with numerous or…
    [3] user      img=1  Describe the visual features of the plant and any disease symptoms in …
    [4] user      img=1  {"image_caption": "The leaf displays dark-brown, irregular lesions wit…
    [5] user      img=1  Describe the visual features of the plant and any disease symptoms in …
    [6] user      img=1  {"image_caption": "The leaf exhibits white, powdery patches that are d…
    [7] user      img=1  Describe the visual features of the plant and any disease symptoms in …
--- ours: params={'model': 'gemini-3.5-flash-lite', 'temperature': 0.1, 'max_tokens': 800,
                  'response_format': {'type': 'json_object'}}
    messages=8  images=1
    [0] system    img=0  You are an expert agricultural assistant specializing in describing pl…
    [1] user      img=0  Describe the visual features of the plant and any disease symptoms in …
    [2] assistant img=0  {"image_caption": "The plant has long, slender leaves with numerous or…
    ...
    [7] user      img=1  Describe the visual features of the plant and any disease symptoms in …
```

系統提示詞只有最後的格式說明不同：

```diff
-The output should be a markdown code snippet formatted in the following schema, including the leading and trailing "```json" and "```":
-
-```json
-{
-	"image_caption": string  // Description of the plant's visual features and any disease symptoms, including morphology, color, distribution, size, and condition, without naming the plant or disease.
-}
-```
+Return a JSON object with one key "image_caption": description of the plant's visual features and any disease symptoms, including morphology, color, distribution, size, and condition, without naming the plant or disease.
```

### 差在哪裡

1. **圖片數量：7 張對 1 張。** 作者的迴圈把圖附在每一則 `HumanMessage` 上。範例沒有自己的圖，所以 3 個範例的指令和 3 個範例答案都附上「目前這張圖」。模型看到的是：同一張草莓葉配上「細長葉、橘褐色孢子堆」（小麥葉鏽病的描述）、「白色粉狀斑」（白粉病的描述）等範例答案。我們只在最後一則附圖。
2. **範例答案的角色。** 作者的 `example_ai` 用的是 `HumanMessagePromptTemplate`，註解說改成 AI 訊息，程式卻沒改，所以範例答案以 user 的身分送出。模型看到的是連續 7 則 user 訊息，沒有任何 assistant 示範。我們把範例答案放在 assistant 角色，這是一般 few-shot 的做法，但不是作者實際送出的樣子。
3. **取樣參數。** 作者另外設了 `top_p=0.8`、`frequency_penalty=0.3`、`presence_penalty=0.2`，輸出上限 400。我們只設溫度 0.1，上限 800。兩個 penalty 會壓低重複用字，對描述的寫法有影響。
4. **格式說明。** 作者用 LangChain `StructuredOutputParser` 產生的說明，要求輸出包在 ```` ```json ```` 區塊裡。我們改寫成一句話，再開 API 的 JSON 模式。
5. **圖片編碼。** 作者直接送原檔的 base64。我們用 PIL 縮到最長邊 768（這張 256×256 不會放大），再存成品質 90 的 JPEG，內容一樣但重新壓縮過。我們把圖放在文字前面，作者放在後面。

## 步驟 1b、1c：打分與重寫

### 程式碼

作者（`caption_judge_optimize.py`）：

```python
model = ChatOpenAI(model="YOUR_MODEL_NAME", temperature=0, max_retries=3, timeout=30)
messages = evaluation_prompt.format_messages(caption_text=caption_text,
                                             format_instructions=evaluation_format_instructions)
...
if evaluation["rating"] < threshold:            # threshold 預設 8
    optimized_caption = optimize_caption(caption_text, evaluation["suggestions"])
```

本實驗（第 15 格 `run_cpj`）：

```python
r = chat(cap_role, [{"role": "system", "content": SYS_CAPJUDGE_FIX if fix else SYS_CAPJUDGE},
                    user_msg(CAPJUDGE_USER.format(c=cap))], "cap_score", json_mode=True)
...
cap0, rewritten = cap, rating < TAU             # TAU = 8
if rewritten:
    r = chat(cap_role, [{"role": "system", "content": sys_p}, user_msg(u, see)], "rewrite")
```

### 輸出

兩邊都是 2 則訊息、沒有圖、溫度 0。系統提示詞的差異：

```diff
-2. "Tomato leaf affected by Spider Mites. Fine, pale stippling spreads across the surface, especially along veins, giving a yellow‑bronze, ...
+2. "Tomato leaf affected by Spider Mites. Fine, pale stippling spreads across the surface, especially along veins, giving a yellow-bronze, ...
```

打分那一步另外有和 1a 一樣的格式說明差異（作者是 ```` ```json ```` schema，`rating` 標成 `string`；我們寫「integer 1-10」並開 JSON 模式）。

### 差在哪裡

- 流程和提示詞都一樣，P1 的重寫比例 79%，和論文的約 80% 接近，也支持這一點。
- `yellow‑bronze`、`water‑soaked` 的連字號，作者用的是不換行連字號（U+2011），我們複製時變成一般的 `-`。字面相同，token 不同，影響應該很小。
- 打分格式：作者的 schema 寫 `rating: string`，模型可能回 `"7"`；作者用 `int()` 轉，我們用 `float()` 轉，結果相同。

## 步驟 2：兩個回答

### 程式碼

作者（`step2_vqa_generation/diagnosis_vqa.py`）：

```python
example_human = HumanMessagePromptTemplate.from_template("{input}")
example_ai = AIMessagePromptTemplate.from_template("{output}")     # 這裡是 AI 訊息，和 1a 不同
...
model = ChatOpenAI(model=model_name, reasoning_effort="minimal", verbosity="low",
                   max_retries=2, timeout=30)
...
# main 迴圈：和 1a 一樣，每一則 HumanMessage 都附上目前這張圖
```

本實驗：

```python
def answers_msgs(img, cap, q, k=5):
    m = [{"role": "system", "content": SYS_ANSWERS}]
    for c, qq, out in ANS_SHOTS[:k]:
        m += [{"role": "user", "content": ANS_USER.format(c=c, q=qq)},
              {"role": "assistant", "content": json.dumps(out)}]
    return m + [user_msg(ANS_USER.format(c=cap, q=q), img)]       # 只有最後一則附圖
...
r = chat(ans_role, answers_msgs(img, cap, q), "answers", json_mode=True)   # 溫度 0
```

### 輸出

```text
--- authors (langchain-openai 0.0.5): params={'model': 'gpt-5-nano', 'n': 1, 'temperature': 0.7,
                                              'reasoning_effort': 'minimal', 'verbosity': 'low'}
--- authors (langchain-openai 0.3):   params={'model': 'gpt-5-nano', 'reasoning_effort': 'minimal', 'verbosity': 'low'}
    messages=12  images=6
    [0] system    img=0  You are an agricultural visual question answering assistant. Based on …
    [1] user      img=1  Background(image_caption): Apple leaf exhibiting Alternaria blotch. Sm…
    [2] assistant img=0  {"answer1": "This is an apple leaf affected by Alternaria Blotch. Key …
    [3] user      img=1  Background(image_caption): Tomato leaf affected by Spider Mites. Fine,…
    [4] assistant img=0  {"answer1": "This is a tomato leaf affected by Spider Mites. Key sympt…
    [5] user      img=1  Background(image_caption): Tomato leaf with Late Blight. Irregular, wa…
    [6] assistant img=0  {"answer1": "No, this is a tomato leaf affected by Late Blight. Key sy…
    [7] user      img=1  Background(image_caption): Tomato leaf with Late Blight. Irregular, wa…
    [8] assistant img=0  {"answer1": "This image shows a tomato leaf affected by Late Blight. K…
    [9] user      img=1  Background(image_caption): Grape leaf showing Leaf Blight. Numerous sm…
    [10] assistant img=0  {"answer1": "No, this is not an apple leaf and it is not healthy. This…
    [11] user      img=1  Background(image_caption): DEMO CAPTION: The leaf shows many small pur…
--- ours: params={'model': 'qwen3-vl:8b-instruct', 'temperature': 0.0, 'max_tokens': 800,
                  'response_format': {'type': 'json_object'}}
    messages=12  images=1
    [1] user      img=0  Background(image_caption): Apple leaf exhibiting Alternaria blotch. Sm…
    ...
    [11] user      img=1  Background(image_caption): DEMO CAPTION: The leaf shows many small pur…
```

系統提示詞的差異和 1a 一樣，只在格式說明（作者是 ```` ```json ```` schema，我們是一句話加 JSON 模式）。範例第 2、3、4 則的描述有不換行連字號的差異。

### 差在哪裡

1. **圖片數量：6 張對 1 張。** 這是最可能改變結果的差異。作者的程式讓模型看到 5 次「目前這張草莓葉」，每次配著「Apple leaf exhibiting Alternaria blotch」「Tomato leaf affected by Spider Mites」等描述，以及說它是蘋果、番茄、葡萄的標準答案。也就是說，範例在教模型「不管圖長什麼樣，都照描述裡的名稱回答」。我們的範例是純文字，模型只在最後一題看到圖。我們量到的「範例數量」效果（Qwen3-VL 8B 加 3 個範例，作物準確率少 11 個百分點），在作者的組法下可能更大，也可能不同【推論，未實測】。
2. **溫度。** 作者沒有設溫度：
   - 用作者鎖定的 `langchain-openai==0.0.5`，LangChain 會送出它的預設值 0.7。
   - 用新版（0.3），GPT-5 系列不會送溫度，由 API 用預設值。
   - 論文說 Qwen-VL-Chat 用溫度 0.5，程式碼裡沒有這個設定。
   - 我們用溫度 0。

   GPT-5 系列的 API 只接受預設溫度，所以照作者鎖定的版本跑 GPT-5-Nano，請求可能會被拒絕；作者實際用的 LangChain 可能比 `requirements.txt` 寫的新【推論，未實測】。
3. **`reasoning_effort`、`verbosity`。** 只對 GPT-5 有效。我們的回答模型是 Qwen3-VL，本來就沒有這兩個參數。
4. **範例答案的角色在這一步是一致的**（兩邊都是 assistant），和 1a 不同。

## 步驟 3：評審

### 程式碼

作者（`step3_answer_selection/diagnosis_judge.py`）：

```python
example_messages.append(HumanMessage(content=example["input"]))
example_messages.append(AIMessage(content=example["output"]))
...
chain = chat_prompt | ChatOpenAI(model=model_name, temperature=0) | StrOutputParser()
...
# 解析失敗時的備援
choice_match = re.search(r'(?i)choice.*?[12]|(?i)select.*?[12]|[12](?=\D*$)', response)
...
return 1, "Default selection - could not determine choice", 0, 0
```

本實驗：

```python
choice = j.get("choice")
if choice not in (1, 2, "1", "2"):
    m = re.search(r"choice\D*([12])", r["text"]); choice = int(m.group(1)) if m else 1
```

### 輸出

```text
--- authors (langchain-openai 0.0.5): params={'model': 'gpt-5-mini', 'n': 1, 'temperature': 0.0}
--- authors (langchain-openai 0.3):   params={'model': 'gpt-5-mini'}
    messages=8  images=0
--- ours: params={'model': 'gemini-3.5-flash-lite', 'temperature': 0.0, 'max_tokens': 800,
                  'response_format': {'type': 'json_object'}}
    messages=8  images=0
    system prompt: identical
```

### 差在哪裡

- 8 則訊息逐字相同，包括系統提示詞和 3 個範例。作者的系統提示詞用 `{{ }}` 跳脫大括號，LangChain 展開後就是我們的單一大括號。
- 溫度：作者寫了 `temperature=0`。新版 LangChain 碰到 GPT-5 系列會把它拿掉，所以論文說的「評審溫度 0」在 GPT-5-mini 上可能沒有真的送出。作者程式的預設模型是 `gpt-4`，那時溫度 0 會送出。
- 備援解析：作者的正規式最後一段 `[12](?=\D*$)` 會抓整段回覆最後出現的 1 或 2；我們只找 `choice` 後面的數字。只有模型沒照 JSON 格式回答時才會用到，我們又開了 JSON 模式，所以影響很小。
- 作者另外記錄 `answer1_score`，把 `total` 也加進去，分數會變成兩倍。這只寫進紀錄，不影響選哪個回答。

## 對結果的意思

- P1 的正確說法是「作者的 prompt，加上我們自己的組法」，不是逐位元重現作者程式。
- 影響最大的是**每則訊息都附圖**（1a 附 7 張、步驟 2 附 6 張）。它會改變範例的作用，也會讓成本更高：作者的組法每題多送 11 張圖，我們算出的 P1 論文價（0.00235 美元）是低估的。論文表 1 的 0.00142 美元比我們的估計還低，這表示論文的實驗可能不是用這份程式碼跑的【推論】。
- 其次是 1a 的取樣參數和範例角色，會影響描述的寫法。
- 打分、重寫、評審三步和作者幾乎一樣，[`PAPER_COMPARISON.md`](PAPER_COMPARISON.md) 中「重寫比例 79%」「評審效果大小一致」的比較不受影響。
- 要確認這些差異的程度，可以在 notebook 加一個完全照作者組法的設定（每則 user 訊息附圖、1a 的範例答案用 user 角色、作者的取樣參數和格式說明），和 P1 在同樣的 100 題上做配對比較。目前還沒有做。
