#!/usr/bin/env python3
"""スクラップ定義(タイトル・トピック・概要)と索引コメントmarkdownを生成する。"""
import json

SP = "/private/tmp/claude-501/-Users-emuni-masahiro-Desktop-create-quest-project/7d39059f-bd27-4cac-af6d-e76b31e957e7/scratchpad"

# カテゴリ定義: key → (タイトル, トピック[<=5], カテゴリの日本語名)
SCRAPS = {
    "jsarray": (
        "JavaScript 配列・オブジェクト操作レシピ集（map / filter / reduce / 分割代入 / 重複削除）",
        ["javascript", "array", "object", "frontend", "tips"],
        "JavaScript の配列・オブジェクト操作",
    ),
    "jslang": (
        "JavaScript 言語機能ノート（正規表現 / 日付 / 非同期 Promise / 例外処理 / 文字列）",
        ["javascript", "regexp", "promise", "date", "tips"],
        "JavaScript の言語機能（正規表現・日付・非同期・例外処理・文字列ほか）",
    ),
    "jsdom": (
        "JavaScript DOM 操作・ブラウザ API 実装集（Cookie / Fetch / localStorage / イベント）",
        ["javascript", "dom", "browser", "frontend", "webapi"],
        "JavaScript の DOM 操作・ブラウザ API",
    ),
    "typescript": (
        "TypeScript 型システム入門ノート（Generics / keyof / typeof / Mapped Types / 型アサーション）",
        ["typescript", "types", "generics", "frontend"],
        "TypeScript の型システム",
    ),
    "react": (
        "React / Next.js 実践ノート（useState / useEffect / MUI / Recoil / Emotion）",
        ["react", "nextjs", "typescript", "mui", "recoil"],
        "React / Next.js とその周辺ライブラリ",
    ),
    "vue": (
        "Vue / Nuxt.js 実践ノート（Component 設計 / Vuex / Vue Router / ライフサイクル）",
        ["vue", "nuxtjs", "vuex", "frontend", "javascript"],
        "Vue / Nuxt.js",
    ),
    "php": (
        "PHP / Laravel / Concrete5 実践ノート（配列 / 文字列 / 日付 / JSON / エラー対応）",
        ["php", "laravel", "concrete5", "backend", "cms"],
        "PHP・Laravel・Concrete5 (ConcreteCMS)",
    ),
    "python": (
        "Python 実践ノート（型変換 / JSON / logging / 例外処理 / pandas / 環境構築）",
        ["python", "pandas", "jupyter", "logging", "tips"],
        "Python",
    ),
    "docker": (
        "Docker 環境構築ハンズオン集（Dockerfile / docker compose / React / MySQL / Nginx）",
        ["docker", "dockercompose", "nginx", "mysql", "環境構築"],
        "Docker による環境構築",
    ),
    "htmlcss": (
        "HTML / CSS 実装レシピ集（position / メディアクエリ / 中央寄せ / hover / リセット CSS）",
        ["html", "css", "frontend", "webdesign", "tips"],
        "HTML / CSS の実装",
    ),
    "db": (
        "SQL / MySQL / MariaDB / PostgreSQL 実践ノート（基本コマンド / トランザクション / エラー対応）",
        ["sql", "mysql", "postgresql", "mariadb", "db"],
        "データベースと SQL",
    ),
    "linux": (
        "Linux / Shell / Mac 開発コマンド逆引き集（chmod / curl / lsof / ShellScript / PATH）",
        ["linux", "shell", "mac", "cli", "shellscript"],
        "Linux・Shell・Mac の開発コマンド",
    ),
    "devtools": (
        "Git / GitHub / Node.js / npm / VSCode 開発環境ノート（コマンド一覧 / エラー対応）",
        ["git", "github", "nodejs", "npm", "vscode"],
        "Git・GitHub・Node.js・npm・VSCode などの開発環境ツール",
    ),
    "web": (
        "Web 開発基礎ノート（HTTP / Apache / .htaccess / 画像フォーマット / SVG / Markdown）",
        ["web", "http", "apache", "svg", "markdown"],
        "Web 開発の基礎（HTTP・Apache・画像フォーマットほか）",
    ),
    "leaflet": (
        "Leaflet 地図ライブラリ実装レシピ集（Marker / タイル切替 / 表示制限 / レスポンシブ）",
        ["leaflet", "javascript", "map", "gis", "frontend"],
        "地図ライブラリ Leaflet",
    ),
    "mind": (
        "エンジニア思考法・キャリア・習慣化ノート（スキルアップ戦略 / モチベーション / Mental Hack）",
        ["キャリア", "エンジニア", "習慣化", "学習"],
        "エンジニアの思考法・キャリア・習慣化",
    ),
}

JS_NOTE = "JavaScript 系のナレッジは「配列・オブジェクト操作」「言語機能」「DOM 操作・ブラウザ API」の 3 つのスクラップに分割しています。"

def build():
    cat = json.load(open(f"{SP}/categorized.json", encoding="utf-8"))
    out = {}
    for key, (title, topics, jp) in SCRAPS.items():
        arts = cat[key]
        n = len(arts)
        # 概要コメント
        intro = (
            f"このスクラップは、クローズした個人ブログ **「No Change No Life I/O」**（masanyon.com、2022〜2024 年運営）"
            f"の記事アーカイブから、**{jp}** に関するナレッジを整理したものです。\n\n"
            f"- 対象記事: **{n} 本**（2 つ目のコメント以降に「要点チートシート」と「収録記事インデックス」を掲載しています）\n"
            f"- 要点チートシートは元記事の本文から再利用価値の高い部分を抽出したものです\n"
            f"- 元記事の全文はローカルの復元 HTML アーカイブ（`No-Change-No-Life-IO-Blog/restored-html/`）に保存済みで、"
            f"インデックスに記載したファイル名で参照できます\n"
        )
        if key in ("jsarray", "jslang", "jsdom"):
            intro += f"\n{JS_NOTE}\n"
        # 索引コメント (サブトピック別)
        subs = {}
        for a in arts:
            subs.setdefault(a["sub"], []).append(a)
        lines = ["## 収録記事インデックス", ""]
        for sub, items in subs.items():
            if len(subs) > 1:
                lines.append(f"### {sub}（{len(items)} 本）")
                lines.append("")
            for a in items:
                t = a["title"].replace("&amp;", "&")
                lines.append(f"- {a['date']}｜{t}｜`{a['file']}`")
            lines.append("")
        index_md = "\n".join(lines).rstrip() + "\n"
        out[key] = {
            "title": title,
            "topics": topics,
            "intro": intro,
            "index": index_md,
            "count": n,
        }
    json.dump(out, open(f"{SP}/scrap_payload.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for k, v in out.items():
        print(k, v["count"], len(v["index"]), "chars index")

if __name__ == "__main__":
    build()
