# 用作者 repo 和本實驗 notebook 各自的程式，組出 CPJ 每一步「真正送給 API 的 request」，存成 JSON。
# 不呼叫任何模型。說明見 experiments/CODE_VS_AUTHORS.md。
# 用法（作者鎖定的版本：pip install "langchain==0.1.0" "langchain-openai==0.0.5" "httpx<0.28" retry tqdm tenacity aiohttp pillow）：
#   python tools/dump_cpj_requests.py <作者 repo，commit f9abd8f> experiments/agri_cpj_bench.ipynb requests.json
import sys, os, json, re, base64, io

AUTH, NB, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
IMG = os.path.join(AUTH, "_data", "cddm", "images", "Strawberry,Leaf Scorch", "plant_481.jpg")
QUESTION = "Is this peach leaf healthy? "
CAPTION = "DEMO CAPTION: The leaf shows many small purple-brown spots that merge into larger scorched areas."
A1, A2 = "DEMO ANSWER 1", "DEMO ANSWER 2"

def src(path, stop):
    s = open(path, encoding="utf-8").read()
    return s.split(stop)[0] if stop else s

# ---------------- 作者這邊：直接執行作者的原始碼 ----------------
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
def payload(model, messages):
    if hasattr(model, "_get_request_payload"):
        return model._get_request_payload(messages)
    md, params = model._create_message_dicts(messages, None)   # langchain-openai 0.0.x
    return dict(params, messages=md)

def authors():
    out = {}
    os.environ["OPENAI_API_KEY"] = "x"
    with open(IMG, "rb") as f:
        image_data = base64.b64encode(f.read()).decode("utf-8")   # 作者：原檔直接 base64

    # 1a 寫描述：caption_generation.py（模組層會建 model，照跑）
    g = {}
    sys.argv = ["x", "--input", "in.json", "--output", "out.json"]
    exec(src(os.path.join(AUTH, "step1_caption_generation and refinement", "caption_generation.py"),
             "# ========== JSON Repair Function"), g)
    text_messages = g["chat_prompt"].format_messages(format_instructions=g["format_instructions"])
    messages = []                                   # ↓ 照抄作者 main 迴圈
    for msg in text_messages:
        if isinstance(msg, HumanMessage):
            messages.append(HumanMessage(content=[
                {"type": "text", "text": str(msg.content)},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{image_data}"}}]))
        else:
            messages.append(msg)
    out["caption"] = payload(g["model"], messages)

    # 1b 打分 / 1c 重寫：caption_judge_optimize.py
    g = {}
    exec(src(os.path.join(AUTH, "step1_caption_generation and refinement", "caption_judge_optimize.py"),
             "# ========== Initialize Model"), g)
    model = ChatOpenAI(model="YOUR_MODEL_NAME", temperature=0, max_retries=3, timeout=30)
    out["cap_score"] = payload(model, g["evaluation_prompt"].format_messages(
        caption_text=CAPTION, format_instructions=g["evaluation_format_instructions"]))
    out["rewrite"] = payload(model, g["optimization_prompt"].format_messages(
        caption_text=CAPTION, suggestions="DEMO SUGGESTIONS"))

    # 2 兩個回答：diagnosis_vqa.py
    g = {}
    exec(src(os.path.join(AUTH, "step2_vqa_generation", "diagnosis_vqa.py"),
             "# ========== Model variable"), g)
    model = ChatOpenAI(model="gpt-5-nano", reasoning_effort="minimal", verbosity="low", max_retries=2, timeout=30)
    text_messages = g["chat_prompt"].format_messages(image_caption=CAPTION, question=QUESTION,
                                                     format_instructions=g["format_instructions"])
    messages = []                                   # ↓ 照抄作者 main 迴圈
    for msg in text_messages:
        if isinstance(msg, HumanMessage):
            messages.append(HumanMessage(content=[
                {"type": "text", "text": str(msg.content)},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{image_data}"}}]))
        else:
            messages.append(msg)
    out["answers"] = payload(model, messages)

    # 3 評審：diagnosis_judge.py
    g = {}
    exec(src(os.path.join(AUTH, "step3_answer_selection", "diagnosis_judge.py"),
             "# ========== Chain variable"), g)
    model = ChatOpenAI(model="gpt-5-mini", temperature=0)
    out["judge"] = payload(model, g["chat_prompt"].format_messages(
        question=QUESTION, image_caption=CAPTION, answer1=A1, answer2=A2))
    return out

# ---------------- 我們這邊：執行 notebook 的 cell 13、15 ----------------
def ours():
    nb = json.load(open(NB, encoding="utf-8"))
    cells = ["".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code"]
    g = {"json": json, "re": re}
    from PIL import Image
    IMG_MAX_SIDE = 768
    def img_to_data_url(path):                     # 照抄 notebook cell 7
        im = Image.open(path).convert("RGB")
        im.thumbnail((IMG_MAX_SIDE, IMG_MAX_SIDE))
        buf = io.BytesIO(); im.save(buf, "JPEG", quality=90)
        return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    def user_msg(text, img_path=None):
        if img_path is None:
            return {"role": "user", "content": text}
        return {"role": "user", "content": [
            {"type": "image_url", "image_url": {"url": img_to_data_url(img_path)}},
            {"type": "text", "text": text}]}
    g.update(user_msg=user_msg, TAU=8)
    for c in cells:
        if c.startswith("# ---------- A. 寫描述") or c.startswith("def caption_msgs"):
            exec(c, g)
    def kw(model, messages, temperature=0.0, json_mode=False, max_tokens=800):   # 照 chat() 組參數
        k = dict(model=model, messages=messages, temperature=temperature, max_tokens=max_tokens)
        if json_mode: k["response_format"] = {"type": "json_object"}
        return k
    S, Q = "gemini-3.5-flash-lite", "qwen3-vl:8b-instruct"
    out = {}
    out["caption"] = kw(S, g["caption_msgs"](IMG), temperature=0.1, json_mode=True)
    out["cap_score"] = kw(S, [{"role": "system", "content": g["SYS_CAPJUDGE"]},
                              user_msg(g["CAPJUDGE_USER"].format(c=CAPTION))], json_mode=True)
    out["rewrite"] = kw(S, [{"role": "system", "content": g["SYS_REWRITE"]},
                            user_msg(g["REWRITE_USER"].format(c=CAPTION, s="DEMO SUGGESTIONS"))])
    out["answers"] = kw(Q, g["answers_msgs"](IMG, CAPTION, QUESTION), json_mode=True)
    out["judge"] = kw(S, g["judge_msgs"](QUESTION, CAPTION, A1, A2, False), json_mode=True)
    return out

def to_jsonable(o):
    return json.loads(json.dumps(o, default=lambda x: getattr(x, "model_dump", lambda: str(x))()))

res = {"authors": to_jsonable(authors()), "ours": to_jsonable(ours())}
json.dump(res, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("saved", OUT)
