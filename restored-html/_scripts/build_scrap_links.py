#!/usr/bin/env python3
"""Zenn スクラップ用に「GitHub リンク付き索引」と「図版ギャラリー」の markdown を生成する。

- 索引コメント: 各記事タイトルを GitHub 上の復元 HTML へリンクする
- 図版コメント: 記事内の画像を raw.githubusercontent.com 経由で埋め込む
出力: scrap_link_payload.json
"""
import html as htmllib
import json
import os
import re
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HTML_DIR = os.path.join(ROOT, "restored-html")
SCRIPTS = os.path.join(HTML_DIR, "_scripts")
OUT = os.path.join(SCRIPTS, "scrap_link_payload.json")

REPO = "yukimura-manase/No-Change-No-Life-IO-Blog"
REPO_URL = f"https://github.com/{REPO}"
BLOB = f"{REPO_URL}/blob/master/restored-html/"
RAW = f"https://raw.githubusercontent.com/{REPO}/master/"

# scrap_meta.py と同じカテゴリ日本語名
JP = {
    "jsarray": "JavaScript の配列・オブジェクト操作",
    "jslang": "JavaScript の言語機能（正規表現・日付・非同期・例外処理・文字列ほか）",
    "jsdom": "JavaScript の DOM 操作・ブラウザ API",
    "typescript": "TypeScript の型システム",
    "react": "React / Next.js とその周辺ライブラリ",
    "vue": "Vue / Nuxt.js",
    "php": "PHP・Laravel・Concrete5 (ConcreteCMS)",
    "python": "Python",
    "docker": "Docker による環境構築",
    "htmlcss": "HTML / CSS の実装",
    "db": "データベースと SQL",
    "linux": "Linux・Shell・Mac の開発コマンド",
    "devtools": "Git・GitHub・Node.js・npm・VSCode などの開発環境ツール",
    "web": "Web 開発の基礎（HTTP・Apache・画像フォーマットほか）",
    "leaflet": "地図ライブラリ Leaflet",
    "mind": "エンジニアの思考法・キャリア・習慣化",
}
JS_NOTE = ("JavaScript 系のナレッジは「配列・オブジェクト操作」「言語機能」"
           "「DOM 操作・ブラウザ API」の 3 つのスクラップに分割しています。")

FIG_RE = re.compile(r"<figure\b[^>]*>(.*?)</figure>", re.S | re.I)
IMG_RE = re.compile(r"<img\b[^>]*>", re.I)
SRC_RE = re.compile(r'src="([^"]+)"', re.I)
ALT_RE = re.compile(r'alt="([^"]*)"', re.I)
CAP_RE = re.compile(r"<figcaption\b[^>]*>(.*?)</figcaption>", re.S | re.I)
HEAD_RE = re.compile(r"<h([23])\b[^>]*>(.*?)</h\1>", re.S | re.I)
TAG_RE = re.compile(r"<[^>]+>")


def text(s):
    return htmllib.unescape(TAG_RE.sub("", s)).strip().replace("\n", " ")


def blob_url(fname):
    return BLOB + urllib.parse.quote(fname)


def raw_url(rel):
    return RAW + urllib.parse.quote(rel)


def extract_images(fname):
    """記事内のローカル画像を (相対パス, キャプション, 直前の見出し) で返す。"""
    path = os.path.join(HTML_DIR, fname)
    if not os.path.exists(path):
        return []
    doc = open(path, encoding="utf-8", errors="replace").read()

    # 直前の見出しを引くため、位置つきで見出しを収集
    heads = [(m.start(), text(m.group(2))) for m in HEAD_RE.finditer(doc)]

    def head_before(pos):
        cur = ""
        for p, t in heads:
            if p < pos:
                cur = t
            else:
                break
        return cur

    seen, out = set(), []
    # figure 単位（figcaption を拾える）
    blocks = [(m.start(), m.group(1)) for m in FIG_RE.finditer(doc)]
    for pos, inner in blocks:
        cap = CAP_RE.search(inner)
        cap = text(cap.group(1)) if cap else ""
        for tag in IMG_RE.findall(inner):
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
            out.append({"rel": rel, "caption": cap or alt, "head": head_before(pos)})
    # figure の外にある img
    for m in IMG_RE.finditer(doc):
        src = SRC_RE.search(m.group(0))
        if not src or not src.group(1).startswith("../wp-content/uploads/"):
            continue
        rel = os.path.normpath(os.path.join("restored-html", src.group(1)))
        if rel in seen or not os.path.exists(os.path.join(ROOT, rel)):
            continue
        seen.add(rel)
        alt = ALT_RE.search(m.group(0))
        alt = htmllib.unescape(alt.group(1)).strip() if alt else ""
        out.append({"rel": rel, "caption": alt, "head": head_before(m.start())})
    return out


