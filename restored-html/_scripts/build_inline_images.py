#!/usr/bin/env python3
"""Zenn スクラップのコメントに、元記事と同じように説明文の途中へ画像を配置した markdown を生成する。

- 要点チートシート: cheatsheet_img_map.json の対応に従い、各節の説明に図を挿入する
- 記事内の図版: 元記事の見出し・説明文とあわせて画像を掲載する
出力: scrap_inline_payload.json
"""
import json
import os
import re
import urllib.parse

SCRIPTS = os.path.dirname(os.path.abspath(__file__))
HTML_DIR = os.path.dirname(SCRIPTS)
ROOT = os.path.dirname(HTML_DIR)
OUT = os.path.join(SCRIPTS, "scrap_inline_payload.json")

REPO = "yukimura-manase/No-Change-No-Life-IO-Blog"
REPO_URL = f"https://github.com/{REPO}"
BLOB = f"{REPO_URL}/blob/master/restored-html/"
RAW = f"https://raw.githubusercontent.com/{REPO}/master/"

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


def esc(s):
    """markdown のリンク記法を壊さないように [] をバックスラッシュで退避する。

    Zenn (markdown-it / CommonMark) は link text 内の \\[ \\] を半角の [ ] として
    描画するため、原題の表記をそのまま保てる。
    """
    return s.replace("&amp;", "&").replace("[", r"\[").replace("]", r"\]")


def alt_base(s):
    """画像の alt に使う文字列。alt は [] を含められないため全角へ置き換える。"""
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s.replace("&amp;", "&"))
    s = s.replace("**", "").replace("`", "").strip()
    s = re.sub(r"\s+", " ", s)
    return s.replace("[", "［").replace("]", "］")


def blob_url(fname):
    return BLOB + urllib.parse.quote(fname)


def raw_url(rel):
    return RAW + urllib.parse.quote(rel)


def img_md(rel, cap, src_link=None, alt_fallback=None):
    """画像 1 点の markdown（キャプションつき）。

    キャプションが無い画像でも alt が「図版」にならないよう、alt_fallback
    （元記事の見出し・記事タイトル）を渡せるようにしている。
    """
    alt = re.sub(r"[`*\[\]]", "", cap)[:80] or alt_fallback or "図版"
    lines = [f"![{alt}]({raw_url(rel)})"]
    if cap:
        cap = cap.replace("[", "［").replace("]", "］")
        if src_link:
            lines.append(f"*{cap}（[元記事]({src_link})）*")
        else:
            lines.append(f"*{cap}*")
    return lines


# ---------------------------------------------------------------- チートシート
def build_cheatsheet(key, cs, imap, by_name):
    """チートシートの各節へ画像を挿入する。"""
    if key not in imap:
        return cs, 0
    # 節ごとに分割（"### " 見出し単位）
    parts = re.split(r"(?m)^(### .+)$", cs)
    head, blocks = parts[0], []
    for i in range(1, len(parts), 2):
        blocks.append([parts[i], parts[i + 1]])

    used = 0
    for entry in imap[key]:
        title = "### " + entry["section"]
        target = next((b for b in blocks if b[0] == title), None)
        if target is None:
            raise SystemExit(f"[{key}] 節が見つかりません: {entry['section']}")
        md, linked = [], set()
        for im in entry["imgs"]:
            row = by_name.get(im["f"])
            if row is None:
                raise SystemExit(f"[{key}] 画像が見つかりません: {im['f']}")
            # 同じ節で同じ記事が続く場合、元記事リンクは初出の 1 点だけに付ける
            link = None if row["file"] in linked else blob_url(row["file"])
            linked.add(row["file"])
            md += img_md(row["rel"], im.get("cap") or row["caption"] or row["head"], link)
            md.append("")
            used += 1
        chunk = "\n".join(md).rstrip() + "\n"
        body = target[1]
        if entry.get("pos") == "top":
            target[1] = "\n\n" + chunk + "\n" + body.lstrip("\n")
        else:
            target[1] = body.rstrip("\n") + "\n\n" + chunk
    out = head + "".join(b[0] + b[1] for b in blocks)
    return out.rstrip() + "\n", used


