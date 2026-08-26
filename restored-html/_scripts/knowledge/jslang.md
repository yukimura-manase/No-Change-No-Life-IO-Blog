### 型・データの判定

```js
// typeof は型の文字列を返す（null だけは 'object' になる点に注意）
typeof '' === 'string';
typeof [] === 'object';        // 配列も object
typeof null === 'object';      // 歴史的経緯による特殊な判定
typeof undefined === 'undefined';

// instanceof は Object が特定の Class に属するかを判定（継承元も true）
[1, 2, 3] instanceof Array;    // true
[1, 2, 3] instanceof Object;   // true（Array の親 Class）
true instanceof Boolean;       // false（Primitive 型には使えない）

// in 演算子は key の存在確認（key 名は文字列で書く）
'make' in { make: 'Nissan' };  // true

// クラス名（Prototype 名）の取得
'白桃'.constructor.name;       // 'String'
({}).constructor.name;         // 'Object'
```

- falsy になる値は `false, 0, "", null, undefined` の 5 つです。`Boolean([])` と `Boolean({})` は true になります。
- JSON 文字列かどうかは `JSON.parse()` を `try-catch` で包み、例外が出たら false を返す関数で判定します（typeof では 'string' としか判定できません）。

### null・undefined の安全な扱い（?. と ??）

```js
// ?.（Optional Chaining）: 参照先が null/undefined でもエラーにならず undefined を返す
const title = book?.title;            // book が undefined でも TypeError にならない

// ??（Null 合体演算子）: 左辺が null/undefined のときだけ右辺を返す
const eat = robotama?.like ?? 'ひまたねが好き！';

// null/undefined なら空文字に変換するイディオム（画面出力用）
return `${val ?? ''}`;
// 三項演算子で書くと次と同等
// return (val === undefined || val === null) ? '' : `${val}`;
```

- `??` は `0` や空文字などの falsy 値では左辺をそのまま返します。null/undefined 限定の分岐に使えます。
- `?.` と `??` を組み合わせると、null/undefined 時のフォールバック処理を短く書けます。

### 非同期処理（Promise / async・await）

```js
// Promise の状態は pending → fulfilled（resolve 時）/ rejected（reject 時）
new Promise((resolve, reject) => {
  setTimeout(() => (successFlag ? resolve('成功') : reject('失敗')), 1000);
})
  .then((val) => console.log(val))     // resolve 後に実行
  .catch((err) => console.log(err))    // reject 後に実行
  .finally(() => console.log('結果に関係なく実行'));

// Promise.all: 全部 resolve したら次へ（1 つでも reject なら then は実行されない）
Promise.all([promiseA, promiseB]).then(([a, b]) => {});
// Promise.race: どれか 1 つが resolve したら次へ

// async 関数は返り値を必ず Promise でラップして返す
const fetchData = async () => 'data';
fetchData().then((v) => console.log(v));

// await は async 関数内でのみ使用可能。then チェーンの省略記法
const AsyncAllFunc = async () => {
  const p1 = PromiseCalc(10);   // 先に全部起動しておき、
  const p2 = PromiseCalc(100);
  console.log([await p1, await p2]);  // await で並列に結果を受け取る
};
```

- JavaScript はシングルスレッドで、同期処理のみでは重い処理中に他の処理がブロックされます。非同期処理は完了を待たずにバックグラウンドで実行される仕組みです。
- `then` の第 2 引数（エラーハンドリング）と `catch` が両方ある場合、`then` の第 2 引数が優先されます。
- 例外処理は `try` に通常処理、`catch` に異常系、`finally` に成否と無関係に実行する処理を書きます。意図的なエラーは `throw new Error('メッセージ')` で発生させ、`error.message` でメッセージのみ取得できます。

### 制御構文とループ

```js
// switch は 1 つの値を多くの case と照合する場合に向く（複雑な条件は if 向き）
switch (val) {
  case 'ロボ玉':          // case を重ねると複数の値に同じ処理を適用できる
  case 'ロボ玉試作1号機':
    return 'ロボ玉開発計画';   // break か return がないと後続の case も実行される
  default:
    return 'その他';           // 最後なので break 不要
}

// do-while は条件判定の前に必ず 1 回は実行される
do { /* 処理 */ } while (loopFlag);

// for-of で index も取得する: entries() + 分割代入
for (const [index, num] of numList.entries()) {
  console.log(`index: ${index}, num: ${num}`);
}
```

- for / while では `break`（強制終了）と `continue`（スキップ）が使えます。条件を false にするロジックがないと無限ループになります。
- TypeScript で `entries()` を使うと、`target` が ES5 以下の場合に Type IterableIterator エラーが発生します。`tsconfig.json` の `compilerOptions` に `"downlevelIteration": true` を追加すると解決します。

### 正規表現による判定とバリデーション

