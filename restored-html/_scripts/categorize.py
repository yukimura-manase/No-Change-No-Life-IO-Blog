#!/usr/bin/env python3
"""383記事をZennスクラップ用のカテゴリ・サブトピックに分類する。"""
import json
import re
import urllib.parse
from collections import OrderedDict

SP = "/private/tmp/claude-501/-Users-emuni-masahiro-Desktop-create-quest-project/7d39059f-bd27-4cac-af6d-e76b31e957e7/scratchpad"

posts = json.load(open(f"{SP}/posts.json", encoding="utf-8"))
pub = [p for p in posts if p["post_type"] == "post" and p["post_status"] == "publish"]
pub.sort(key=lambda p: p["post_date"])

def norm(p):
    slug = urllib.parse.unquote(p["post_name"])
    return {
        "slug": slug,
        "title": p["post_title"].replace("&amp;", "&"),
        "date": p["post_date"][:10],
        "file": slug.replace("/", "-") + ".html",
    }

arts = [norm(p) for p in pub]

# (カテゴリkey, サブトピック名, 判定関数) を順に評価（先勝ち）
def m(*words):
    def f(a):
        t = (a["slug"] + " " + a["title"]).lower()
        return any(w.lower() in t for w in words)
    return f

OVERRIDES = {
    "html-css-table-scroll-overflow-overflow-": ("htmlcss", "HTML/CSS"),
    "html-css-scroll-box": ("htmlcss", "HTML/CSS"),
    "javascript-array-list-random-shuffle-mat": ("jsarray", "配列/Object"),
    "javascript-array-list-random-unique-grou": ("jsarray", "配列/Object"),
    "aws-abbreviation": ("web", "Web基礎"),
    "emotion-hack": ("mind", "思考法/キャリア"),
    "mapping": ("mind", "その他"),
    "grouping-separator": ("jsarray", "配列/Object"),
    "javascript-array-list-grouping-separator": ("jsarray", "配列/Object"),
    "javascript-array-list-sort-tosorted-asc-": ("jsarray", "配列/Object"),
}

RULES = [
    # Leaflet
    ("leaflet", "Leaflet", m("leaflet")),
    # Docker環境構築（他FWのDockerハンズオン含む）
    ("docker", "Docker", m("docker")),
    # React / Next.js
    ("react", "React/Next.js", m("react", "next-js", "nextjs", "next.js", "mui", "material_ui", "material-ui", "emotion", "recoil", "storybook", "jsx")),
    # Vue / Nuxt.js
    ("vue", "Vue/Nuxt.js", m("vue", "nuxt")),
    # TypeScript
    ("typescript", "TypeScript", m("typescript", "indexsignature", "typeof-as-const", "keyof-typeof", "mappedtypes", "generics", "literal-union", "as-type-assertion", "intersection")),
    # Concrete5 / Laravel / PHP
    ("php", "Concrete5", m("concrete5", "concretecms")),
    ("php", "Laravel", m("laravel")),
    ("php", "PHP", m("php")),
    # Python
    ("python", "Python", m("python", "jupyter")),
    # DB / SQL
    ("db", "DB/SQL", m("mysql", "mariadb", "postgresql", "sql", "db-", "asc-desc")),
    # 開発ツール (Git/GitHub/Node/npm/VSCode)
    ("devtools", "Git/GitHub", m("git")),
    ("devtools", "Node.js/npm/yarn", m("node", "npm", "yar-npm", "yarn")),
    ("devtools", "VSCode", m("vscode")),
    # Linux / Shell / Mac
    ("linux", "Linux/Shell/Mac", m("linux", "chmod", "shellscript", "mac-", "macunix", "lsof", "ping", "process-id", "curl")),
    # Web基礎 / Apache / Nginx / 画像
    ("web", "Apache/Nginx", m("apache", "nginx")),
    ("web", "Web基礎", m("web-http", "lighthouse", "svg", "png-jpeg", "jfif", "web-design", "web-svg", "referrer", "crawler", "markdown")),
    # JS DOM・ブラウザAPI
    ("jsdom", "DOM/ブラウザAPI", m("dom", "cookie", "storage", "fetch", "web-worker", "scroll", "onresize", "reload-event", "beforeunload", "alert-confirm", "dialog", "location-window-open", "page-load", "referrer", "url-query", "url-location", "access-page-url", "url-path", "url-string", "checkbox-checked", "selectbox", "select-option", "input-form", "download", "userAgent", "スマホ判定", "settimeout", "console")),
    # HTML / CSS
    ("htmlcss", "HTML/CSS", m("html", "css", "aタグ", "input")),
    # JS 配列・Object
    ("jsarray", "配列/Object", m("array", "object", "foreach", "for-in", "forin", "map", "filter", "reduce", "some", "every", "find", "indexof", "split-pop-join", "grouping", "search-delete", "primary-value", "destructive", "スプレッド", "分割代入", "重複")),
    # JS その他言語機能
    ("jslang", "JavaScript言語機能", m("javascript", "js-", "optional-chaining", "boolean", "json", "switch-if", "typeof-instanceof", "variable-parameter", "cameltosnake", "promise", "async")),
    # エンジニア思考・キャリア・その他
    ("mind", "思考法/キャリア", m("mental", "engineer", "career", "hack", "5w1h", "self-growth", "question-answer", "robotama", "emotion-hack", "outside-inside", "thisnking", "楽しむ", "お風呂", "task")),
    ("mind", "その他", lambda a: True),
]

CAT_ORDER = ["jsarray", "jslang", "jsdom", "typescript", "react", "vue", "php", "python", "docker", "htmlcss", "db", "linux", "devtools", "web", "leaflet", "mind"]

result = OrderedDict((c, []) for c in CAT_ORDER)
for a in arts:
    key = a["slug"][:40]
    if key in OVERRIDES:
        cat, sub = OVERRIDES[key]
        a["sub"] = sub
        result[cat].append(a)
        continue
    for cat, sub, f in RULES:
        if f(a):
            a["sub"] = sub
            result[cat].append(a)
            break

for cat in CAT_ORDER:
    items = result[cat]
    print(f"=== {cat} ({len(items)}記事) ===")
    for a in items:
        print(f"  [{a['sub']}] {a['date']} {a['title'][:70]}")
    print()

json.dump(result, open(f"{SP}/categorized.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("total:", sum(len(v) for v in result.values()))
