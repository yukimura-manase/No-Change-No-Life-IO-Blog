### 要素の取得と HTMLCollection の扱い

```js
document.getElementById('id');       // 指定 id の HTMLElement
document.querySelector('.cls');      // CSS セレクタで最初の 1 件
document.querySelectorAll('div li'); // 該当するすべて (NodeList)

el.parentNode;               // 親要素
el.children;                 // 子要素群 (HTMLCollection)
el.previousElementSibling;   // 前隣の要素
el.nextElementSibling;       // 後に続く要素

// HTMLCollection は配列ではないため、forEach 前に配列へ変換する
[...el.children].forEach(c => console.log(c)); // Array.from(el.children) でも可
```

- `querySelector` は該当要素が複数ある場合、HTML 上でより上部にある最初の要素を返します。
- HTMLCollection・NodeList は `[]` と `length` は使えますが Array メソッドは使えません。

### 要素・テキスト・属性・class・スタイルの操作

```js
// 作成と追加 (DOM へ追加して初めて描画される)
const h2 = document.createElement('h2');
h2.textContent = 'New';
parent.appendChild(h2);              // 親の最後の子として追加
parent.insertBefore(newEl, refEl);   // refEl の直前に追加 (親のメソッドとして呼ぶ)
el.innerHTML = `<li>A</li>`;         // 生成と追加を同時に行う (既存の子は消える)
el.innerHTML += `<p>追記</p>`;       // 追記は +=

parent.removeChild(child);   // 子要素を指定して削除
el.innerHTML = '';           // 子要素をまとめて削除 (textContent = '' でも可)

// テキスト: 取得は el.textContent、代入で上書き、+= で追記、'' で削除

el.getAttribute('href');             // 属性の取得 (未設定なら null)
el.setAttribute('target', '_blank'); // 追加・更新 (既存値は上書き)
el.removeAttribute('id');            // 属性と値を削除

// class は classList 専用プロパティで操作する
el.classList.add('active');      // 追加 (remove: 削除)
el.classList.contains('active'); // 存在確認 (boolean)
el.classList.toggle('active');   // あれば削除、なければ追加

el.style.color = 'blue';
el.style.textDecoration = 'underline';  // 「-」入りプロパティはキャメルケース
el.style.cssText = 'color: red; font-size: 20px;'; // 複数まとめて指定
```

- class 属性は 1 タグに複数設定されるため、上書きされる `setAttribute` や全削除の `removeAttribute` では機能不足で、`classList` を使います。
- 表示/非表示は `el.hidden = true/false` か `el.style.display = 'none'/'block'` で切り替えます。`hidden` 属性は `display: block` などの適用で無効化されます。適用中の値は `getComputedStyle(el).display` で確認できます。

### イベント登録と実行タイミング

```js
(() => {})();                                      // 即時関数: script 到達時点で実行
document.addEventListener('DOMContentLoaded', fn); // HTML 読み込み時点 (画像は待たない)。複数登録可
window.onload = fn;                  // 全データ読み込み完了時。複数あると最後の 1 つだけ実行
window.addEventListener('load', fn); // 同タイミングだが複数登録してもすべて実行

btn.onclick = fn; // クリック (ondblclick: ダブルクリック, oncontextmenu: 右クリック)
checkbox.addEventListener('change', fn); // checkbox.checked (true/false) で判定
const idx = select.selectedIndex;                      // 選択中 option の index
const sel = [...select.options].find(o => o.selected); // selected フラグで探す方法

window.addEventListener('resize', () => {
  const w = window.innerWidth, h = window.innerHeight; // 表示領域の幅・高さ
});

// リロード検知・更新検知
performance.getEntriesByType('navigation')[0].type === 'reload'; // navigate/reload/back_forward/prerender
window.addEventListener('beforeunload', fn); // 更新・離脱の直前
window.addEventListener('unload', fn);       // 更新された直後
```

- `window.performance.navigation.type` でも判定でき、0=リンク遷移、1=リロード、2=履歴移動、255=それ以外です。
- `disabled` の true/false 切り替えと `change` イベントの組み合わせで「チェックするまでボタンを押せない」制御を実装できます。