```js
// test() は true/false を返す。^（先頭）と $（末尾）の付け方で一致方法を切り替える
/^ロボ玉$/.test(str);          // 完全一致
/ロボ/.test(str);              // 部分一致
/^ハム/.test(str);             // 前方一致
/太郎$/.test(str);             // 後方一致
/^(ももちゃん|白桃さん)$/.test(str);  // 複数パターンは ( | ) で列挙
/gunmar/i.test(str);           // i フラグで大文字小文字を区別しない

// 正規表現に変数を使う場合は RegExp クラスを使う
const reg = new RegExp(`^${searchStr}$`);
reg.test(target);

// 拡張子チェック（i を付けると大文字拡張子も許可）
const pattern = /.(jsf|hsx|R2S|RAW|s7k|xse|xtf|wmbf)$/i;
pattern.test('Robotama.HSX');  // true

// Email（形式のみの簡易チェック）
/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);

// 電話番号（ハイフンあり）
/^0\d{1,4}-\d{1,4}-\d{3,4}$/.test(value);

// 郵便番号（ハイフンあり）
/^\d{3}-\d{4}$/.test(value);

// 英数字・アンダースコア・ハイフンのみ許可（数字のみ、_ - の先頭末尾は不許可）
function validateInput(input) {
  if (/^\d+$/.test(input)) return false;         // 数字のみは不許可
  if (!/^[a-zA-Z0-9_-]*$/.test(input)) return false;
  if (/^[_-]|[_-]$/.test(input)) return false;   // _ - の先頭末尾は不許可
  return true;
}
```

- RFC 準拠のメールアドレス検証は `email.split("@")` でローカル部とドメイン部に分割し、順にチェックします: 全体 256 文字以上 / ローカル部 64 文字以上 / ドメイン部 255 文字以上 / ドットの連続（`/\.{2,}/`）や先頭末尾のドット / ハイフンの先頭末尾 / 数字のみのドメイン / 特殊文字 `( ) , : ; < > @ [ ]` の混入。

### 文字列処理とケース変換

```js
// split: 区切り文字で分割して配列にする
'robotama@Gunmar'.split('@');  // ['robotama', 'Gunmar']

// 特定文字列の検索と差し替え: indexOf + slice
const start = text.indexOf(keyWord);
const end = start + keyWord.length;
const newText = text.slice(0, start) + replacement + text.slice(end);

// スネークケース → キャメルケース
const SnakeToCamel = (snake) =>
  snake.replace(/_./g, (s) => s.charAt(1).toUpperCase());

// キャメルケース → スネークケース（パスカルケースは結果を slice(1)）
const CamelToSnake = (camel) =>
  camel.replace(/[A-Z]/g, (s) => '_' + s.charAt(0).toLowerCase());
```

- `\n` 入りの文字列をそのまま画面で改行表示するには、CSS の `white-space: pre-wrap;`（または `pre` / `pre-line`）を要素に指定します。React などでは `text.replace(/\r\n|\n/g, "<br>")` で改行タグへ置換する方法もあります。
- 可変長引数は `(...params) => {}` の形で定義し、受け取る側では配列になります（`length` で個数確認可）。配列を渡す側は `fn(...array)` と Spread 構文で展開します。`array.push(...items)` のようにまとめて渡す使い方もできます。

### 日付・時間の処理（Date とタイムスタンプ）

```js
const date = new Date();
date.getFullYear();   // 西暦
date.getMonth();      // 0-11 を返すため、表示には +1 が必要
date.getDate();       // 日
date.getHours();      // 0-23
date.getDay();        // 曜日番号 0(日)-6(土) → 曜日名は配列で変換
date.toLocaleDateString();  // 利用者の言語環境に合わせた表示（例: 2023/1/6）

// タイムスタンプ
Date.now();                  // 現在日時のタイムスタンプ
Date.parse('2023/01/06');    // 日付文字列 → タイムスタンプ
new Date(timestamp);         // タイムスタンプ → Date

// 相対日付は Set 系メソッドで計算
date.setMonth(date.getMonth() - 1);   // 1 ヶ月前
date.setDate(date.getDate() + 100);   // 100 日後

// 2 つの日時の差分は getTime() の差を単位で割る
const diffMs = dateA.getTime() - dateB.getTime();
const diffDays = diffMs / (24 * 60 * 60 * 1000);  // 日数
const diffHours = diffMs / (60 * 60 * 1000);      // 時間
const diffMin = diffMs / (60 * 1000);             // 分
```

- 数値の整形: 切り捨て `Math.floor()`、切り上げ `Math.ceil()`、四捨五入 `Math.round()`、カンマ区切り `num.toLocaleString("ja-JP")`、パーセント表記 `rate.toLocaleString("ja-JP", { style: "percent" })`、小数 x 桁 `num.toFixed(x)`、整数判定 `Number.isInteger()`。`toLocaleString()` と `toFixed()` の返り値は String 型です。
- yyyymm 形式の開始〜終了年月から年月リストを作るには、`substring(0, 4)` / `substring(4, 6)` で年月を分離し、「開始年（開始月〜12 月）」「中間の年（1〜12 月）」「終了年（1 月〜終了月）」の 3 段階を for 文で生成します。

### Deep Copy とデータ初期化

```js
// 再帰的な Deep Copy 関数（関数プロパティも含めてコピーできる）
function deepCopy(obj) {
  if (typeof obj !== "object" || obj === null) return obj;
  let copy;
  if (Array.isArray(obj)) {
    copy = [];
    for (let i = 0; i < obj.length; i++) copy[i] = deepCopy(obj[i]);
  } else {
    copy = {};
    for (let key in obj) {
      if (obj.hasOwnProperty(key)) copy[key] = deepCopy(obj[key]);
    }
  }
  return copy;
}

// 手軽な方法（ただし関数プロパティはコピーされない）
const copied = JSON.parse(JSON.stringify(data));
```

- `JSON.parse(JSON.stringify(data))` は関数をコピーできない点が再帰関数方式との違いです。
- 編集キャンセル（Reset）処理は、初期状態のデータセットを別に保持しておき、編集中データのコピーへ `forEach` で初期値を書き戻す形で実装します。
