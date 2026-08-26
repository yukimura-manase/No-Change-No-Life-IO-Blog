### HTTP 基礎

HTTP (Hypertext Transfer Protocol) は、Web クライアントと Web サーバーが情報をやり取りするためのプロトコルで、1 つのリクエストに対して 1 つのレスポンスを返すルールになっています。通信フローは「① クライアントがリクエスト送信 → ② サーバーが受信・処理 → ③ サーバーがレスポンス送信 → ④ クライアントが受信・処理」の 4 段階です。シンプルな仕組みのため REST API の通信プロトコルにも採用されています。ステータスコードはサーバー処理の結果を表す 3 桁の番号で、何番台かで通信の状態が分かります。

| 番台 | 分類 | 代表例 |
|---|---|---|
| 100 番台 | 情報レスポンス (処理中) | - |
| 200 番台 | 成功レスポンス | 200 OK / 201 Created (リソース作成) / 202 Accepted (受理済・処理未完了) |
| 300 番台 | リダイレクション | 301 Moved Permanently (恒久的移転) / 302 Found (一時的移転) |
| 400 番台 | クライアントエラー | 400 Bad Request / 401 Unauthorized / 403 Forbidden / 404 Not Found / 405 Method Not Allowed / 413 Payload Too Large |
| 500 番台 | サーバーエラー | 500 Internal Server Error / 502 Bad Gateway (ゲートウェイ・プロキシでのエラー) |

### Apache 設定 (.htaccess)

**Basic 認証**は、`.htpasswd` (`ID:暗号化Password` 形式で記述) と `.htaccess` の 2 ファイルで実装します。パスワードは暗号化されていないと認証が動作しません。`.htpasswd` は `htpasswd -c <ファイル名> <ユーザー名>` (新規作成)、`-c` なし (ユーザー追加)、`-D` (削除) でも生成できます。

```apache
# AuthUserFile には .htpasswd までのフルパスを指定します
AuthUserFile /path/to/.htpasswd
AuthGroupFile /dev/null
AuthName "Input ID and Password"
AuthType Basic
Require valid-user
```

- `AuthGroupFile` はグループを使わない場合 `/dev/null` を指定します。
- `Require valid-user` は ID / Password を知るすべてのユーザーにアクセスを許可します。
- フルパスが不明なレンタルサーバーでは `<?php echo __FILE__; ?>` を対象ディレクトリに置いてアクセスすると確認できます。

**mod_rewrite によるスマホ判定リダイレクト**。`RewriteCond %{変数名} (一致パターン) [フラグ]` で条件を絞り、`RewriteRule (一致パターン) (置換先) [フラグ]` で URL を書き換えます。

```apache
<IfModule mod_rewrite.c>
  RewriteEngine on
  RewriteBase /
  # iPhone または Android+Mobile を含む UA を対象 ([NC] = 大文字小文字を区別しない)
  RewriteCond %{HTTP_USER_AGENT} (iPhone|Android.*Mobile) [NC]
  # PC 版サイト選択時 (?mode=pc) は除外
  RewriteCond %{QUERY_STRING} !mode=pc
  # [R] = リダイレクト、[L] = 書き換え規則の最終行 (以降の RewriteRule を無視)
  RewriteRule ^members-only-page$ /members-only-smart-phone/ [R,L]
</IfModule>
```

**IP アドレス制限**。`%{REMOTE_ADDR}` に接続元 IP が入り、`%{HTTP:X-Forwarded-For}` にはリバースプロキシ経由時の接続元 IP が入ります (なければ空文字)。ロードバランサー配下では X-Forwarded-For も確認する必要があります。

```apache
<IfModule mod_rewrite.c>
  RewriteEngine on
  RewriteBase /
  # 許可 IP 以外を判定 (Proxy 考慮で REMOTE_ADDR と X-Forwarded-For を連結して確認)
  RewriteCond ,%{REMOTE_ADDR},%{HTTP:X-Forwarded-For}, ,!155\.155\.3\.177,
  # 対象ページを 403 Forbidden にする ([F] フラグ)
  RewriteRule ^(dashboard|manual)(.*) - [F]
</IfModule>
```

### Apache 設定 (httpd.conf)

**タイムアウトと KeepAlive**。httpd.conf に追記し Apache を再起動すると反映されます。

```apache
Timeout 300
KeepAlive On
MaxKeepAliveRequests 100
KeepAliveTimeout 15
```

- `Timeout`: データ送受信の待ち時間 (秒)。デフォルトは 60 秒です。
- `KeepAlive On`: 1 つの TCP コネクションで複数の HTTP リクエストを処理します。画像・CSS を多数読み込むサイトで性能が向上します。
- `MaxKeepAliveRequests`: 1 接続あたりの最大リクエスト数 (100 程度で不足しません)。
- `KeepAliveTimeout`: コネクション維持の最長時間 (秒)。大きい値は同時接続が多い際にコネクション不足を招くため、一般的には数秒を指定します。

**SSI インジェクション対策**。SSI はサーバー側で HTML にプログラムを埋め込む技術で、入力フォーム経由で OS コマンドを実行される脆弱性 (SSI インジェクション) の原因になります。`IncludesNOEXEC` を指定すると exec を除いた SSI だけが使用可能になります。

```apache
<Directory "${SRVROOT}\htdocs\App">
    Options +IncludesNOEXEC
</Directory>
```