### スクロール操作と読了判定

```js
scrollTo(0, 0);                          // 絶対座標 (x, y) へスクロール。(0,0) で最上部へ
const rect = el.getBoundingClientRect(); // 要素の座標情報 (rect.top など)
scrollTo(0, rect.top);                   // 要素の位置までスクロール

el.scrollIntoView({ behavior: 'smooth', block: 'center' }); // 要素が画面中央に来るようスクロール

// スクロール Box を最後まで読んだかの判定 (利用規約の読了チェックなど)
box.onscroll = (e) => {
  const t = e.target; // scrollHeight = clientHeight + scrollTop の関係
  if (Math.abs(t.scrollHeight - t.clientHeight - t.scrollTop) < 1) {
    checkbox.disabled = false;
  }
};
```

- `scrollHeight` は非表示部分も含む全体の高さ、`clientHeight` は表示中の高さ、`scrollTop` はスクロール済みピクセル数です。
- `scrollTop` は丸められない数値、他 2 つは丸められるため、末尾到達は差の絶対値が 1 未満かで判定します (MDN 記載の方式)。

### URL・クエリパラメーター・ページ遷移

```js
window.location.href;   // アクセス中の URL (代入すると同タブで遷移)
window.location.origin; // BaseURL (protocol + hostname + port の連結でも作れる)
window.open(url);                // 新規タブで開く
window.open(url, null, 'popup'); // 新規ウィンドウ (width/height 等も指定可)

new URLSearchParams({ keyword: 'a', tag: 'b' }).toString(); // 'keyword=a&tag=b'
const u = new URL(window.location.href);
u.searchParams.set('key', 'val');   // 同一 key は上書き (append は複数可)
u.searchParams.get('key');
u.searchParams.delete('key');

// URL インスタンスを使わない文字列処理 (部分 Path でも動く)
url.match(/\?(.*)/);                          // ? 以降の有無判定と取得
url.substring(0, url.indexOf('?'));           // ? より前の部分
const noCache = `${path}?time=${Date.now()}`; // CacheBuster 用タイムスタンプ付与

// クエリ文字列 => Object 変換 (逆は new URLSearchParams(obj).toString())
[...new URLSearchParams('?a=1&b=2').entries()]
  .reduce((o, e) => ({ ...o, [e[0]]: e[1] }), {}); // {a: '1', b: '2'}

// URL 文字列・画像ファイルの判定
function isUrl(s) { try { new URL(s); return true; } catch { return false; } }
const imageRegex = /\.(gif|jpe?g|tiff?|png|webp|bmp)$/i;
```

- クエリパラメーターは `?` で開始し、`key=value` を `&` で連結、`#` のページ内リンクは全パラメーターの後に付けます。
- `URL()` コンストラクタは不正な文字列で TypeError をスローするため、try-catch で判定関数にできます。

### Cookie と Web Storage

```js
document.cookie = 'robotama=ロボ玉'; // 1 度に 1 つ。同じ key への再代入で更新
document.cookie = `gunma=${encodeURIComponent('神聖グンマー帝国')}`; // エンコードして保存

// 有効期限 (両方あると max-age が優先される)
document.cookie = 'a=1; max-age=300';                   // 秒数指定
document.cookie = `b=2; expires=${date.toUTCString()}`; // 日付指定

// Get: 'key1=value1; key2=value2' 形式の文字列を分解して取り出す
for (const c of document.cookie.split('; ')) {
  const [key, value] = c.split('=');
  if (key === 'gunma') console.log(decodeURIComponent(value));
}

document.cookie = 'a=; max-age=0'; // 削除 (expires=過去日付でも可)

sessionStorage.setItem('rejectFlag', true); // セッション終了まで保持 (getItem で取得)
localStorage.setItem('key', 'value');       // ブラウザに永続保持
```

