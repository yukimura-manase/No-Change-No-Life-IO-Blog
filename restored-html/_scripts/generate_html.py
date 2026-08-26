#!/usr/bin/env python3
"""wp_posts.sql から抽出した公開記事を、単体で閲覧できる HTML として復元する。"""
import html
import json
import os
import re
import urllib.parse

BASE = "/Users/emuni_masahiro/Desktop/create_quest_project/No-Change-No-Life-IO-Blog"
OUT_DIR = os.path.join(BASE, "restored-html")
POSTS_JSON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "posts.json")
SITE_NAME = "No Change No Life I/O"

os.makedirs(OUT_DIR, exist_ok=True)

posts = json.load(open(POSTS_JSON, encoding="utf-8"))
pub = [p for p in posts if p["post_type"] == "post" and p["post_status"] == "publish"]
pub.sort(key=lambda p: p["post_date"])

# slug → 出力ファイル名 (percent-encoded slug はデコードして使う)
def slug_to_filename(slug: str) -> str:
    s = urllib.parse.unquote(slug)
    s = s.replace("/", "-")
    return s + ".html"

slug_map = {}          # 元 slug → ファイル名
decoded_slug_map = {}  # デコード済み slug → ファイル名
for p in pub:
    fn = slug_to_filename(p["post_name"])
    slug_map[p["post_name"]] = fn
    decoded_slug_map[urllib.parse.unquote(p["post_name"])] = fn


def resolve_upload(path: str) -> str:
    """uploads パスをローカル相対パスへ。リサイズ版が無ければ原寸へフォールバック。"""
    local = BASE + path
    if not os.path.exists(local):
        orig = re.sub(r"-\d+x\d+(\.[a-zA-Z]+)$", r"\1", path)
        if orig != path and os.path.exists(BASE + orig):
            path = orig
    return ".." + path


def clean_content(content: str) -> str:
    c = content
    # 動的ブロック (self-closing) を除去: 関連記事ウィジェット等はレンダリング不能
    c = re.sub(r"<!-- wp:[a-z0-9/_-]+(?:\s+\{.*?\})?\s*/-->\n?", "", c)
    # Gutenberg ブロックコメントを除去
    c = re.sub(r"<!-- /?wp:[a-z0-9/_-]+(?:\s+\{.*?\})?\s*-->\n?", "", c)
    # 画像・添付の URL をローカル相対パスへ
    c = re.sub(
        r"https?://masanyon\.com(/wp-content/uploads/[^\"\s\\)\'&<]+)",
        lambda m: resolve_upload(m.group(1)),
        c,
    )
    # 記事間の内部リンクを復元 HTML へ (復元対象の slug のみ)
    def internal_link(m):
        slug = m.group(1)
        decoded = urllib.parse.unquote(slug)
        fn = slug_map.get(slug) or decoded_slug_map.get(decoded)
        if fn:
            return "./" + urllib.parse.quote(fn)
        return m.group(0)
    c = re.sub(r"https?://masanyon\.com/([^/\"\s\\)'<#?]+)/?(?=[\"\s\\)'<])", internal_link, c)
    return c