**ディレクトリ一覧の非表示**。`DirectoryIndex` のファイルがない場合に表示されるディレクトリ一覧を無効にするには、`Options` から `Indexes` を外すか `-Indexes` を指定します (結果は同じです)。

```apache
<Directory "${SRVROOT}\htdocs\App">
    Options -Indexes +FollowSymLinks
</Directory>
```

### User-Agent 判定 (クローラー / スマホ)

JavaScript では `navigator.userAgent` を正規表現で確認して、一般ユーザーと Web クローラーを判定できます。

```js
const userAgent = navigator.userAgent;
// 一般的なクローラー判定 (Python / Scrapy も含める場合は |Python|Scrapy を追加)
const isCrawler = /bot|googlebot|crawler|spider|robot|crawling/i.test(userAgent);
```

- スクレイピング bot は User-Agent を容易に書き換えられるため、UA だけでは確実な判定はできません。
- サーバー側 (Apache) でのスマホ判定は前述の `RewriteCond %{HTTP_USER_AGENT}` を使用します。

### 画像フォーマットの使い分け (PNG / JPEG / SVG / JFIF)

| 形式 | 圧縮 | 特徴 | 向いている用途 |
|---|---|---|---|
| PNG (Portable Network Graphics) | 可逆 | 透過処理が可能。情報損失なし。ファイルサイズは JPEG より大きくなる場合あり | 透過が必要なアイコン・ロゴ・線画 |
| JPEG (Joint Photographic Experts Group) | 非可逆 | 容量を小さくできるが、編集・再圧縮で画質が劣化。透過不可 | 写真などグラデーション・トーンの多い画像 |
| SVG (Scalable Vector Graphics) | ベクター | XML ベースのベクターデータ。拡大縮小しても画質が劣化せず、テキストエディタや CSS で編集可能。写真には不向き。古いブラウザは未サポート | 拡大縮小するアイコン・ロゴ、CSS でカスタマイズする画像 |

- JFIF (.jfif) は JPEG File Interchange Format の略で JPEG 系フォーマットです。拡張子を `.jfif` から `.jpeg` に変更するだけで JPEG ファイルとして開けます。

### SVG の実装 Tips

SVG はファイル Path をブラウザに読み込ませる (`file://...image.svg`) か、SVGViewer (svgviewer.dev) で画像イメージを確認できます。HTML にそのまま埋め込め、class を付与して外部 CSS からスタイルを適用できます。

```html
<svg class="btn" width="199" height="31" viewBox="0 0 199 31"
     fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect width="199" height="31" rx="15.5" fill="rgb(14, 125, 255)" />
  <!-- text タグで文字を挿入。font-family を明示するのがポイント -->
  <text x="50%" y="61%" font-size="10" fill="white"
        font-family="Arial" text-anchor="middle" dy=".1em">
    ボタン文言
  </text>
</svg>
```

- SVG 内のテキストは画像として扱われず、表示側の OS・ブラウザのフォント環境の影響を受けます。iOS・Safari でゴシック体が明朝体に変わる事例が発生します (JPG / PNG ではテキストも画像化されるため起きません)。
- 対策は 2 つです。① テキストをアウトライン化する (Adobe XD 等)、② `font-family="Arial"` のように各 OS・ブラウザが対応しているフォントを text タグに明示します。
- 素材・加工ツール: Tabler-icons.io / ICOON MONO (SVG 素材)、I love Img (サイズ変更)、Adobe Express (PNG→SVG 変換)、SVG to PNG (SVG→PNG 変換)。

### Markdown 記法の要点

Markdown はマークアップ言語 (HTML) を簡潔に記述できるようにしたもので、最終的に HTML へ変換されます。HTML タグとの併用も可能で、VSCode では右上の「プレビューを横に表示」アイコンで確認できます。

```markdown
## 見出し (# の数 = h タグのレベル)
- リスト (* または -、親子はインデント)
1. 番号付きリスト
[表示文字](URL)        <!-- リンク -->
![代替テキスト](画像URL) <!-- 画像。サイズ指定は img タグを使用 -->
**太字** / *イタリック* / ~~打ち消し~~
> 引用 (>> で多重引用)
`インラインコード` / ```コードブロック```
--- (水平線: -, *, _ を 3 つ以上)
```

- 改行は行末に半角スペース 2 つ、または `<br/>` タグをそのまま記述します。
- 空白行を挟むと段落になります。
- 折りたたみは HTML の `<details><summary>` タグで表現します。

### その他 (AWS 略称 / Lighthouse / Web ツール)

**AWS の主要な正式名称**: EC2 = Elastic Compute Cloud、S3 = Simple Storage Service、IAM = Identity and Access Management、VPC = Virtual Private Cloud、VPN = Virtual Private Network。

**Lighthouse** (Chrome DevTools) で SEO・Web アクセシビリティのスコアを測定できます。サイト全体の測定は「モード: ナビゲーション」、1 ページのみの測定は「モード: スナップショット」を使い、「ページ読み込みを分析」ボタンで測定を開始します。結果には項目別スコアと改善のヒントが表示されます。

**開発で使用できる Web ツール**: JSONきれい (JSON 整形と形式チェック)、Canva (デザイン作成)、I/O 3000 (Web デザインギャラリー)、MyEdit (背景透過・ノイズ除去などの画像加工)、remove bg (背景削除、API 提供あり)、x-icon editor (アイコン作成)。
