### 判定系メソッド（some / every / 空判定 / 型判定）

```js
// some: 1つでも条件に合致すれば true / every: すべて合致すれば true
itemPrice.some((v, i, a) => sife >= v);
wishList.every((v, i, a) => sife >= v);

// 配列の空判定と配列判定
if (arr.length === 0) console.log("空配列"); // !arr.length でも同じ (0 は falsy)
Array.isArray(arr); // 配列かどうかの判定 (Boolean)

// Object の空判定: 配列に変換してから length で判定する
Object.keys(obj).length === 0; // Object.entries(obj).length === 0 でも可

// Object 判定: typeof だけでは配列も null も "object" になる
function isObject(val) {
  return typeof val === "object" && val !== null && !Array.isArray(val);
}
```

- some / every のコールバック引数は `(value, index, array)` で、value のみ必須です。返り値は Boolean です。

### 変換・集計（map / filter / reduce / Object.keys・values・entries）

```js
// map: 各要素を加工した「新しい配列」を返す / forEach: 返り値は undefined
const values = projectList.map(p => p.value);
projectList.forEach(p => (p.from = fromData)); // 既存要素への加工

// filter: 条件に true の要素だけの新しい配列（正規表現 test との組み合わせも可）
const robos = list.filter(v => /^ロボ玉/.test(v));

// filter → map の順にすると処理対象を先に絞れる
projectList.filter(p => p.group_name).map(p => p.group_name);

// reduce: 直前の結果を第一引数で受け取り単一値へ集約（第2引数は初期値）
itemPrice.reduce((prev, cur) => prev + cur);        // 初期値省略時は array[0] 開始
prices.reduce((prev, cur) => prev + cur.price, otoosi); // 初期値指定

// Object → 配列変換（返り値が配列なのでメソッドチェーンできる）
Object.keys(obj);    // key の配列
Object.values(obj);  // value の配列
Object.entries(obj); // [key, value] の配列
Object.entries(cart).map(([key, value]) => ({ [key]: value })); // 分割代入 + ブラケット記法で再構成

// map 内の条件分岐で return しない要素は undefined になるため filter で除去する
nums.map(n => { if (n % 2 === 0) return n; }).filter(v => v !== undefined);
```

- 使い分けの基準: 既存要素への加工なら forEach、加工結果の新配列が必要なら map、条件で絞った新配列が必要なら filter です。
- forEach は break / continue が使えません。回数制御は第 2 引数の index の条件分岐か for 系のループ構文で行い、最終回の処理は `index + 1 === array.length`（または別途カウンタ）で判定します。

### 検索（indexOf / lastIndexOf / findIndex / find）

```js
// indexOf: 最初に一致した index（無ければ -1）。第2引数は検索開始位置
arr.indexOf("ロボ玉");        // 0
arr.indexOf("ロボ玉", 1);     // 2

// lastIndexOf: 最後に一致した index。第2引数は「どこまで検索するか」
arr.lastIndexOf("ロボ玉");    // 4

// findIndex: コールバックの条件に最初に合格した index
data.findIndex(d => d.name === "ロボ玉試作1号機");

// find: 条件を満たす最初の要素そのもの（無ければ undefined）
userList.find(u => u.id === project.manage_user_id)?.name ?? "";

// 数値配列の最小値・最大値はスプレッド展開で取得し、find で該当要素へ戻す
const minNum = Math.min(...idList); // 最大値は Math.max(...idList)
cardList.find(card => card.id === minNum);
```

- indexOf の引数はプリミティブ値、findIndex の引数はコールバック関数です。Object の配列や複合条件の検索には findIndex / find を使います。
- find の結果に `?.` と `??` を続けると、未発見時 (undefined) の既定値をそのまま指定できます。

### 削除・置換・重複排除（splice / delete / Set）

```js
// 単一値の削除: indexOf (または findIndex) で index を取得して splice
arr.splice(arr.indexOf(target), 1);

// 複数値の削除: 除外リストを includes で判定して filter
cats = cats.filter(v => !noCats.includes(v));

// 置換: findIndex + splice の第3引数で削除と挿入を同時に行う
const i = list.findIndex(d => d.val === "Saitama");
if (i !== -1) list.splice(i, 1, { order: 2, val: "Gunmar" });

// Object の key&value 削除: delete 演算子（返り値は Boolean）
delete robotama.type; // delete robotama["hamFlag"] も可

// 重複排除: Set は重複値を格納できない特性を利用する
const unique = [...new Set(list)];          // または Array.from(new Set(list))
// filter + indexOf 版（最初に見つかった index と一致する要素だけ残す）
const primary = list.filter((v, i) => list.indexOf(v) === i);
// Object 配列の重複排除は findIndex で id を比較
merged.filter((item, i, a) => a.findIndex(e => e.id === item.id) === i);
```

- splice は index 位置から指定個数を削除し、第 3 引数以降を挿入する破壊的メソッドです。削除対象が見つからないと indexOf / findIndex は -1 を返すため、`!== -1` を確認してから splice します。
- 「1 回しか出現しない要素」だけを残す場合は、`countObj[n] = (countObj[n] || 0) + 1` の形で出現回数を Object にカウントし、カウントが 1 のものだけを抽出します。

### コピー・マージと破壊的メソッドの扱い