CSS = """
/* 元ブログは白背景前提のインライン色 (#333 等) を含むため、ライトテーマ固定で復元する */
:root {
  --bg: #ffffff; --fg: #2b3440; --muted: #6b7684; --accent: #0f7c8c;
  --border: #e3e8ee; --code-bg: #f5f7f9; --pre-bg: #22303c; --pre-fg: #e6edf3;
  --quote-bg: #f6f9fa;
  color-scheme: light;
}
* { box-sizing: border-box; }
body {
  margin: 0; background: var(--bg); color: var(--fg);
  font-family: "Hiragino Sans", "Hiragino Kaku Gothic ProN", "Yu Gothic", Meiryo, sans-serif;
  line-height: 1.9; font-size: 16px;
}
.site-header {
  border-bottom: 1px solid var(--border); padding: 14px 20px;
  font-size: 14px; color: var(--muted);
}
.site-header a { color: var(--accent); text-decoration: none; }
main { max-width: 780px; margin: 0 auto; padding: 32px 20px 80px; }
h1.post-title { font-size: 1.7em; line-height: 1.5; margin: 0 0 8px; }
.post-meta { color: var(--muted); font-size: 13px; margin-bottom: 40px; }
article h2 {
  font-size: 1.35em; margin: 2.2em 0 0.8em; padding: 0.4em 0.6em;
  background: var(--quote-bg); border-left: 4px solid var(--accent); border-radius: 4px;
}
article h3 {
  font-size: 1.15em; margin: 2em 0 0.7em; padding-bottom: 0.3em;
  border-bottom: 2px solid var(--border);
}
article h4 { font-size: 1.05em; margin: 1.8em 0 0.6em; }
article img { max-width: 100%; height: auto; border-radius: 6px; }
article a { color: var(--accent); }
article table {
  border-collapse: collapse; width: 100%; margin: 1em 0; display: block; overflow-x: auto;
}
article th, article td { border: 1px solid var(--border); padding: 8px 12px; }
article th { background: var(--quote-bg); }
article blockquote {
  margin: 1.2em 0; padding: 0.8em 1.2em; background: var(--quote-bg);
  border-left: 4px solid var(--border); border-radius: 4px; color: var(--muted);
}
article code {
  background: var(--code-bg); padding: 0.15em 0.4em; border-radius: 4px;
  font-family: "SF Mono", Menlo, Consolas, monospace; font-size: 0.88em;
}
article pre {
  background: var(--pre-bg); color: var(--pre-fg); padding: 16px 18px;
  border-radius: 8px; overflow-x: auto; line-height: 1.6;
}
article pre code { background: none; padding: 0; color: inherit; font-size: 0.85em; }
.hcb_wrap pre[data-lang]::before {
  content: attr(data-lang); display: block; font-size: 11px; color: #8b98a5;
  margin-bottom: 8px; font-family: sans-serif;
}
.wp-block-sgb-codebox { margin: 1.2em 0; border: 1px solid var(--border); border-radius: 8px; overflow: hidden; }
.wp-block-sgb-codebox > span {
  display: block; padding: 6px 14px; font-size: 13px; background: var(--quote-bg);
  border-bottom: 1px solid var(--border);
}
.wp-block-sgb-codebox pre { margin: 0; border-radius: 0; }
/* SANGO テーマの蛍光マーカー */
.keiko_blue { background: linear-gradient(transparent 55%, #b3e3fb 55%); }
.keiko_red { background: linear-gradient(transparent 55%, #ffc9c9 55%); }
.keiko_yellow { background: linear-gradient(transparent 55%, #fff3a3 55%); }
.keiko_green { background: linear-gradient(transparent 55%, #c8f4c8 55%); }
/* FontAwesome の代替 (フォント無しでも記号を表示) */
i.fa { font-style: normal; }
i.fa-check::before { content: "✔"; margin-right: 6px; }
i.fa-code::before { content: "\003C/\003E"; margin-right: 6px; font-family: monospace; }
.sgb-heading .sgb-heading__inner { display: inline-block; }
figure { margin: 1.2em 0; }
figcaption { font-size: 13px; color: var(--muted); text-align: center; margin-top: 6px; }
.wp-block-embed__wrapper { padding: 10px 14px; border: 1px solid var(--border); border-radius: 8px; word-break: break-all; }
.header-image { padding: 40px 20px; border-radius: 8px; background-size: cover; background-position: center; color: #fff; text-align: center; }
.header-image__headline { font-size: 1.4em; font-weight: bold; text-shadow: 0 1px 4px rgba(0,0,0,.6); }
.header-image__descr { text-shadow: 0 1px 4px rgba(0,0,0,.6); }
/* index */
.year-heading { font-size: 1.2em; margin: 2em 0 0.6em; color: var(--accent); }
ul.post-list { list-style: none; padding: 0; margin: 0; }
ul.post-list li { border-bottom: 1px solid var(--border); padding: 10px 4px; display: flex; gap: 16px; }
ul.post-list time { color: var(--muted); font-size: 13px; white-space: nowrap; padding-top: 3px; }
ul.post-list a { color: var(--fg); text-decoration: none; }
ul.post-list a:hover { color: var(--accent); }
"""

PAGE_TMPL = """<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | {site}</title>
<link rel="stylesheet" href="./style.css">
</head>
<body>
<header class="site-header"><a href="./index.html">&larr; 記事一覧</a>&ensp;{site}</header>
<main>
<h1 class="post-title">{title}</h1>
<p class="post-meta">公開: {date}｜最終更新: {modified}</p>
<article>
{content}
</article>
</main>
</body>
</html>
"""

with open(os.path.join(OUT_DIR, "style.css"), "w", encoding="utf-8") as f:
    f.write(CSS)

for p in pub:
    fn = slug_map[p["post_name"]]
    body = clean_content(p["post_content"])
    page = PAGE_TMPL.format(
        title=html.escape(p["post_title"]),
        site=SITE_NAME,
        date=p["post_date"][:10],
        modified=p["post_modified"][:10],
        content=body,
    )
    with open(os.path.join(OUT_DIR, fn), "w", encoding="utf-8") as f:
        f.write(page)

# index.html (年ごとにグループ化、新しい順)
items_by_year = {}
for p in sorted(pub, key=lambda x: x["post_date"], reverse=True):
    items_by_year.setdefault(p["post_date"][:4], []).append(p)

sections = []
for year, items in items_by_year.items():
    lis = "\n".join(
        f'<li><time>{p["post_date"][:10]}</time>'
        f'<a href="./{urllib.parse.quote(slug_map[p["post_name"]])}">{html.escape(p["post_title"])}</a></li>'
        for p in items
    )
    sections.append(f'<h2 class="year-heading">{year}年 ({len(items)}記事)</h2>\n<ul class="post-list">\n{lis}\n</ul>')

index_html = f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>記事一覧 | {SITE_NAME}</title>
<link rel="stylesheet" href="./style.css">
</head>
<body>
<header class="site-header">{SITE_NAME}（アーカイブ復元版）</header>
<main>
<h1 class="post-title">記事一覧</h1>
<p class="post-meta">全 {len(pub)} 記事｜元サイト: masanyon.com（閉鎖済み）｜wp_posts.sql から復元</p>
{chr(10).join(sections)}
</main>
</body>
</html>
"""
with open(os.path.join(OUT_DIR, "index.html"), "w", encoding="utf-8") as f:
    f.write(index_html)

print(f"生成完了: {len(pub)} 記事 + index.html + style.css → {OUT_DIR}")