- Cookie 同意バナー (GDPR 対応) の実装ロジック: 同意で Cookie に Flag を Set、拒否で全 Cookie を `max-age=0` で削除して sessionStorage に拒否 Flag を Set、両 Flag がないユーザーにのみ表示します。拒否ボタンのないバナーや閲覧を同意とみなす方式は GDPR・改正個人情報保護法上、違法とされています。
- Cookie・sessionStorage は DevTools のアプリケーション画面から確認・編集・削除できます。

### 通信・非同期・タイマー・Web Worker

```js
// Fetch API (ブラウザ標準・install 不要)。then() は fetch と json() で 2 段階必要になり
// ネストが深くなるため、try-catch-finally + await の記法が推奨されている
try {
  const res = await fetch(url);
  if (res.ok) {                    // 成功可否は res.ok (他に status, headers, url など)
    const data = await res.json(); // 他に text() / blob() / arrayBuffer() / formData()
  }
} catch (e) { /* 通信失敗時 */ } finally { /* Loading 終了など必ず実行する処理 */ }

// POST は method を指定する (省略時は GET)
await fetch(url, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ msg: 'ロボ玉' }), // フォーム形式は FormData、URL エンコード形式は URLSearchParams
});

const tid = setTimeout(fn, 1000);  clearTimeout(tid);  // 一定時間後に 1 回
const iid = setInterval(fn, 1000); clearInterval(iid); // 一定間隔で繰り返し

// sleep 関数 (標準の sleep はないため setTimeout + Promise で作る)
const sleep = (ms) => new Promise(resolve => setTimeout(resolve, ms));
await sleep(3000);

// Web Worker: メインとは別スレッドでのバックグラウンド処理
onmessage = (event) => { postMessage(`${event.data}なのだ！`); }; // worker.js 側
const worker = new Worker('./worker.js');                         // メイン側
worker.onmessage = (event) => console.log(event.data);
worker.postMessage('入力データ');
```

- Web Worker からは DOM・window・document・parent にアクセスできません。データは共有ではなく複製されて受け渡されます。

### デバッグ・ダイアログ・ブラウザ機能の小技

```js
console.log({Robotama});                   // {変数} で変数名を key にして出力
console.log('name:', JSON.stringify(obj)); // JSON 文字列化で構造を 1 行表示
console.dir(obj);   // プロパティの対話的リスト (console.table は Table 形式)
console.log / info / warn / error;          // ログレベル (warn は黄色、error は赤色表示)
console.group('label'); console.groupEnd(); // ログをグループ化 (groupCollapsed は初期状態が閉)
console.time('t'); console.timeLog('t'); console.timeEnd('t'); // 処理時間の測定

alert('メッセージ');                     // 通知 (改行は \n)
const yes = confirm('よろしいですか？'); // true/false が返る
const text = prompt('入力してください'); // 入力文字列 or null (キャンセル時)

// dialog タグ (各ブラウザ対応済み)
dialog.showModal(); // open 属性 + top-layer + backdrop を付けて表示
dialog.close();     // open 属性を外して非表示 ('close' イベントで検知可能)
dialog.addEventListener('click', (e) => {
  if (e.target === dialog) dialog.close(); // 背景クリックで閉じる (内側は div で覆い padding: 0 にする)
});

// ファイルダウンロード: <a href="path" download="別名"> または DOM 操作で
const a = document.createElement('a');
a.href = 'data:text/plain;charset=utf-8,' + encodeURIComponent(text); // Fetch したデータも書き込める
a.download = 'example.txt';
document.body.appendChild(a); a.click(); document.body.removeChild(a);

navigator.userAgent.match(/iPhone|Android.+Mobile/);    // userAgent でスマホ判定
window.matchMedia('(max-device-width: 640px)').matches; // 画面幅で判定 (境界は決め打ちが必要)

crypto.randomUUID(); // 36 文字の v4 UUID (ブラウザ・Node.js 対応。バージョン要確認)
```

- `html:has(dialog[open]) { overflow: hidden; }` で Dialog 表示中の背景スクロールを停止でき、`dialog::backdrop` で背景色を変更できます。
