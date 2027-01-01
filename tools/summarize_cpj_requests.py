# 把 dump_cpj_requests.py 的輸出整理成逐則訊息的摘要，並列出 system prompt 和其他訊息的文字差異。
# 用法：python tools/summarize_cpj_requests.py requests.json
import json, sys, difflib
P = json.load(open(sys.argv[1], encoding="utf-8"))

def parts(m):
    c = m["content"]
    if isinstance(c, str):
        return c, 0, 0
    t = "".join(p.get("text", "") for p in c if p.get("type") == "text")
    imgs = [p["image_url"]["url"] for p in c if p.get("type") == "image_url"]
    return t, len(imgs), sum(len(u) for u in imgs)

def short(t, n=70):
    t = t.replace("\n", "⏎")
    return t if len(t) <= n else t[:n] + "…"

for step in ["caption", "cap_score", "rewrite", "answers", "judge"]:
    print(f"\n################ {step} ################")
    for side in ["authors", "ours"]:
        p = P[side][step]
        params = {k: v for k, v in p.items() if k not in ("messages",)}
        msgs = p["messages"]
        nimg = sum(parts(m)[1] for m in msgs)
        kb = sum(parts(m)[2] for m in msgs) // 1024
        print(f"--- {side}: params={params}")
        print(f"    messages={len(msgs)}  images={nimg}  image_base64≈{kb} KB")
        for i, m in enumerate(msgs):
            t, n, _ = parts(m)
            print(f"    [{i}] {m['role']:9s} img={n}  {short(t)}")
    # system prompt 差異
    sa = parts(P["authors"][step]["messages"][0])[0].splitlines()
    so = parts(P["ours"][step]["messages"][0])[0].splitlines()
    d = [l for l in difflib.unified_diff(sa, so, "authors", "ours", lineterm="", n=0)]
    print("    system prompt diff:" if d else "    system prompt: identical")
    for l in d: print("      " + l)
    # 其他訊息的文字差異（不含圖）
    ma, mo = P["authors"][step]["messages"], P["ours"][step]["messages"]
    if len(ma) == len(mo):
        for i in range(1, len(ma)):
            ta, to = parts(ma[i])[0], parts(mo[i])[0]
            if ta != to or ma[i]["role"] != mo[i]["role"]:
                print(f"    msg[{i}] differs: role {ma[i]['role']}→{mo[i]['role']}; text same={ta==to}")
                if ta != to:
                    for l in difflib.unified_diff(ta.splitlines(), to.splitlines(), lineterm="", n=0):
                        print("        " + l[:160])
