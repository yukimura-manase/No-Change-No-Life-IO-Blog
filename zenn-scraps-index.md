# Zenn スクラップ 対応表

`db-sql/wp_posts.sql` から復元した公開記事 383 本を 16 のテーマに整理し、
Zenn のスクラップ（すべて **限定公開**）に投稿したものの対応表です。

各スクラップは 3 つのコメントで構成しています。

1. 概要（対象テーマと記事本数）
2. 要点チートシート（元記事本文から抽出した再利用可能な知識）
3. 収録記事インデックス（公開日・タイトル・復元 HTML のファイル名）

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

インデックスに記載したファイル名は、`restored-html/` 直下の復元 HTML に対応します。
`restored-html/index.html` をブラウザで開くと、年別の記事一覧から全文を参照できます。

## 再生成

分類ロジックとスクラップ本文の生成スクリプトは `restored-html/_scripts/` に保存しています。

- `parse_wp_posts.py` — wp_posts.sql から posts.json を生成
- `generate_html.py` — posts.json から復元 HTML を生成
- `categorize.py` — 383 記事を 16 テーマに分類（categorized.json を出力）
- `scrap_meta.py` — スクラップのタイトル・トピック・概要・記事インデックスを生成
