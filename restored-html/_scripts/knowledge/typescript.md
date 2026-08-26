### 配列から型を生成する（typeof・as const・[number]）

```ts
// 1. typeof のみ → 抽象的な型になる
const list = ["robotama1", "robotama2", "robotama3"];
type T1 = typeof list; // string[]

// 2. as const + typeof → readonly のタプル（Literal 型を保持）
const list2 = ["robotama1", "robotama2", "robotama3"] as const;
type T2 = typeof list2; // readonly ["robotama1", "robotama2", "robotama3"]

// 3. [index] で特定の Literal 型を抽出
type T3 = typeof list2[2]; // "robotama3"

// 4. [number] で全要素の Literal Union 型を抽出
type T4 = typeof list2[number]; // "robotama1" | "robotama2" | "robotama3"
```

- TypeScript の typeof 型演算子は「変数」から「型」（データの構造）を抽出します。JavaScript の typeof（型判定）とは役割が異なります。
- `as const` は配列を readonly（定数値扱い）にする宣言で、これを通すと `string[]` ではなく Literal 型を保持した型が得られます。
- 配列は number 型のインデックスに要素を代入しているオブジェクトであるため、`[number]` でアクセスすると全要素の Literal Union 型が得られます。

### keyof / typeof でオブジェクトから型を生成する

```ts
interface FruitBasket {
  apple: number;
  grape: number;
  orange: number;
}

// 1. keyof: 「型」から key 名を文字列リテラル型で抽出
type FruitItem = keyof FruitBasket; // "apple" | "grape" | "orange"

// 2. keyof typeof: 「変数」から key 名を抽出
const basket = { apple: 5, grape: 7, orange: 8 };
type BasketKey = keyof typeof basket; // "apple" | "grape" | "orange"
```

- keyof 型演算子は「型」に対して使い、key 名を Literal Union 型で返します。「変数」には直接使えません。
- 変数から key 名を取りたい場合は、typeof で先に型へ変換してから keyof を適用します（`keyof typeof 変数`）。
- Literal Union 型を作る 2 つの経路は「既存の型に keyof」と「as const な配列に `typeof 配列[number]`」です。

### Index Signature と Mapped Types

```ts
// Index Signature: key 名を型変数化する（string / number / symbol のみ指定可）
type IndexSignature = {
  [key: string]: string;
};

// Mapped Types: key 名に Literal Union 型を関連付けて制約を課す
type MappedTypes = {
  [key in "firstName" | "lastName"]: string;
};
// → { firstName: string; lastName: string; }

// 値の追加時はブラケット記法で key 名に変数を埋め込む
const key = "apple";
cart.cartItem.push({ [key]: item });
```

- Index Signature は key 名を指定せず「key の型」だけを指定する記法で、key に使える型は string・number・symbol の 3 つに限られます。
- Mapped Types は既存の Union 型やオブジェクトの key を再利用（Map）して新しい型の key 名を定義します。Literal Union 型を key に指定できるため、Index Signature より具体的な key 名の制約を表現できます。
- Mapped Types は type エイリアスでのみ使用でき、interface に書くとコンパイルエラーになります。

### Generics（型引数と制約）

```ts
// 型引数<T>で「実際に利用されるまで型が確定しない」関数を作る
function generics<T>(arg: T): T {
  return arg;
}
generics<number>(1);
generics("白桃"); // 引数から型推論できる場合は省略可

// 複数の型引数（慣習的に T, U, P などの大文字を使用）
function multi<T, U, P>(a: T, b: U, c: P): P { return c; }

// 制約のかけ方は 2 通り: extends と =
interface RobotamaType<F, L extends string | number, R = boolean | number> {
  firstName: F;
  lastName: L;
  robotamaFlag: R;
}

// extends で「name を持つ型」だけに制限する
interface ArgTypes { name: string; }
function getName<T extends ArgTypes>(arg: T): string {
  return arg.name; // 制約がないと Property 'name' does not exist on type 'T'.
}
```

- Generics は「型も変数のように扱う」仕組みで、型の安全性とコードの共通化を両立します。関数・クラス・interface に `<型引数>` を設定できます。
- 制約なしの型引数のプロパティへアクセスすると `Property 'name' does not exist on type 'T'.` の警告が出ます。`型引数 extends 実体のある型` で「その型を満たすもの」に制限すると解消できます。
- `<S = SpecialSkills>` のように `=` で型引数に入る型を指定する方法もあり、Literal Union 型と組み合わせて設定値を制限できます。

### as（型アサーション）と型注釈・キャストの区別

```ts
// 型推論が裏目に出るケース: {} は空オブジェクトと推論される
const robo = {};
robo.robotama = "ロボ玉"; // 型エラー

// as で型推論を上書きする
interface Robotama { robotama: string; }
const robo2 = {} as Robotama;
robo2.robotama = "ロボ玉"; // OK

// never[] と推論される空配列にも有効
const strArray = [] as string[];
strArray.push("ロボ玉");

// Double Assertion: any / unknown を経由すると任意の型にできる（型チェックが素通りになる）
const strValue = 123 as any as string;
```