# ------------------------------------------------------------------ 図版コメント
def build_gallery(key, arts, rows):
    """記事ごとに、元記事の見出し・説明文とあわせて画像を掲載する。"""
    if not rows:
        return None
    by_file = {}
    for r in rows:
        by_file.setdefault(r["file"], []).append(r)
    n_art = len(by_file)

    g = [
        "## 記事内の図版",
        "",
        f"元記事のスクリーンショット・図版を、元記事での見出し・説明文とあわせて掲載しています"
        f"（{n_art} 記事 / {len(rows)} 点）。各記事の見出しから、GitHub のアーカイブリポジトリ "
        f"[{REPO}]({REPO_URL}) の復元 HTML（全文）へリンクしています。",
        "",
    ]
    for a in arts:
        imgs = by_file.get(a["file"])
        if not imgs:
            continue
        t = esc(a["title"])
        g += [f"### {a['date']}｜[{t}]({blob_url(a['file'])})", ""]
        prev_head, prev_before = None, None
        # alt のフォールバックは「直近の見出し（無ければ記事タイトル）」。
        # 同じ見出しに複数枚ぶら下がる場合は連番を付けて区別する。
        cur_base, seen = alt_base(a["title"]), {}
        for im in imgs:
            h = im["head"]
            if h and h != prev_head and h.rstrip("｜|") not in a["title"]:
                g += [f"**{esc(h)}**", ""]
                prev_head = h
                prev_before = None
                cur_base = alt_base(h)
            before = " ".join(im["before"])
            if before and before != prev_before:
                g += [esc(before), ""]
                prev_before = before
            cap = im["caption"]
            if not cap and not before:
                cap = im["head"] or ""
            fb = None
            if not cap:  # 連番は alt を補完する画像の中だけで振る
                seen[cur_base] = seen.get(cur_base, 0) + 1
                n = seen[cur_base]
                fb = cur_base if n == 1 else f"{cur_base}（図 {n}）"
            g += img_md(im["rel"], cap, alt_fallback=fb)
            g.append("")
        g.append("")
    return "\n".join(g).rstrip() + "\n"


# ------------------------------------------------------------------------ 索引
def build_index(key, arts, rows):
    n_by_file = {}
    for r in rows:
        n_by_file[r["file"]] = n_by_file.get(r["file"], 0) + 1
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
            n = n_by_file.get(a["file"], 0)
            mark = f"｜🖼 {n}" if n else ""
            lines.append(f"- {a['date']}｜[{esc(a['title'])}]({blob_url(a['file'])}){mark}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


# ------------------------------------------------------------------------ 概要
def build_intro(key, arts, rows, n_cheat):
    n_art = len(set(r["file"] for r in rows))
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
    ]
    if rows:
        intro.append(
            f"- 元記事のスクリーンショット・図版 **{len(rows)} 点**（{n_art} 記事）を、"
            f"元記事と同じように解説の流れに沿って配置しています"
            + (f"（うち {n_cheat} 点は要点チートシートの各節へ）" if n_cheat else ""))
    intro += [
        "",
        "### このスクラップのコメント構成",
        "",
        "1. 概要（このコメント）",
        f"2. 要点チートシート" + (f"（図版 {n_cheat} 点つき）" if n_cheat else ""),
        "3. 収録記事インデックス（GitHub の復元 HTML へのリンク付き）",
    ]
    if rows:
        intro.append(f"4. 記事内の図版（{n_art} 記事 / {len(rows)} 点・元記事の解説つき）")
    if key in ("jsarray", "jslang", "jsdom"):
        intro += ["", JS_NOTE]
    return "\n".join(intro) + "\n"


def main():
    cat = json.load(open(os.path.join(SCRIPTS, "categorized.json"), encoding="utf-8"))
    ctx = json.load(open(os.path.join(SCRIPTS, "img_context.json"), encoding="utf-8"))
    cur = json.load(open(os.path.join(SCRIPTS, "cheatsheets_current.json"), encoding="utf-8"))
    imap = json.load(open(os.path.join(SCRIPTS, "cheatsheet_img_map.json"), encoding="utf-8"))

    payload = {}
    for key, arts in cat.items():
        rows = ctx[key]
        by_name = {}
        for r in rows:
            name = os.path.basename(r["rel"])
            if name in by_name:
                raise SystemExit(f"[{key}] 画像名が重複しています: {name}")
            by_name[name] = r
        cheat, n_cheat = build_cheatsheet(key, cur[key]["cheatsheet"], imap, by_name)
        payload[key] = {
            "intro": build_intro(key, arts, rows, n_cheat),
            "cheatsheet": cheat,
            "index": build_index(key, arts, rows),
            "gallery": build_gallery(key, arts, rows),
            "n_img": len(rows),
            "n_cheat_img": n_cheat,
        }
    json.dump(payload, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    tot_c = tot_i = 0
    for k, v in payload.items():
        tot_c += v["n_cheat_img"]
        tot_i += v["n_img"]
        print(f"{k:11s} チート{len(v['cheatsheet']):6d}字(図{v['n_cheat_img']:2d}) "
              f"図版{len(v['gallery'] or ''):6d}字(図{v['n_img']:2d}) "
              f"概要{len(v['intro']):4d}字 索引{len(v['index']):6d}字")
    print(f"チートシート挿入 {tot_c} 点 / 図版コメント {tot_i} 点")


if __name__ == "__main__":
    main()
