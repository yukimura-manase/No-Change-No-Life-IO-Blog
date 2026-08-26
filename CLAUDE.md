# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

- 日本語で回答してください。

## このリポジトリの性格

閉鎖済みブログ **「No Change No Life I/O」（masanyon.com、SANGO テーマの WordPress サイト）** の BackWPup バックアップを保存したアーカイブリポジトリです。稼働中のサイトではありません。現在の主な作業は、バックアップから記事コンテンツを復元し、静的 HTML および Markdown に変換することです。

3 つのレイヤーで構成されます。

1. **WordPress バックアップ本体**（`wp-admin/` `wp-includes/` `wp-content/` `wp-config.php` など）
   — 閉鎖時点のスナップショット。原則として読み取り専用で、編集する理由はほぼありません。`manifest.json` は BackWPup のバックアップメタデータで、元サイトの URL・有効プラグイン一覧・WordPress バージョン（6.4.2）が記録されています。
2. **記事データと復元パイプライン**
   - `db-sql/wp_posts.sql` — phpMyAdmin 形式の wp_posts テーブルダンプ。記事本文の真実の源。
   - `restored-html/` — 公開記事（383 本）を単体で閲覧できる静的 HTML に復元したもの。`index.html` が年別の記事一覧。画像リンクは `wp-content/uploads/` へのローカル相対パスに書き換え済み。
   - `restored-html/_scripts/` — 復元スクリプト（後述）。
3. **`markdown-blog-contents/`** — 記事を Markdown に変換して蓄積するディレクトリ（変換作業は進行中）。

## 開発ルール（Spec Driven Development）

コードに手を入れる作業（機能追加・スクリプト変更・変換パイプラインの改修など）は、Spec Driven Development で進めます。詳細な運用ルールは `docs/spec-driven-dev/README.md` を参照してください。軽微な修正（typo 修正・1 ファイル内の小変更）はドキュメント作成を省略して構いません。

開発フローは `requirements → design → tasks → development → dev-report → test(QA)` の順です。

1. `docs/spec-driven-dev/requirements/` に要件定義書（`REQ-NNN_<slug>.md`）を作成します。
2. `docs/spec-driven-dev/design/` に設計書（`DES-NNN_<slug>.md`）を作成します。
3. `docs/spec-driven-dev/tasks/` に実装タスク（`TASK-NNN_<slug>.md`）を作成します。
4. TASK に沿って実装とテストを実行し、完了したタスクのチェックボックスを更新します。
5. 実装完了後、`docs/spec-driven-dev/dev-report/` に開発レポート（`DR-NNN_<slug>.md`）を作成します。
6. DR の動作確認手順に沿って test(QA) を実施し、結果を DR に追記します。

ドキュメント更新ルール:

- 要件変更はまず REQ を更新し、影響する DES / TASK に伝播させます。実装と設計が乖離したら DES を実装に合わせて更新します。
- 各ドキュメントは冒頭に上流ドキュメントへのリンク（DES→REQ、TASK→REQ/DES、DR→REQ/DES/TASK）を置きます。
- 新規ドキュメントの作成は `/sdd-new <type> <topic-slug>` を使い（採番・テンプレ・クロスリンクを自動化）、PR 前に `/sdd-link-check` でリンク整合を検査します。

## 開発ルール（実装）

- ページ速度を意識した実装をします。静的 HTML（`restored-html/` など）を生成・編集する場合の基準:
  - レンダリングをブロックする外部リソース（同期読み込みの script・外部 CSS・Web フォント）を追加しない。
  - `<img>` には `loading="lazy"` と `width` / `height` を付与し、ファーストビュー外の画像は遅延読み込みにする。
  - 不要な JavaScript を追加しない。既存ページが CSS のみで完結している構成を維持する。
  - ページ速度に影響しうる変更をした場合は、Lighthouse（Chrome DevTools MCP の `lighthouse_audit` など）で影響を計測して報告する。
- 後の意思決定や設計方針にも関係する発見（データ仕様の判明、変換時の落とし穴、方針決定の理由と経緯など）は、`docs/notes/YYYY-MM-DD_<topic>.md` にドキュメントとして残します。書式は `docs/notes/README.md` を参照してください。

## Git / PR 運用ルール