```js
// 参照渡しコピー (const refCopy = arr;) は保管場所を共有するため片方の変更が両方に反映される

// 値渡しコピーの3手段
const c1 = arr.concat();
const c2 = arr.slice();
const c3 = [...arr];

// Object のコピー・マージ
const o1 = Object.assign({}, obj);          // 第1引数が空 Object ならコピー
const merged = { ...tokyo, ...gunma };      // 重複 key は後から展開した方で更新される
// Object.assign(momo, hakutou) は第1引数の Object を直接加工する点に注意

// ディープコピー（ネストした Object も別実体になる）
const deep = JSON.parse(JSON.stringify(obj));

// Object 同士の値の比較: === は参照比較のため中身が同じでも false になる
function deepEqual(a, b) {
  if (a && b && typeof a === "object" && typeof b === "object") {
    const k1 = Object.keys(a), k2 = Object.keys(b);
    if (k1.length !== k2.length) return false;
    for (const key of k1) {
      if (!k2.includes(key) || !deepEqual(a[key], b[key])) return false;
    }
    return true;
  }
  return a === b; // Object でなければ単純比較
}
```

- 破壊的メソッド一覧: push / pop / shift / unshift / splice / sort / reverse / fill / copyWithin。呼び出し元の配列自体を変更するため、事前に `[...arr]` 等でコピーしてから操作すると元配列の意図しない変更を避けられます。非破壊的メソッドは返り値に注目して扱います。
- `Object.preventExtensions()` で拡張不可にした Object へ Strict Mode でプロパティ追加すると `TypeError: Cannot define property xxx, object is not extensible` が発生します。回避策は「拡張不可にする前に追加」「Strict Mode を外す」「ディープコピーしてから追加」の 3 つです。

### プロパティアクセス・存在確認・分割代入

```js
// ドット記法とブラケット記法: key 名に変数を使えるのはブラケット記法のみ
cat.name = "momo";
fruitsKey.forEach(f => console.log(cartFruits[f])); // 動的 key アクセス

// key の存在確認
obj.hasOwnProperty("from"); // Object 自身が持つ key のみ true
"from" in obj;              // プロトタイプチェーン上の key も true

// Object の分割代入
const { value, from } = obj;               // key 指定で取り出し
const { id: robotamaId } = obj;            // 別名を付ける
const { id, ...params } = obj;             // 残りをまとめて受ける
const { likeFood = "たこ焼き" } = obj;      // default 値（元に key があれば上書きされる）
const { status: { power } } = obj;         // ネストした Object から取り出し

// 配列の分割代入: 先頭から順に格納。「,」でスキップ、... で残りを格納
const [robo1, , robo2, ...rest] = robotamaDev;
```

- hasOwnProperty と in 演算子の差は、プロトタイプに設定された key の扱いで現れます（hasOwnProperty は false、in は true）。
- Object の配列から一部の key だけ抽出するときは `map(p => ({ value: p.value, from: p.from }))` の形にします。抽出 key が多い場合は key 名の配列を用意し、ブラケット記法で詰め替えます。

### ループ構文と文字列・URL 加工

```js
// for-in: Object から key を取り出す（取り出し順は保証されない）
for (const key in obj) { const val = obj[key]; }

// for-of: 列挙可能なオブジェクト (Array, Map, String など) から value を順に取り出す
for (const val of arr) { }
// Object に使う場合は Object.values() 等で配列化してから
for (const val of Object.values(obj)) { }

// URL の最後の Path を削除: split → pop → join
const parts = url.split("/");
parts.pop();
const trimmed = parts.join("/");
```

- for-in は順序が保証されないため Object 専用の key 取り出しに、for-of は配列などの value 取り出しに使い分けます。単体の Object に for-of は使えません。
- split は文字列を区切り文字で分割して文字列の配列を返し、join は配列を区切り文字（省略時は ","、空文字なら区切りなし）で連結した 1 つの文字列を返します。pop は最後の要素を取り除いて返す破壊的メソッドです。
- 配列の最後の要素の取得は、pop()（破壊的）、`array[array.length - 1]`、`array.slice(-1)[0]` の 3 通りがあります。

### 実務ロジック（シャッフル / グループ分け / 変更検知 / 日付配列）

```js
// 配列シャッフル: 末尾から乱数 index の要素と入れ替える
const shuffleArray = (array) => {
  const cloneArray = [...array];
  for (let i = cloneArray.length - 1; 0 <= i; i--) {
    const randomNum = Math.floor(Math.random() * (i + 1)); // 0 <= randomNum <= i の整数
    const tmpStorage = cloneArray[i];      // 一時保管して保管場所を入れ替える
    cloneArray[i] = cloneArray[randomNum];
    cloneArray[randomNum] = tmpStorage;
  }
  return cloneArray;
};

// 連続した日付の配列: Date を 1 日ずつ加算しながら push
for (const day = new Date("2023-01-01"); day <= end; day.setDate(day.getDate() + 1)) {
  dateList.push(`${day.getFullYear()}/${day.getMonth() + 1}/${day.getDate()}`);
}
```

- `Math.floor(Math.random() * (n + 1))` で 0 以上 n 以下の整数を得ます（Math.random() は 0 以上 1 未満の乱数、Math.floor() は引数以下の整数を返します）。
- 属性が重複しないグループ分けは「属性だけの配列 → Set で一意化 → 属性別の多次元配列を作成 → 各配列をシャッフル → 各属性の先頭から定員数まで `push` と `splice(0, 1)` で取り出す」の手順で実装できます。余った要素は最終ループで追加します。
- 編集フォームの変更検知は、初期 Data と編集後 Data の比較で実装します。ネストした Object を含む場合は、再帰で `group_description.title` 形式の key リストを作って 1 項目ずつ比較するか、前述の deepEqual 関数で全体を比較します。
