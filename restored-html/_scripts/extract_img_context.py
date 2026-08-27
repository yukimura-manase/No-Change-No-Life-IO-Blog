#!/usr/bin/env python3
"""復元 HTML から画像と、その画像が置かれた文脈（直前の見出し・段落）を抽出する。

出力: img_context.json
  { カテゴリkey: [ {file, title, date, idx, rel, caption, head, before[], after} ] }
"""
import html as htmllib
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HTML_DIR = os.path.join(ROOT, "restored-html")
SCRIPTS = os.path.join(HTML_DIR, "_scripts")
OUT = os.path.join(SCRIPTS, "img_context.json")

TAG_RE = re.compile(r"<[^>]+>")
# article 本文を、ブロック要素単位で順に走査する
BLOCK_RE = re.compile(
    r"<(h[23])\b[^>]*>(.*?)</\1>"          # 1,2: 見出し
    r"|<p\b[^>]*>(.*?)</p>"                # 3: 段落
    r"|<(?:ul|ol)\b[^>]*>(.*?)</(?:ul|ol)>"  # 4: リスト
    r"|<figure\b[^>]*>(.*?)</figure>"      # 5: figure
    r"|<pre\b[^>]*>(.*?)</pre>",           # 6: コード
    re.S | re.I,
)
IMG_RE = re.compile(r"<img\b[^>]*>", re.I)
SRC_RE = re.compile(r'src="([^"]+)"', re.I)
ALT_RE = re.compile(r'alt="([^"]*)"', re.I)
CAP_RE = re.compile(r"<figcaption\b[^>]*>(.*?)</figcaption>", re.S | re.I)
LI_RE = re.compile(r"<li\b[^>]*>(.*?)</li>", re.S | re.I)


def text(s):
    return re.sub(r"\s+", " ", htmllib.unescape(TAG_RE.sub("", s))).strip()


# 本文としての価値が低い定型段落（挨拶・宣伝・リンク誘導）
NOISE = re.compile(
    r"^(こんにちは|今回は、?$|それでは|以上、?|最後までお読み|参考|参考文献|関連記事|"
    r"シェアして|Twitter|ブログ|ポチッと|ランキング|スポンサー|広告)"
)


def useful(t):
    if not t or len(t) < 6:
        return False
    if NOISE.match(t):
        return False
    if t.startswith("こんにちは") or "まさにょん" in t and len(t) < 60:
        return False
    return True


def parse_article(path):
    """本文をブロック列に変換して返す。"""
    doc = open(path, encoding="utf-8", errors="replace").read()
    m = re.search(r"<article\b[^>]*>(.*?)</article>", doc, re.S | re.I)
    body = m.group(1) if m else doc
    blocks = []
    for mo in BLOCK_RE.finditer(body):
        if mo.group(1):
            blocks.append(("head", text(mo.group(2)), mo.group(1).lower()))
        elif mo.group(3) is not None:
            blocks.append(("p", text(mo.group(3)), ""))
        elif mo.group(4) is not None:
            items = [text(x) for x in LI_RE.findall(mo.group(4))]
            blocks.append(("list", " / ".join(i for i in items if i), ""))
        elif mo.group(5) is not None:
            blocks.append(("fig", mo.group(5), ""))
        elif mo.group(6) is not None:
            blocks.append(("pre", "", ""))
    return blocks


def images_of(fname):
    path = os.path.join(HTML_DIR, fname)
    if not os.path.exists(path):
        return []
    blocks = parse_article(path)
    out, seen = [], set()
    for i, (kind, val, lvl) in enumerate(blocks):
        if kind != "fig":
            continue
        cap = CAP_RE.search(val)
        cap = text(cap.group(1)) if cap else ""
        # 直前の見出し
        head = ""
        for j in range(i - 1, -1, -1):
            if blocks[j][0] == "head":
                head = blocks[j][1]
                break
        # 直前の段落・リスト（見出しをまたがない範囲で最大 2 件）
        before = []
        for j in range(i - 1, -1, -1):
            k, v, _ = blocks[j]
            if k == "head":
                break
            if k in ("p", "list") and useful(v):
                before.insert(0, v)
                if len(before) == 2:
                    break
            if k == "fig" and before:
                break
        # 直後の段落（1 件）
        after = ""
        for j in range(i + 1, len(blocks)):
            k, v, _ = blocks[j]
            if k in ("head", "fig", "pre"):
                break
            if k in ("p", "list") and useful(v):
                after = v
                break
        for tag in IMG_RE.findall(val):
            src = SRC_RE.search(tag)
            if not src:
                continue
            src = src.group(1)
            if not src.startswith("../wp-content/uploads/"):
                continue
            rel = os.path.normpath(os.path.join("restored-html", src))
            if rel in seen or not os.path.exists(os.path.join(ROOT, rel)):
                continue
            seen.add(rel)
            alt = ALT_RE.search(tag)
            alt = htmllib.unescape(alt.group(1)).strip() if alt else ""
            out.append({
                "rel": rel, "caption": cap or alt, "head": head,
                "before": before, "after": after,
            })
    return out


def main():
    cat = json.load(open(os.path.join(SCRIPTS, "categorized.json"), encoding="utf-8"))
    res = {}
    for key, arts in cat.items():
        rows = []
        for a in arts:
            for n, im in enumerate(images_of(a["file"])):
                rows.append(dict(file=a["file"], title=a["title"].replace("&amp;", "&"),
                                 date=a["date"], sub=a.get("sub", ""), idx=n, **im))
        res[key] = rows
        print(f"{key:11s} {len(rows):3d} 点 / {len(set(r['file'] for r in rows)):3d} 記事")
    json.dump(res, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("total", sum(len(v) for v in res.values()))


if __name__ == "__main__":
    main()
