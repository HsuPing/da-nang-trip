#!/usr/bin/env python3
"""行程頁靜態檢查。用法：python3 .claude/skills/verify/check.py [index.html]
全過 exit 0，有問題列出行號並 exit 1。只用標準函式庫，JS 語法檢查需要 node。"""
import re, subprocess, sys, tempfile
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

page = Path(sys.argv[1] if len(sys.argv) > 1 else "index.html")
html = page.read_text(encoding="utf-8")
errors = []
VOID = set("area base br col embed hr img input link meta source track wbr".split())


def fail(line, msg):
    errors.append(f"  {page}:{line}  {msg}")


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack, self.ids, self.hrefs, self.srcs = [], [], [], []
        self.scripts, self.in_script = [], False

    def handle_starttag(self, tag, attrs):
        a, line = dict(attrs), self.getpos()[0]
        if "id" in a: self.ids.append((a["id"], line))
        if tag == "a" and a.get("href"): self.hrefs.append((a["href"], line, a))
        if tag == "img": self.srcs.append((a.get("src", ""), line, a))
        if tag == "script" and "src" not in a:
            self.scripts.append([line, ""]); self.in_script = True
        if tag not in VOID: self.stack.append((tag, line))

    def handle_startendtag(self, tag, attrs):  # SVG 的 <path/>
        pass

    def handle_data(self, data):
        if self.in_script: self.scripts[-1][1] += data

    def handle_endtag(self, tag):
        if tag == "script": self.in_script = False
        if self.stack and self.stack[-1][0] == tag: self.stack.pop()
        else:
            fail(self.getpos()[0], f"</{tag}> 沒對上，目前開著的是 {self.stack[-1] if self.stack else '無'}")


def pb_ok(data):
    """Google Maps 的 data=!4m6!3m5… ：NmK 代表後面 K 個欄位屬於它，數量不對會開到空白店家。"""
    left = []
    for t in data.strip("!").split("!"):
        left = [n - 1 for n in left]
        if any(n < 0 for n in left): return False
        while left and left[-1] == 0: left.pop()
        m = re.fullmatch(r"\d+m(\d+)", t)
        if m: left.append(int(m[1]))
        if left and left[-1] == 0: left.pop()
    return not left


p = Page(); p.feed(html); p.close()
for tag, line in p.stack: fail(line, f"<{tag}> 沒有關閉")

ids = [i for i, _ in p.ids]
for i, n in Counter(ids).items():
    if n > 1: fail(next(l for x, l in p.ids if x == i), f"id 重複：{i}")

maps = 0
for href, line, a in p.hrefs:
    if href.startswith("#"):
        if href[1:] not in ids: fail(line, f"頁內連結沒有目標：{href}")
        continue
    if a.get("target") == "_blank" and "noopener" not in a.get("rel", ""): fail(line, f"缺 rel=noopener：{href[:60]}")
    if re.search(r"google\.[a-z.]+/maps|maps\.app\.goo\.gl|goo\.gl/maps", href):
        maps += 1
        data = re.search(r"/data=([^?]+)", href)
        if "/maps/place/" not in href: fail(line, f"不是店家頁連結：{href[:80]}")
        elif not re.search(r"!1s0x[0-9a-f]+:0x[0-9a-f]+", href) or not re.search(r"!3d-?[\d.]+!4d-?[\d.]+", href):
            fail(line, f"缺店家 ID 或座標，地圖抓不到：{href[:80]}")
        elif not data or not pb_ok(data[1]): fail(line, f"data= 欄位數不對，會開到空白店家：{href[:80]}")

for src, line, a in p.srcs:
    if not src.startswith(("http", "data:")) and not (page.parent / src).is_file(): fail(line, f"圖片不存在：{src}")
    if not a.get("alt"): fail(line, f"圖片缺 alt：{src}")

prices = 0
for m in re.finditer(r"<b>([\d,]+)₫</b>(?:(?!</li>).)*?data-vnd=\"(\d+)\"", html):
    prices += 1
    if m[1].replace(",", "") != m[2]: fail(html[:m.start()].count("\n") + 1, f"價格 {m[1]} 和 data-vnd={m[2]} 不一致")

for line, code in p.scripts:
    with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8") as f:
        f.write(code); f.flush()
        r = subprocess.run(["node", "--check", f.name], capture_output=True, text=True)
    if r.returncode: fail(line, "JS 語法錯誤：" + " / ".join(r.stderr.strip().splitlines()[1:5]))

for pat, what in ((r"[\w.+-]+@[\w-]+\.[a-z]{2,}", "email"), (r"\b(?:\d{4}[ -]){3}\d{4}\b", "卡號"),
                  (r"gh[pousr]_\w{20,}|AKIA\w{16}|sk-[\w-]{20,}|-----BEGIN", "金鑰")):
    for m in re.finditer(pat, html): fail(html[:m.start()].count("\n") + 1, f"疑似{what}，這是公開頁面")
for m in re.finditer(r"\bconsole\.(log|debug)\(|\bdebugger\b", html): fail(html[:m.start()].count("\n") + 1, f"殘留 debug：{m[0]}")

print(f"檢查 {maps} 個地圖連結、{len(p.srcs)} 張圖、{prices} 個價格、{len(p.scripts)} 段 JS")
if errors: print(f"❌ {len(errors)} 個問題"); print("\n".join(errors)); sys.exit(1)
print("✅ 全部通過")
