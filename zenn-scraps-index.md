# Zenn スクラップ 対応表

`db-sql/wp_posts.sql` から復元した公開記事 383 本を 16 のテーマに整理し、
Zenn のスクラップ（すべて **限定公開**）に投稿したものの対応表です。

各スクラップは 3〜4 つのコメントで構成しています。

1. 概要（対象テーマと記事本数、アーカイブリポジトリへのリンク）
2. 要点チートシート（元記事本文から抽出した再利用可能な知識。各節の解説の流れに沿って図版を配置。104 点）
3. 収録記事インデックス（公開日・タイトル。タイトルから GitHub 上の復元 HTML へリンク）
4. 記事内の図版（元記事の見出し・説明文とあわせて図版を掲載。図版のある 14 テーマのみ。218 点）

図版は元記事と同じように、説明文の流れの中に配置しています。要点チートシートでは節の解説の後（完成イメージの場合は節の冒頭）に、
「記事内の図版」では元記事での見出しと説明文の後に置いています。画像の実体は raw.githubusercontent.com 経由で読み込んでいます。

インデックスと図版のリンク先は、この GitHub リポジトリ
[yukimura-manase/No-Change-No-Life-IO-Blog](https://github.com/yukimura-manase/No-Change-No-Life-IO-Blog)
の `master` ブランチです。ブランチ名を含む URL のため、`master` の履歴を書き換えるとリンクが切れます。

| テーマ | 記事数 | トピック | スクラップ |
|---|---:|---|---|
| JavaScript 配列・オブジェクト操作レシピ集（map / filter / reduce / 分割代入 / 重複削除） | 45 | javascript / array / object / frontend / tips | [2e237cbf99ae3f](https://zenn.dev/manase/scraps/2e237cbf99ae3f) |
| JavaScript 言語機能ノート（正規表現 / 日付 / 非同期 Promise / 例外処理 / 文字列） | 29 | javascript / regexp / promise / date / tips | [38a4e55c3c11a6](https://zenn.dev/manase/scraps/38a4e55c3c11a6) |
| JavaScript DOM 操作・ブラウザ API 実装集（Cookie / Fetch / localStorage / イベント） | 41 | javascript / dom / browser / frontend / webapi | [58f081e6a9877c](https://zenn.dev/manase/scraps/58f081e6a9877c) |
| TypeScript 型システム入門ノート（Generics / keyof / typeof / Mapped Types / 型アサーション） | 14 | typescript / types / generics / frontend | [ef8880cc28b8f9](https://zenn.dev/manase/scraps/ef8880cc28b8f9) |
| React / Next.js 実践ノート（useState / useEffect / MUI / Recoil / Emotion） | 20 | react / nextjs / typescript / mui / recoil | [4bae3a155f6a5e](https://zenn.dev/manase/scraps/4bae3a155f6a5e) |
| Vue / Nuxt.js 実践ノート（Component 設計 / Vuex / Vue Router / ライフサイクル） | 15 | vue / nuxtjs / vuex / frontend / javascript | [08bafd5af17c98](https://zenn.dev/manase/scraps/08bafd5af17c98) |
| PHP / Laravel / Concrete5 実践ノート（配列 / 文字列 / 日付 / JSON / エラー対応） | 58 | php / laravel / concrete5 / backend / cms | [d64ac03ee54f1d](https://zenn.dev/manase/scraps/d64ac03ee54f1d) |
| Python 実践ノート（型変換 / JSON / logging / 例外処理 / pandas / 環境構築） | 17 | python / pandas / jupyter / logging / tips | [805e8b566504c2](https://zenn.dev/manase/scraps/805e8b566504c2) |
| Docker 環境構築ハンズオン集（Dockerfile / docker compose / React / MySQL / Nginx） | 19 | docker / dockercompose / nginx / mysql / 環境構築 | [c02871cf423bb1](https://zenn.dev/manase/scraps/c02871cf423bb1) |
| HTML / CSS 実装レシピ集（position / メディアクエリ / 中央寄せ / hover / リセット CSS） | 32 | html / css / frontend / webdesign / tips | [917a454ea47c42](https://zenn.dev/manase/scraps/917a454ea47c42) |
| SQL / MySQL / MariaDB / PostgreSQL 実践ノート（基本コマンド / トランザクション / エラー対応） | 11 | sql / mysql / postgresql / mariadb / db | [084288b598de17](https://zenn.dev/manase/scraps/084288b598de17) |
| Linux / Shell / Mac 開発コマンド逆引き集（chmod / curl / lsof / ShellScript / PATH） | 15 | linux / shell / mac / cli / shellscript | [613319288adf34](https://zenn.dev/manase/scraps/613319288adf34) |
| Git / GitHub / Node.js / npm / VSCode 開発環境ノート（コマンド一覧 / エラー対応） | 19 | git / github / nodejs / npm / vscode | [2bff571fbe8c73](https://zenn.dev/manase/scraps/2bff571fbe8c73) |
| Web 開発基礎ノート（HTTP / Apache / .htaccess / 画像フォーマット / SVG / Markdown） | 17 | web / http / apache / svg / markdown | [d8ebdf91d639ca](https://zenn.dev/manase/scraps/d8ebdf91d639ca) |
| Leaflet 地図ライブラリ実装レシピ集（Marker / タイル切替 / 表示制限 / レスポンシブ） | 10 | leaflet / javascript / map / gis / frontend | [0325870f9bfd6f](https://zenn.dev/manase/scraps/0325870f9bfd6f) |
| エンジニア思考法・キャリア・習慣化ノート（スキルアップ戦略 / モチベーション / Mental Hack） | 21 | キャリア / エンジニア / 習慣化 / 学習 | [ec82f73b45ec78](https://zenn.dev/manase/scraps/ec82f73b45ec78) |
| **合計** | **383** | | |

## 元記事の参照方法

- Zenn 側: 各スクラップの「収録記事インデックス」のタイトルをクリックすると、GitHub 上の復元 HTML
  （`restored-html/<slug>.html`）が開きます。GitHub の blob 表示のため、HTML はソースとして表示されます。
- ローカル: `restored-html/index.html` をブラウザで開くと、年別の記事一覧から整形済みの全文を参照できます。

## 図版の掲載状況

図版のある 14 テーマに、元記事のスクリーンショット・図版を掲載しています（合計 218 点）。
うち 104 点は要点チートシートの各節へ、テーマの解説を補う図として配置しています。
残りを含む全 218 点は 4 つ目のコメント「記事内の図版」に、元記事での見出し・説明文とあわせて掲載しています。
画像の実体は `wp-content/uploads/` にあり、Zenn からは raw.githubusercontent.com 経由で読み込んでいます。
アフィリエイトバナー（a8.net）は掲載対象から除外しています。

画像の `alt` には、元記事での見出し（無ければ記事タイトル）を入れています。同じ見出しに複数枚ぶら下がる場合は
末尾に「（図 N）」を付けて区別します。`alt` の中では markdown のリンク記法と衝突するため、`[` `]` は全角へ置き換えます。

| テーマ | 図版のある記事数 | 図版点数 | うちチートシート掲載 |
|---|---:|---:|---:|
| JavaScript 配列・オブジェクト操作 | 4 | 5 | 4 |
| JavaScript 言語機能 | 5 | 11 | 7 |
| JavaScript DOM 操作・ブラウザ API | 17 | 41 | 16 |
| React / Next.js | 9 | 15 | 9 |
| Vue / Nuxt.js | 2 | 4 | 4 |
| PHP / Laravel / Concrete5 | 1 | 1 | 1 |
| Python | 2 | 6 | 4 |
| Docker 環境構築 | 6 | 12 | 5 |
| HTML / CSS | 22 | 29 | 20 |
| Linux / Shell / Mac | 1 | 5 | 3 |
| Git / GitHub / Node.js / npm / VSCode | 6 | 28 | 10 |
| Web 開発基礎 | 7 | 23 | 7 |
| Leaflet | 9 | 12 | 12 |
| エンジニア思考法・キャリア・習慣化 | 3 | 26 | 2 |
| **合計** | **94** | **218** | **104** |

## 表記の取り決め

- 記事タイトル・本文中の `[` `]` は、markdown のリンク記法と衝突するため `\[` `\]` とエスケープして投稿します
  （Zenn は CommonMark 準拠のため、半角の `[` `]` として描画されます）。全角へ置き換えると原題の表記が変わるため使いません。
- スクラップはすべて限定公開ですが、リンク先の GitHub リポジトリは public です。復元 HTML と画像は誰でも参照できます。

## 再生成

分類ロジックとスクラップ本文の生成スクリプトは `restored-html/_scripts/` に保存しています。

- `parse_wp_posts.py` — wp_posts.sql から posts.json を生成
- `generate_html.py` — posts.json から復元 HTML を生成
- `categorize.py` — 383 記事を 16 テーマに分類（categorized.json を出力）
- `scrap_meta.py` — スクラップのタイトル・トピック・概要・記事インデックスを生成
- `build_scrap_links.py` — GitHub リンク付きインデックスと図版コメントの markdown を生成（`scrap_link_payload.json` を出力）
- `extract_img_context.py` — 復元 HTML から画像と、その画像が置かれた文脈（直前の見出し・説明文）を抽出（`img_context.json` を出力）
- `cheatsheet_img_map.json` — 要点チートシートのどの節にどの画像を配置するかの対応表（手動で作成）
- `build_inline_images.py` — 説明文の流れに沿って図版を配置した概要・チートシート・索引・図版の markdown を生成（`scrap_inline_payload.json` を出力）
