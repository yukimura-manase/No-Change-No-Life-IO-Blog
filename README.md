# No Change No Life I/O — ブログアーカイブ

閉鎖済みブログ **「No Change No Life I/O」（masanyon.com）** の BackWPup バックアップを保存し、記事コンテンツを静的 HTML / Markdown として復元・変換するためのリポジトリです。稼働中のサイトではありません。

## リポジトリ構成

```
.
├── wp-admin/  wp-includes/  wp-content/  wp-config.php
│                            # WordPress バックアップ本体（閉鎖時点のスナップショット。原則読み取り専用）
├── manifest.json            # BackWPup のバックアップメタデータ（元サイト URL・有効プラグイン一覧・WP バージョン）
├── db-sql/
│   └── wp_posts.sql         # wp_posts テーブルのダンプ（phpMyAdmin 形式）。記事本文の真実の源
├── restored-html/           # 公開記事 383 本を復元した静的 HTML。index.html が年別の記事一覧
│   └── _scripts/            # 復元スクリプト + Zenn スクラップ化スクリプト（下記参照）
├── markdown-blog-contents/  # 記事を Markdown に変換して蓄積するディレクトリ（変換作業は進行中）
└── zenn-scraps-index.md     # 復元記事を Zenn のスクラップへ移行した際の対応表
```

## 記事の閲覧方法

ブラウザで `restored-html/index.html` を開くだけです。ビルドやサーバーは不要です。画像は `wp-content/uploads/` へのローカル相対パスに書き換え済みのため、リポジトリ内で完結して表示できます。

## Zenn スクラップへの移行

復元した 383 記事を 16 のテーマに整理し、Zenn のスクラップ（すべて限定公開）へ移行しています。テーマとスクラップの対応表、および各スクラップの収録記事一覧は [`zenn-scraps-index.md`](./zenn-scraps-index.md) を参照してください。分類・生成スクリプトは `restored-html/_scripts/` にあります。

## 復元パイプライン

```
db-sql/wp_posts.sql
  → restored-html/_scripts/parse_wp_posts.py   # INSERT 文をパースして posts.json を出力
  → restored-html/_scripts/generate_html.py    # posts.json から HTML 一式を生成
```

- 対象は `post_type = "post"` かつ `post_status = "publish"` の記事のみです。
- Gutenberg ブロックコメントの除去、画像 URL のローカル化、記事間内部リンクの復元 HTML への張り替えを行います。
- 両スクリプトとも入出力パスが絶対パスでハードコードされています。再実行時の注意点は `CLAUDE.md` の「復元パイプライン」を参照してください。

## 元サイトの情報（閉鎖時点の記録）

| 項目 | 内容 |
|---|---|
| サイト URL | https://masanyon.com |
| CMS | WordPress 6.4.2 |
| テーマ | SANGO v2.19.6（親）+ sango-theme-child（カスタマイズはすべて子テーマ側） |
| ホスティング | ConoHa |
| DB | MySQL（`mysql90.conoha.ne.jp`、UTF-8）。閉鎖済みのため接続不可 |
| ログイン URL | `/login_03968/`（SiteGuard によるカスタマイズ。`/wp-admin/` ではない） |
| 言語 | 日本語（WP Multibyte Patch 使用） |

### 主要プラグイン（バックアップに含まれるもの）

- **SANGO Theme Gutenberg** — SANGO 専用ブロック。記事本文にこのプラグイン由来のマークアップが含まれます
- **Highlighting Code Block** — コードハイライト。Markdown 変換時はコードブロックの保全に注意が必要です
- **Rank Math SEO** / **Table of Contents Plus** / **Contact Form 7** / **EWWW Image Optimizer**
- **SiteGuard WP Plugin** / **Invisible reCAPTCHA** / **WP Multibyte Patch** / **Google Site Kit** ほか

有効プラグインの全一覧は `manifest.json` に記録されています。

## Git 運用

- 開発ルール・PR 運用ルールは `CLAUDE.md` と `docs/spec-driven-dev/README.md` に記載しています
- `master` へ直接 commit せず、作業ブランチ（`feature/<topic>`）+ PR + squash マージで進めます
- 新たに機密情報（パスワード、API キーなど）をコミットしません

> [!CAUTION]
> このリポジトリは **public** ですが、BackWPup のバックアップをそのまま取り込んでいるため、`wp-config.php` に閉鎖時点の **DB 接続情報（DB 名 / ユーザー名 / パスワード / ホスト）と WordPress の認証キー・ソルト**が含まれた状態でコミットされています。
> DB（ConoHa の `mysql90.conoha.ne.jp`）はサイト閉鎖にともない接続できない前提ですが、同じパスワード・キーを他のサービスで再利用している場合は影響が及びます。
> 対応（該当パスワードのローテーション、履歴からの除去、リポジトリの private 化のいずれか）は未実施です。

## ライセンス

- WordPress: GPLv2
- SANGO テーマ: 商用ライセンス
- 各プラグイン: それぞれのライセンスに準拠
- 記事コンテンツ: 元ブログ著者に帰属

---

最終更新: 2026年8月