- as は型アサーション（Type Assertion）で、コンパイラの型推論を宣言的・明示的に「上書き」します。後から Fetch などでデータが入るオブジェクトを空で初期化する場合などに使います。
- 型注釈（Annotation）は「この変数に代入できる型」を事前にコンパイラへ伝えるもの、型アサーションは「推論結果は違う、本当はこの型」と伝えるもので、別の機能です。
- キャストは実行時の型変換（例: `Number('123')`）であり、型アサーションは実行時に影響せずコンパイル時にのみ作用します。
- Double Assertion は型チェックを無効化するためエラーの温床になりますが、`event as any as HTMLElement` のように Event を HTMLElement として扱う場合に使う例があります。

### 配列の型注釈のパターン（多次元・複数型・intersection）

```ts
// 記法は number[] と Array<number> の 2 通り
const single: string[] = ["ロボ玉試作1号機", "ロボ玉試作2号機"];
const multiType: (string | number | boolean)[] = ["ロボ玉試作1号機", 1000, true];
const matrix: string[][] = [["a", "b"], ["c", "d"]];
const multiMatrix: (string | number)[][] = [["ロボ玉試作1号機", 1000]];

interface Prefectures { prefCode: number; prefName: string; }
interface YearPopulation { year: number; population: number; }

const objArray: Prefectures[] = [{ prefCode: 1, prefName: "北海道" }];
const mixed: (Prefectures | YearPopulation)[] = [
  { prefCode: 1, prefName: "北海道" },
  { year: 2050, population: 160000 },
];

// intersection 型（交差型）: & で両方の構造を満たす型を合成する
type Population2050 = Prefectures[] & YearPopulation[];
type SuperRobotama = RobotamaNanoda & Weapon;
```

- 配列の型注釈は `型[]` と `Array<T>` の 2 通りがあります。記事では、Generics の `<>` と表記を分けられる点と、JavaScript の配列リテラルと同じ `[]` である点を理由に `[]` 記法で統一しています。
- Union 型の配列 `(A | B)[]` は「どれか」を満たす要素の混在を許し、intersection 型 `A & B` は「どれも」満たすオブジェクト定義の合成になります。

### 関数・Promise の型定義

```ts
// 直接定義: 返り値の型は () の後に書く
function helloFunc(name: string): void { console.log(`${name}なのだ！`); }
const helloArrow = (name: string): string => `${name}なのだ！`;

// type エイリアス: メソッド構文とアロー関数構文
type FuncType1 = { (name: string): void };   // メソッド構文
type FuncType2 = (name: string) => void;     // アロー関数構文

// typeof で既存関数から型を抽出
type TypeArrowFunc = typeof helloArrow; // (name: string) => string

// 関数の Generics は () の前に <型引数> を書く
type GenericsFunc = <Type>(param: Type) => Type;

// Promise は Promise<型> で resolve される値を型定義
type PromiseFuncType = Promise<string>;
type ResolveType = (value: number) => void; // resolve も関数として型定義できる

// 非同期関数の型: 返り値を Promise<...> で包む
type AsyncFuncType = () => Promise<{ result: string; code: number; msg: string }>;
```

- 関数の型定義には「関数に直接書く」方法と「type エイリアスで宣言する」方法があります。type エイリアスにはメソッド構文とアロー関数構文の 2 記法があり、記事ではアロー関数構文の方が記述が短い点を挙げています。
- `Promise<型>` の型引数には Promise の実行結果（resolve される値）の型を指定します。async 関数の返り値も `Promise<void>` や `Promise<Object 型>` の形で定義します。

### 可変長引数と ?. / ?? / || 演算子

```ts
// 可変長引数は ... で表現し、受け取る側は配列 → 配列で型定義する
const robotamaFunc = (...params: string[]) => {
  console.log(params.length); // 引数の個数
};
robotamaFunc("グンマー帝国", "ロボ玉", "翔んで埼玉");

// 配列を渡すときは Spread 構文で展開する
const list = ["ロボ玉試作1号機", "ロボ玉試作2号機"];
robotamaFunc(...list);
const highest = Math.max(...[1, 5, 12]); // 可変長引数対応メソッドにも展開して渡せる
```

```ts
const robotama = { name: "ロボ玉", power: 0, tama: null };

console.log(robotama?.like);             // undefined（エラーにならない）
console.log(robotama?.tama ?? "代替値"); // "代替値"（null / undefined のとき右辺）
console.log(robotama?.power || "代替値"); // "代替値"（falsy のとき右辺: 0 も対象）
console.log(robotama?.power ?? "代替値"); // 0（?? は 0 を通す）
```

- 可変長引数は受け取る側で配列になるため、TypeScript では引数を配列の型（例: `string[]`）で注釈します。
- `?.` は先行する変数や key が null / undefined のときアクセスを中断して undefined を返し、エラーを回避します。
- `??` は左辺が null または undefined のときだけ右辺を返します。`||` は左辺が falsy（false, 0, "", null, undefined）のとき右辺を返すため、0 や空文字を有効値として扱いたい場合は挙動が分かれます。
