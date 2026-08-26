### メディアクエリとレスポンシブ対応

```css
/* 従来の書き方 */
@media screen and (min-width: 768px) { /* 768px 以上で適用 */ }
@media screen and (max-width: 767px) { /* 767px 以下で適用 */ }

/* 比較演算子による範囲指定（CSS の機能追加で使用可能） */
@media (400px <= width <= 600px) { /* 400px〜600px の範囲で適用 */ }
```

- メディアクエリを効かせるには、head 内に `<meta name="viewport" content="width=device-width, initial-scale=1.0">` が必要です。この記述がないと反応しません。
- 構文は `@media [メディアタイプ] [論理演算子] [(メディア特性: 値)]` です。メディアタイプ省略時は `all` 扱いで、レスポンシブ対応では `screen` と `and` を使うのが一般的です。
- `min-width` は「以上」、`max-width` は「以下」の指定で、スタイルが切り替わる画面幅をブレイクポイントと呼びます（例: 767px / 768px）。
- 比較演算子 (`>=, <=, >, <`) を使うと、`(min-width: 400px) and (max-width: 600px)` より記述が短くなり、以上・以下の関係が式の形で表せます。

### position プロパティの使い分けと要素の重ね合わせ

```css
/* 親要素を基準点にし、子を絶対位置で重ねる定型 */
.parent { position: relative; }
.child  { position: absolute; top: 19px; left: 19px; }

/* Header の固定（スクロールしても追従） */
.header_area { position: sticky; top: 0; z-index: 999; }

/* 縦横（上下左右）とも中央に配置する定型 */
.position-center {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%); /* x軸, y軸 */
}
```

- 種類は 5 つです。`static`: 通常位置（初期値、top 等も z-index も効かない）／`relative`: 通常位置基準の相対位置／`absolute`: 親要素（`static` 以外を指定した親）基準の絶対位置／`fixed`: Window 基準の絶対位置でスクロールしても固定／`sticky`: スクロールに応じて絶対位置指定を適用します。
- 位置指定は `top / right / bottom / left` を必要なものだけ指定し、px・%・マイナス値が使えます。
- 「親に `relative`、子に `absolute`」の組み合わせが、画像上へのテキスト重ねや複数 SVG を重ねた Icon 組み立ての基本形です。重なり順は `z-index` で制御します。

### aタグのカスタマイズとリンク実装

```html
<!-- ページ内リンク: id(またはname)で到達点、href="#id値"で出発点 -->
<h3 id="abc">ここが到達点</h3>
<a href="#abc">ABC の位置へジャンプ</a>

<!-- 新規タブで開く際は rel="noopener noreferrer" を併記する -->
<a href="https://example.com/" target="_blank" rel="noopener noreferrer">Link</a>
```

```css
a.custom {
  display: block;          /* クリック範囲を親の幅いっぱいに広げる */
  text-decoration: none;   /* 下線を消す */
  color: inherit;          /* 文字色を親要素から継承する */
}
```

- `target="_self"`（同じタブで開く）が Default のため省略できます。`target="_blank"` は、リンク先から `window.opener` 経由で親 Window を参照でき、`window.opener.location = newURL` で親ページの URL を書き換えられる脆弱性があるため、`noopener`（opener を null にする）と `noreferrer`（Referer 情報を送らない・noopener 未サポートブラウザの代替）を両方指定します。
- aタグの中に div を入れる構成でも、`display: block` や `color: inherit` を使わずにクリック範囲や文字色を調整できます。
- HTML タグだけのページ遷移は、aタグの `href` のほか、input / button タグの `onclick="location.href='URL'"` で実装でき、`onclick="history.back()"` で戻るボタンになります。

### 中央寄せ・回り込み・はみ出しコンテンツのスクロール

```css
/* インライン要素（テキスト・img 等）の中央寄せ: 親のブロック要素に指定 */
.img-block { text-align: center; }

/* ブロック要素の中央寄せ: 幅指定 + margin auto */
.box { width: 40%; margin: 0 auto; }

/* スクロールボックス: 基準の高さ + overflow-y */
.scroll-box { height: 500px; overflow-y: auto; }

/* float による回り込みと解除 */
.left  { float: left; }
.right { float: right; }
.clear { clear: both; }
```

- `text-align: center` は「親要素」に付与します。画像そのものに付けても中央寄せになりません。
- `margin: 0 auto` はブロック要素かつ横幅が 100% 未満のときに、設定幅の中で中央配置されます。
- table の横スクロール（スマホ対応）は、table 自体に `overflow` を指定しても効きません。table を div(wrapper) で包み、wrapper に `overflow(-x)` を指定します。あわせて table に `table-layout: fixed`（列幅固定）と `-webkit-overflow-scrolling: touch`（スマホでのスクロール）、td に幅と `white-space: pre-line`（折り返し）を設定します。

### 画像の表示調整（サイズ・アスペクト比・背景画像）

```css
img.icon {
  width: 200px;
  height: 200px;
  object-fit: cover; /* 縦横比を保持し、はみ出す部分はトリミング */
}

.masked-icon {
  background-image: url("./icon.svg");
  background-size: cover;
  background-position: center center;
  background-repeat: no-repeat;
  background-color: gray;             /* 変更後の色 */
  background-blend-mode: color;       /* 背景画像と背景色の混合方法 */
  mask-image: url("./icon.svg");
  -webkit-mask-image: url("./icon.svg"); /* WebKit系(Safari等)向けに併記 */
}
```

