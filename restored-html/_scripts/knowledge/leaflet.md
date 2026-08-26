### 地図の基本セットアップ（Map インスタンスとタイルレイヤー）

```html
<!-- LeafletのLibraryをLoadする -->
<link rel="stylesheet" href="./node_modules/leaflet/dist/leaflet.css" />
<script src="./node_modules/leaflet/dist/leaflet.js"></script>
<!-- 全面表示にする場合は html/body を height:100% にする -->
<div id="map" style="height: 100%; width:100%;"></div>
```

```js
// 1. Map-Instance を作成する
const map = L.map('map').setView([51.5, -0.09], 3);
// setView([緯度, 経度], ZoomLevel) で初期の中心地点を設定（例はイギリス）

// 2. Web 配信されている地図タイルを読み込み、Map に登録する
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
  attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
  maxZoom: 12, // ズームレベルの最大値
  minZoom: 2,  // ズームレベルの最小値
}).addTo(map);
```

- 手順は「Map インスタンス作成 → 地図タイル読み込み → Marker 追加」の 3 ステップです。`L.map('map')` は id 名 `map` の HTML 要素を地図として初期化します。
- タイル URL には OpenStreetMap のほか、国土地理院（`https://cyberjapandata.gsi.go.jp/xyz/english/{z}/{x}/{y}.png` など）を指定できます。`attribution` は地図右下の出典表記です。

### Marker と Popup の基本

```js
// marker([緯度, 経度]) で作成し、addTo(map) で地図に登録する
L.marker([35.68, 139.69])
  .addTo(map)
  .bindPopup('日本-Robotama') // Popup の表示内容（HTML 可）
  .openPopup();               // Click しなくても開いた状態にする
```

- `bindPopup()` の引数には HTML 文字列を渡せます。`<br>` や `<button>` タグの埋め込みも動作します。
- `openPopup()` を付けると、初期表示時から Popup が開いた状態になります。
- 複数の Marker で `openPopup()` を指定した場合、開かれるのは一番最後の 1 つだけです。

### Marker のクリックイベントと一括生成

```js
// Marker-Instance に .on('click', callback) でイベント登録できる
const japan = L.marker([35.68, 139.69]).addTo(map).on('click', (e) => {
  console.log(`${e.target.name} のCountry-Code = ${e.target.country_code}`);
});
// Marker インスタンスには任意のプロパティを後付けでき、e.target 経由で参照できる
japan.country_code = 1;
japan.name = '日本';
```

```js
// 座標と付随データを Object の配列にまとめ、ループで一括生成する
const countries = [{ id: 1, pos: [35.689444, 139.69167] } /* , ... */];
const markers = [];
for (let i = 0; i < countries.length; i++) {
  markers[i] = L.marker(countries[i].pos).addTo(map).on('click', (e) => onClickMarker(e));
  markers[i].country_id = countries[i].id;
}
```

- クリックイベントのコールバックでは `e.target` が Marker インスタンスを指すため、事前にセットした独自プロパティを処理に使えます。
- 多数の Marker を扱う場合は「座標 + 処理に使うデータ」を 1 Object にして配列化し、ループで生成する構成にします。

### Marker アイコンのカスタマイズ（L.icon）

```js
// 1. Icon インスタンスを作成する
const robotamaIcon = L.icon({
  iconUrl: ['./robotama-icon.png'], // 画像ファイルパス（未指定なら元画像サイズで表示）
  iconSize: [80, 50],               // アイコンサイズ
});

// 2. marker() の第二引数 options で icon にセットする
L.marker([51.5, -0.09], { icon: robotamaIcon }).addTo(map);
```

- 指定できる主なプロパティ: `iconUrl`（画像パス）、`iconRetinaUrl`（モバイル用画像）、`iconSize`（サイズ）、`iconAnchor`（画像のオフセット位置）、`popupAnchor`（Popup の表示位置）です。

### 操作制限オプションと地図の固定埋め込み

```js
const map = L.map('map', {
  zoom: 3,                  // ズームレベル（setView の第二引数でも設定可）
  dragging: true,           // ドラッグでの地図移動
  touchZoom: true,          // クリック / タッチでのズーム
  scrollWheelZoom: false,   // マウスホイールでのズーム
  doubleClickZoom: true,    // ダブルクリックでのズーム
  boxZoom: true,            // Shift + ドラッグでの範囲ズーム
  tap: true,                // タップでのズーム操作
  keyboard: false,          // 矢印・±キーでの操作
  zoomControl: true,        // ズームコントロール UI の表示
  closePopupOnClick: false, // 地図クリック時に Popup を閉じるか
}).setView([51.5, -0.09]);
```

- 操作系オプションは Default がすべて `true`（制限なし）で、要件に応じて `false` にして制限をかける使い方をします。
- User 操作に関する 8 オプション（`dragging` / `touchZoom` / `scrollWheelZoom` / `doubleClickZoom` / `boxZoom` / `tap` / `keyboard` / `zoomControl`）をすべて `false` にすると、地図が固定され操作できない埋め込み表示になります。

### 表示範囲の制限と worldCopyJump

```js
// 方法1: maxBounds オプション（[左上, 右下] の [緯度, 経度] ペア）
const bounds = [[51.5, -0.09], [35.68, 139.69]];
const map = L.map('map', { maxBounds: bounds }).setView([51.5, -0.09], 3);

// 方法2: setMaxBounds メソッド（後から Set した方が適用される）
map.setMaxBounds([[70.35, -28.12], [-49.20, 186.68]]);
```

```js
// 世界地図を左右にパンすると連続コピー側に Marker が表示されない問題の解決
const map = L.map('map', {
  worldCopyJump: true, // 別の「コピー」へパンしたとき元の世界へシームレスにジャンプし、
                       // Marker などのオーバーレイが引き続き表示される
});
```

- 表示範囲は「左上 : 右下」の座標ペアで指定し、範囲外へ移動しようとすると強制的に戻されます。両方設定した場合は後から Set した方が適用されます。
- Leaflet の世界地図は左右に連続する仕様ですが、初期表示の世界にしか Marker が現れません。`worldCopyJump: true` を加えると、地図を移動しても同じ緯度・経度に Marker が表示されます。

### 地図タイルの切り替えとレスポンシブ表示

```js
// L.control.layers() に「表示名: tileLayer」の Object を登録するとタイル切替 UI が付く
L.control.layers({
  "OpenStreetMap": L.tileLayer('https://c.tile.openstreetmap.org/{z}/{x}/{y}.png', { maxZoom: 18 }),
  "地理院 標準地図": L.tileLayer('https://cyberjapandata.gsi.go.jp/xyz/std/{z}/{x}/{y}.png', { maxZoom: 18 })
    .addTo(map), // Default 表示にするタイルへ addTo(map) を付けておく
}).addTo(map);
```

```css
/* PC・Tablet */
@media (768px <= width) { .world-map { height: 500px; width: 70%; margin: 0 auto; } }
/* スマホ */
@media (width <= 767px) { .world-map { height: 350px; width: 80%; margin: 0 auto; } }
```

- 複数タイルの切り替えは `L.tileLayer().addTo(map)` 単体ではなく `L.control.layers()` に登録します。Default で表示するタイルに `addTo(map)` を付け忘れないよう注意が必要です。
- 各タイルサーバーには利用制限があるため、確認のうえ利用します。
- レスポンシブ対応は、地図 div にクラスを付けてメディアクエリで高さ・幅を切り替えて実装できます。`screen.width < 768` の判定で初期の中心座標をスマホ向けに変える実装例もあります。
