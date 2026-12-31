"""高科iAI 轉接站：Colab 連不上學校伺服器時，讓 Colab 的請求經過這台電腦轉送。

用法（在專案根目錄）：
    python experiments/iai_relay.py

它會在本機開一個轉接站，再用 cloudflared 的免費臨時通道接到網路上，最後印出一串網址。
把那串網址放進 Colab Secrets 的 IAI_BASE_URL，重新執行 notebook 即可。
實驗跑完前不要關掉這個視窗；按 Ctrl+C 結束。每次重開網址都會變，要重新貼。

- 這台電腦只轉送請求，不跑模型，也不存 API key（key 由 Colab 帶在請求裡）。
- 網址裡有一段隨機密碼，只有路徑開頭是這段密碼的請求才會轉送，其他一律回 404。
- 只轉送到 https://www.iai.nkust.edu.tw/aihub/v1/，不會轉到其他網站。
- 需要 cloudflared：scoop install cloudflared，或 winget install Cloudflare.cloudflared。
"""
import http.client
import os
import re
import secrets
import shutil
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

UPSTREAM_HOST = "www.iai.nkust.edu.tw"
UPSTREAM_PREFIX = "/aihub/v1"
PORT = int(os.environ.get("IAI_RELAY_PORT", "8787"))
TOKEN = secrets.token_urlsafe(18)
PREFIX = f"/{TOKEN}{UPSTREAM_PREFIX}"

# 不轉給學校的標頭：連線相關的，以及 Cloudflare 加上的來源資訊
DROP_REQ = {"host", "content-length", "connection", "accept-encoding", "keep-alive",
            "proxy-connection", "te", "trailer", "transfer-encoding", "upgrade"}
DROP_RESP = {"content-length", "connection", "transfer-encoding", "keep-alive"}


class Relay(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def _forward(self):
        if not self.path.startswith(PREFIX + "/") and self.path != PREFIX:
            self.send_response(404)
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        path = self.path[len(PREFIX) - len(UPSTREAM_PREFIX):]   # 去掉密碼，留下 /aihub/v1/...
        n = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(n) if n else None
        headers = {k: v for k, v in self.headers.items()
                   if k.lower() not in DROP_REQ and not k.lower().startswith(("cf-", "x-forwarded", "cdn-"))}
        t0 = time.time()
        try:
            conn = http.client.HTTPSConnection(UPSTREAM_HOST, timeout=300)
            conn.request(self.command, path, body=body, headers=headers)
            resp = conn.getresponse()
            data = resp.read()
            status, resp_headers = resp.status, resp.getheaders()
            conn.close()
        except Exception as e:
            data = f'{{"error": "relay could not reach iAI: {type(e).__name__}"}}'.encode()
            status, resp_headers = 502, [("Content-Type", "application/json")]
        self.send_response(status)
        for k, v in resp_headers:
            if k.lower() not in DROP_RESP:
                self.send_header(k, v)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
        print(f"{time.strftime('%H:%M:%S')} {self.command} {path} → {status}  {time.time() - t0:.1f}s", flush=True)

    do_GET = do_POST = _forward

    def log_message(self, *args):   # 預設的紀錄會印出完整路徑（含密碼），關掉
        pass


def find_cloudflared():
    exe = shutil.which("cloudflared")
    if exe:
        return exe
    guess = os.path.expanduser(r"~\scoop\shims\cloudflared.exe")
    return guess if os.path.exists(guess) else None


def main():
    exe = find_cloudflared()
    if not exe:
        sys.exit("找不到 cloudflared，請先安裝：scoop install cloudflared")
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Relay)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    print(f"轉接站已在本機 127.0.0.1:{PORT} 啟動，正在建立通道……", flush=True)

    tunnel = subprocess.Popen([exe, "tunnel", "--no-autoupdate", "--url", f"http://127.0.0.1:{PORT}"],
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                              encoding="utf-8", errors="replace")
    url = None
    try:
        for line in tunnel.stdout:
            if url is None:
                m = re.search(r"https://[a-z0-9-]+\.trycloudflare\.com", line)
                if m:
                    url = m.group(0)
                    print("\n把下面這串貼到 Colab Secrets 的 IAI_BASE_URL（每次重開都會變）：\n")
                    print(f"    {url}{PREFIX}\n")
                    print("通道大約要 10～30 秒才能連上。實驗跑完前不要關掉這個視窗，按 Ctrl+C 結束。\n", flush=True)
            elif ("ERR" in line or "error" in line.lower()) and "cert.pem" not in line:   # 臨時通道不需要 cert.pem，這行可忽略
                print("[cloudflared]", line.strip(), flush=True)
        print("cloudflared 結束了，轉接站停止。", flush=True)
    except KeyboardInterrupt:
        print("\n結束轉接站。")
    finally:
        tunnel.terminate()
        server.shutdown()


if __name__ == "__main__":
    main()
