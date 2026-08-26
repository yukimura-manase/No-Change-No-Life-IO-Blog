#!/usr/bin/env python3
"""wp_posts.sql (phpMyAdmin ダンプ) から行データを抽出し JSON に書き出す。"""
import json
import re
import sys

SQL_PATH = "/Users/emuni_masahiro/Desktop/create_quest_project/No-Change-No-Life-IO-Blog/db-sql/wp_posts.sql"
OUT_PATH = "/private/tmp/claude-501/-Users-emuni-masahiro-Desktop-create-quest-project/7d39059f-bd27-4cac-af6d-e76b31e957e7/scratchpad/posts.json"

COLUMNS = [
    "ID", "post_author", "post_date", "post_date_gmt", "post_content",
    "post_title", "post_excerpt", "post_status", "comment_status",
    "ping_status", "post_password", "post_name", "to_ping", "pinged",
    "post_modified", "post_modified_gmt", "post_content_filtered",
    "post_parent", "guid", "menu_order", "post_type", "post_mime_type",
    "comment_count",
]


def parse_values(sql: str, start: int):
    """INSERT ... VALUES 以降のタプル列をパースする。"""
    rows = []
    i = start
    n = len(sql)
    while i < n:
        # 次の '(' を探す
        while i < n and sql[i] not in "(;":
            i += 1
        if i >= n or sql[i] == ";":
            break
        i += 1  # '(' の次へ
        row = []
        field = []
        in_str = False
        while i < n:
            c = sql[i]
            if in_str:
                if c == "\\":
                    nxt = sql[i + 1]
                    mapping = {"n": "\n", "r": "\r", "t": "\t", "0": "\0",
                               "'": "'", '"': '"', "\\": "\\", "Z": "\x1a"}
                    field.append(mapping.get(nxt, nxt))
                    i += 2
                    continue
                if c == "'":
                    if i + 1 < n and sql[i + 1] == "'":
                        field.append("'")
                        i += 2
                        continue
                    in_str = False
                    i += 1
                    continue
                field.append(c)
                i += 1
                continue
            if c == "'":
                in_str = True
                i += 1
                continue
            if c == ",":
                row.append("".join(field))
                field = []
                i += 1
                continue
            if c == ")":
                row.append("".join(field))
                rows.append(row)
                i += 1
                break
            field.append(c)
            i += 1
    return rows


def main():
    with open(SQL_PATH, encoding="utf-8") as f:
        sql = f.read()

    posts = []
    for m in re.finditer(r"INSERT INTO `wp_posts`[^\n]*VALUES", sql):
        rows = parse_values(sql, m.end())
        for row in rows:
            if len(row) != len(COLUMNS):
                print(f"警告: カラム数不一致 ({len(row)})", file=sys.stderr)
                continue
            posts.append({k: v.strip() if k != "post_content" else v
                          for k, v in zip(COLUMNS, row)})

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(posts, f, ensure_ascii=False)

    # サマリを表示
    from collections import Counter
    print(f"総行数: {len(posts)}")
    print("post_type 別:", Counter(p["post_type"] for p in posts).most_common())
    print("post 状態別:", Counter(p["post_status"] for p in posts if p["post_type"] == "post").most_common())
    pub = [p for p in posts if p["post_type"] == "post" and p["post_status"] == "publish"]
    print(f"公開記事数: {len(pub)}")
    for p in sorted(pub, key=lambda x: x["post_date"]):
        print(f"  {p['ID']:>6} {p['post_date']} {p['post_title'][:60]}")


if __name__ == "__main__":
    main()