- `object-fit` の値: `fill` はアスペクト比を無視して親要素にフィット（縦横比が崩れる）、`cover` は縦横比を保持してはみ出しをトリミング、`contain` は縦横比を保持してボックス内に収める、`scale-down` は contain と cover の小さい方、`none` はリサイズなしです。
- ブラウザは元画像の画質を保ったままサイズ調整して表示できるため、高画質の元画像なら加工せずコードで幅・高さを指定するだけで拡大・縮小できます。適用の優先度は「style 属性の CSS > class の CSS > img タグの width / height 属性」です。
- 単色 SVG の色替えは `mask-image` + `background-color` で実現できます。`background-color` を指定しないと画像自体が表示されません。

### hover 演出と CSS アニメーション

```css
/* hover 時に半透明の背景でハイライト */
.highlight:hover {
  background-color: rgba(0, 255, 0, 0.2); /* RGB + 透明度 */
  border-radius: 8px;
}

/* hover 時に画像を暗くし、重ねた要素を表示 */
.image_container:hover { filter: brightness(60%); }
.text_overlay { position: absolute; opacity: 0; transition: opacity 0.5s; }
.image_container:hover .text_overlay { opacity: 1; }

/* 点滅アニメーション（keyframes） */
.new-badge { animation: newAnime .9s infinite alternate; }
@keyframes newAnime {
  0%   { background: #ffffff; }
  100% { background: #ff0000; }
}
```

- 画像上のオーバーレイ表示は「親に `position: relative`、重ねる要素に `position: absolute` + `opacity: 0`、hover 時に `opacity: 1`」の組み合わせで実装します。
- DevTools の Force state で `:hover` を選択すると、hover 状態の Style を維持して確認できます。
- Loading の Popup は、全画面の `position: fixed` + `background-color: rgba(0,0,0,0.5)` のオーバーレイを `display: none` で隠しておき、JavaScript で `style.display` を block / none に切り替えて開閉します。fetch 完了後に閉じる構成が定型です。
- パンくずリストの区切り「>」は疑似要素で `ul.breadcrumb li~li::before { content: ">"; }` と書きます。`~`（間接セレクタ）により最初の li 以外のすべての li の前に付与されます。

### ブラウザデフォルト Style の無効化と input の環境差異

```css
/* button (input[type="button"] も同じ) のデフォルト Style を消す */
button {
  background-color: transparent;
  border: none;
  cursor: pointer;
  outline: none;
  padding: 0;
  appearance: none;
}

/* input[type="number"] の矢印ボタンを消す（ブラウザ別） */
input[type="number"]::-webkit-outer-spin-button,
input[type="number"]::-webkit-inner-spin-button {
  -webkit-appearance: none; margin: 0;      /* Chrome, Safari */
}
input[type="number"] { -moz-appearance: textfield; } /* Firefox, IE */

/* disabled 状態の input の文字色変更 */
.custom-input:disabled {
  color: #000000de;
  -webkit-text-fill-color: #000000de; /* Safari では必須 */
  opacity: 1;                          /* iOS では必須 */
}
```

```html
<!-- iOS/Safari/Firefox で type=number の数値制約が効かない場合の対策 -->
<input type="number" pattern="[0-9]*"
  oninput="this.value = this.value.replace(/[^0-9]/g, '');" />
```

- リセット CSS には 2 系統あります。デフォルト Style をほぼ完全に打ち消すタイプ（ResetCSS, destyle.css 等）と、ブラウザ間の Style を統一するタイプ（Normalize.css, sanitize.css 等）です。他の CSS より先に読み込まないと、独自 Style が打ち消されます。
- iOS・Safari・Firefox では `input type="number"` の数値のみ入力制約が効かず文字列を入力できる場合があるため、`pattern` 属性と `oninput` での置換を組み合わせて制限します。

### HTML の基礎（script タグの位置・その他の定型）

```html
<head>
  <script>/* DOM 生成前に実行。データ取得など事前準備の処理を記述 */</script>
  <script async>/* 非同期に読み込み・実行。完了を待たずに次へ進む */</script>
  <script defer>/* 読み込み後、DOM のレンダリング完了後に実行 */</script>
</head>
<body>
  <!-- 本文 -->
  <script>/* body 終了タグ直前: DOM 操作はここに書くとエラーにならない */</script>
</body>
```

- HTML は head から body へ上から順に読み込まれます。head 内の JavaScript 実行時点では HTML 構造が DOM に存在しないため、DOM 操作は body 終了タグ直前（または `defer`）に置きます。
- 著作権表示は `<small>© 2022 会社名</small>` の形で実装します。日本はベルヌ条約加盟国のため表記がなくても著作権は発生しますが、侵害の抑止・権利内容の明確化のため慣習的に「©マーク・発行年・著作権者名」の 3 点を記載します。
- class 名の wrapper / container の使い分けに一律の決まりはありません。この記事群では「Wrapper は複数の要素を包む大きな枠組み、Container は 1 つの要素を包む単位」という使い分けを採用しています。