- `master` へ直接 commit しません。作業開始時に作業ブランチ（`feature/<topic>` など）を作成します。
- タスクを完了したら、日本語のコミットメッセージで、意味のある単位に分割して commit し、push まで実行します。
- push 時に PR が未作成の場合は `gh pr create` で PR を作成します（タイトル・説明文は日本語）。追加の push をした場合は、その内容に応じて `gh pr edit --body` で PR の説明文を更新します。
- Merge は squash マージ（`gh pr merge --squash`）で実行します。リポジトリ設定も squash マージのみ許可です。merge の実行はユーザーの承認を得てから行います。
- push 後は `gh pr checks <PR番号> --watch` で CI の結果を確認し、すべて pass するまで「原因調査 → 修正 → commit → push」のループを自律的に継続します。CI の定義は `.github/workflows/ci.yml` です。
- 広い範囲でコンフリクトしうる作業（記事の一括再変換、複数タスクの並行作業など）は、`git worktree` で作業空間を分離してから行います。
- `git push --force`（`--force-with-lease` を含む）はユーザーの承認なしに実行しません。

## UI 変更時のルール

- 見た目に関わる変更（`restored-html/` の HTML / CSS、index ページなど）を含む PR では、変更後の画面のスクリーンショットを撮影して PR に添付します。
- 手順: スクリーンショットを作業ブランチの `docs/screenshots/<topic>/` にコミットし、PR 説明文から `https://raw.githubusercontent.com/yukimura-manase/No-Change-No-Life-IO-Blog/<コミットSHA>/docs/screenshots/<topic>/<ファイル名>.png` の形式で参照します（ブランチ名ではなくコミット SHA を使い、ブランチ削除後もリンク切れしないようにします）。レイアウト変更の場合は変更前後の 2 枚を並べます。

## コミュニケーションルール

- ユーザーへの報告は必ず日本語（丁寧体）で行います。コミットメッセージ・PR タイトル・PR 説明文も日本語で書きます。

## 復元パイプライン

```
db-sql/wp_posts.sql
  → parse_wp_posts.py   (SQL の INSERT 文をパースして posts.json を出力)
  → generate_html.py    (posts.json から restored-html/*.html + index.html + style.css を生成)
```

再実行時の注意:

- 両スクリプトとも入出力パスが**絶対パスでハードコード**されています。特に `parse_wp_posts.py` の `OUT_PATH` は過去セッションの scratchpad を指しているため、再実行前に書き換えが必要です。`generate_html.py` は `_scripts/posts.json` を読む想定なので、posts.json をそこへ出力（またはコピー）してください。
- `generate_html.py` は `post_type == "post"` かつ `post_status == "publish"` の記事のみを対象にし、Gutenberg ブロックコメントの除去・画像 URL のローカル化・記事間内部リンクの復元 HTML への張り替えを行います。
- 復元結果の確認はブラウザで `restored-html/index.html` を開くだけです（ビルド・サーバー不要）。

## Zenn スクラップ化パイプライン

復元記事を Zenn のスクラップ（すべて限定公開）へ移行するための分類・生成スクリプトです。

```
restored-html/_scripts/posts.json
  → categorize.py   (383 記事を 16 テーマへ分類し categorized.json を出力)
  → scrap_meta.py   (スクラップのタイトル・トピック・概要と、収録記事インデックスを生成)
```

- 投稿済みスクラップと記事の対応表は、リポジトリルートの `zenn-scraps-index.md` にあります。
- `knowledge/<テーマ>.md` は、各テーマの元記事本文から抽出した再利用可能な知識をまとめたもので、スクラップ 2 番目のコメント（要点チートシート）の元原稿です。
- `categorize.py` / `scrap_meta.py` も `parse_wp_posts.py` と同様、入力パス（`SP` 定数）が過去セッションの scratchpad を絶対パスで指しています。再実行する場合は `posts.json` の置き場所に合わせて書き換えが必要です。

## Markdown 変換時の注意

- 記事本文の原文は `db-sql/wp_posts.sql`（または復元済み `restored-html/*.html`）から取得します。
- 記事は日本語です。マルチバイト文字・コードブロック（元サイトは Highlighting Code Block プラグインを使用）の保全に注意してください。

## WordPress バックアップ部分を触る場合の前提

（再ホスティングや調査で WordPress 部分を扱う場合のみ関係します）

- テーマは SANGO v2.19.6（親: `wp-content/themes/sango-theme/`）+ 子テーマ（`wp-content/themes/sango-theme-child/`）。カスタマイズはすべて子テーマ側にあります。親テーマは直接編集しません。
- SANGO 専用 Gutenberg ブロックは `wp-content/plugins/sango-theme-gutenberg/` が提供します。記事本文にはこのプラグイン由来のブロックマークアップが含まれます。
- SiteGuard によりログイン URL は `/login_03968/` に変更されていました（`/wp-admin/` ではない）。
- 日本語処理には WP Multibyte Patch が必須でした。
- DB は ConoHa の MySQL（`mysql90.conoha.ne.jp`、DB 名 `i9yer_86sm6d56`、UTF-8）。閉鎖済みのため現在は接続できない前提で扱います。