def build():
    cat = json.load(open(os.path.join(SCRIPTS, "categorized.json"), encoding="utf-8"))
    payload = {}
    for key, arts in cat.items():
        imgs_of = {a["file"]: extract_images(a["file"]) for a in arts}
        n_img = sum(len(v) for v in imgs_of.values())
        n_art_img = sum(1 for v in imgs_of.values() if v)

        # --- 概要コメント ---
        intro = [
            f"このスクラップは、クローズした個人ブログ **「No Change No Life I/O」**"
            f"（masanyon.com、2022〜2024 年運営）の記事アーカイブから、**{JP[key]}** に関する"
            f"ナレッジを整理したものです。",
            "",
            f"- 対象記事: **{len(arts)} 本**",
            "- 要点チートシートは元記事の本文から再利用価値の高い部分を抽出したものです",
            f"- 元記事の全文は GitHub のアーカイブリポジトリ "
            f"[{REPO}]({REPO_URL}) に復元 HTML として保存しています。"
            f"「収録記事インデックス」の各タイトルから、該当記事の復元 HTML へ直接リンクしています",
            "",
            "### このスクラップのコメント構成",
            "",
            "1. 概要（このコメント）",
            "2. 要点チートシート",
            "3. 収録記事インデックス（GitHub の復元 HTML へのリンク付き）",
        ]
        if n_img:
            intro.append(f"4. 記事内の図版（{n_art_img} 記事 / {n_img} 点）")
        if key in ("jsarray", "jslang", "jsdom"):
            intro += ["", JS_NOTE]
        intro_md = "\n".join(intro) + "\n"

        # --- 索引コメント ---
        subs = {}
        for a in arts:
            subs.setdefault(a["sub"], []).append(a)
        lines = [
            "## 収録記事インデックス",
            "",
            f"各タイトルのリンク先は、GitHub のアーカイブリポジトリ [{REPO}]({REPO_URL}) に"
            "保存した復元 HTML です。`🖼` は記事内の図版の点数を表します。",
            "",
        ]
        for sub, items in subs.items():
            if len(subs) > 1:
                lines += [f"### {sub}（{len(items)} 本）", ""]
            for a in items:
                t = a["title"].replace("&amp;", "&").replace("[", r"\[").replace("]", r"\]")
                mark = f"｜🖼 {len(imgs_of[a['file']])}" if imgs_of[a["file"]] else ""
                lines.append(f"- {a['date']}｜[{t}]({blob_url(a['file'])}){mark}")
            lines.append("")
        index_md = "\n".join(lines).rstrip() + "\n"

        # --- 図版コメント ---
        gallery_md = None
        if n_img:
            g = [
                "## 記事内の図版",
                "",
                f"元記事に含まれるスクリーンショット・図版です（{n_art_img} 記事 / {n_img} 点）。"
                f"画像は GitHub のアーカイブリポジトリ [{REPO}]({REPO_URL}) から読み込んでいます。",
                "",
            ]
            for a in arts:
                imgs = imgs_of[a["file"]]
                if not imgs:
                    continue
                t = a["title"].replace("&amp;", "&").replace("[", r"\[").replace("]", r"\]")
                g += [f"### {a['date']}｜[{t}]({blob_url(a['file'])})", ""]
                for im in imgs:
                    cap = im["caption"] or im["head"] or t
                    cap = cap.replace("[", r"\[").replace("]", r"\]")
                    alt = cap.replace("*", "")
                    g.append(f"![{alt}]({raw_url(im['rel'])})")
                    g.append(f"*{cap}*")
                    g.append("")
            gallery_md = "\n".join(g).rstrip() + "\n"

        payload[key] = {
            "intro": intro_md,
            "index": index_md,
            "gallery": gallery_md,
            "count": len(arts),
            "img_count": n_img,
            "img_articles": n_art_img,
        }
    json.dump(payload, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for k, v in payload.items():
        print(f"{k:11s} 記事{v['count']:3d} 索引{len(v['index']):6d}字 "
              f"図版{v['img_count']:3d}点 {len(v['gallery'] or ''):6d}字")
    print("合計記事", sum(v["count"] for v in payload.values()),
          " 合計図版", sum(v["img_count"] for v in payload.values()))


if __name__ == "__main__":
    build()
