### useState と state / props の基本

```tsx
// const [ 現在のstateの値, state更新関数 ] = useState( state初期値 );
const [count, setCount] = useState(0);

<button onClick={() => setCount(count + 1)}> + </button>
```

- state はコンポーネント内部だけのプライベートな変数（ローカル変数）で、props は別コンポーネントへ渡す値です。
- state の変更は更新関数（Setter）経由でのみ行います。直接変更はせず、コピーを加工して更新関数へ渡します。
- props は受け取る側では変更できません。作成・更新の責任は props を渡す側にあります。
- 比較表の要点: state は親・子コンポーネントから変更不可、props はコンポーネント内で変更不可です。

### useEffect の発火タイミング制御

```tsx
// 1. 第2引数なし: 生成後や state・props 変更の度に実行
useEffect(() => { console.log("every render"); });

// 2. 空配列: マウント後に1度だけ実行（API の初回データ取得によく使う）
useEffect(() => { console.log("once"); }, []);

// 3. 依存配列あり: 監視対象の変更の度に実行
useEffect(() => { console.log(`Count: ${count}`); }, [count]);
```

- 発火は「最初の画面レンダリング後」か「state・props 変更による再レンダリング後」の 2 パターンで、第 2 引数で実行タイミングを制御します。
- 1 つのコンポーネント内で複数の useEffect を使用できます。
- useEffect 内で監視中の state を更新すると無限ループが発生します。監視対象以外の state の更新であればループしません。
- Setter による state 更新完了後に処理をしたい場合は、その state を依存配列に入れた useEffect で受けます（Setter 直後の同期処理では反映前の値になるため）。
- React 18 では StrictMode 有効時にコンポーネントが 2 回レンダリングされ useEffect も 2 回実行されます。index.js の `<React.StrictMode>` タグを外すと 1 回になります。

### JSX 内の条件分岐と map ループ

```tsx
// 1. 論理積演算子: true のときだけ表示（false 側は書けない・最短の記法）
{ isLogined && <p>ログイン済みです。</p> }

// 2. 三項演算子
style={props.style ? props.style : undefined}

// 3. 即時関数: if 文を JSX 内で使いたいとき
{(() => {
  if (target.isPro && rank === 1) return <ProEmblemType1 />;
  else if (target.isPro) return <ProEmblemType2 />;
})()}

// 4. map の最後の要素だけ別表示: map 内部は JS の処理空間なので if がそのまま書ける
{cardList.map((card, index) => {
  if (cardList.length === index + 1) return <div>{card.participant}〜完〜</div>;
  return <div>{card.participant}</div>;
})}
```

- Switch 文など複数条件が絡む場合は、条件分岐用の関数 Component（例: `CurrentListDisplay(displayType, list)`）を別に定義し、JSX 内で呼び出す方法が使えます。

### 入力フォーム・イベントの型定義（TypeScript）

```tsx
type EventTypes = {
  onChange: (event: React.ChangeEvent<HTMLInputElement>) => void;      // text, checkbox, radio
  onClick: (event: React.MouseEvent<HTMLInputElement, MouseEvent>) => void;  // input[type="button"]
  onClickBtn: (event: React.MouseEvent<HTMLButtonElement, MouseEvent>) => void; // button
  changeSelect: (e: React.ChangeEvent<HTMLSelectElement>) => void;     // select
  inputTextArea: (e: React.ChangeEvent<HTMLTextAreaElement>) => void;  // textarea
  onkeypress: (event: React.KeyboardEvent<HTMLInputElement>) => void;  // キーボード
  onFocus: (event: React.FocusEvent<HTMLInputElement>) => void;        // focus
  onSubmit: (event: React.FormEvent<HTMLFormElement>) => void;         // form submit
};

const inputParticipant: EventTypes["onChange"] = (event) => {
  setParticipant(event.target.value);
};
```

- `React.ChangeEvent<要素型>` / `React.MouseEvent<要素型, MouseEvent>` のように、対象の HTML 要素型をジェネリクスで指定します。
- ファイル入力は `React.ChangeEvent<HTMLInputElement>`、Drag & Drop は `React.DragEvent<HTMLDivElement>` になります。

### Recoil による状態管理

```tsx
import { atom, selector } from "recoil";

export const isLogined = atom<boolean>({
  key: "isLogined",   // アプリ内で一意の key が必須
  default: false,
});

export const userStatus = selector({
  key: "userStatus",
  get: ({ get }) => (get(isAdmin) ? 2 : get(isLogined) ? 1 : 0),
});
```

- atom が共有 state の定義単位で、複数定義でき、それぞれ独立した状態を持ちます。selector は初期値の代わりに get / set 関数を持ち、atom を使った計算・更新処理を書けます。
- state へは直接アクセスせず Recoil の Hooks を使います。
  - `useRecoilValue(atom)`: 値のみ取得（readonly の意思表示に使用）。
  - `useSetRecoilState(atom)`: Setter のみ取得。値に依存しないため値変更で再描画されず、再描画コストを抑えられます。
  - `const [value, setter] = useRecoilState(atom)`: 両方取得。useState と同じタプルのインターフェイスです。

### MUI コンポーネント実装パターン

```tsx
// Switch: Props で初期値と Setter を受け取る
interface PropsType {
  default: boolean;
  setter: Dispatch<SetStateAction<boolean>>;
  disabled: boolean;
}
const onSwitch = (event: React.ChangeEvent<HTMLInputElement>) => {
  setChecked(event.target.checked);
  props.setter(event.target.checked);
};

// SelectBox: Select + MenuItem。options は { id, value } の配列
<Select value={selectedOption.value ?? ""} onChange={(e) => selectChangeCategory(e.target.value)}>
  {options.map((option) => (
    <MenuItem key={option.id} value={option.value}>{option.value}</MenuItem>
  ))}
</Select>

// Table: columnKeyList と rowDataList を Props で受け、hasOwnProperty で照合
{columnKeyList.map((key, i) =>
  recode.hasOwnProperty(key) ? <TableCell key={i}>{recode[key]}</TableCell> : null
)}
```

- 編集可能 Table では、取得データを `JSON.parse(JSON.stringify(data))` で Deep Copy し、表示用 state と編集前 state（Prev）の 2 つを保持します。キャンセル時は Prev を表示用に戻し、反映時は表示用を Prev に入れ直します。
- 画像アップロード Component の実装ポイント:
  - ボタン経由のファイル選択は `useRef<HTMLInputElement>` で input を参照し `fileInputRef.current?.click()` で開きます。
  - 選択画像は `URL.createObjectURL(file)` で `<img>` に表示します。
  - Drag & Drop は `e.dataTransfer.files` から取得し、onDrop / onDragOver で `e.preventDefault()` が必要です。
  - 同一ページで Component を複数使う場合、file input の id を一意にしないと htmlFor が対象を特定できません。

### CSS in JS（styled-components / Emotion）とアニメーション

```tsx
/** @jsxImportSource @emotion/react */   // Emotion 使用時に必要な記述
import { css, keyframes } from "@emotion/react";

const styles = {
  card: css`
    display: flex;
    &:hover { background: #d9d9d9; }
  `,
  circl: css({ animation: `1s linear infinite ${rotate}` }),
};
const rotate = keyframes`
  0% { transform: rotate(360deg); }
  100% { transform: rotate(0deg); }
`;

<div css={styles.card}>...</div>
```

- 導入は `npm install @emotion/react @emotion/styled`。styled-components も CSS in JS ライブラリで、`styled.div\`...\`` に CSS 文法をほぼそのまま書けます。
- CSS 定義を定数オブジェクトにまとめ、JSX 内で `css={EmotionStyle.プロパティ名}` の形で当てる記法にすると定義を分離できます。
- Loading アニメーションは SVG に `keyframes` + `transform: rotate()` を無限ループで適用して実装します。keyframes は transition より中間ステップを詳細に制御できます。

### 環境構築（CRA / Next.js・ESLint・Prettier）と Referrer 取得

```bash
# React + TypeScript プロジェクト作成
npx create-react-app sample-app --template typescript

# ESLint (TypeScript + React)
yarn add -D eslint @typescript-eslint/eslint-plugin @typescript-eslint/parser
yarn add -D eslint-plugin-react eslint-plugin-react-hooks
# Next.js の場合は eslint-config-next を追加
yarn add -D eslint-config-next

# Prettier
yarn add -D prettier eslint-config-prettier eslint-plugin-prettier

# MUI + styled-components 一式（emotion を外すとエラーになった実績あり）
npm install @mui/material @mui/icons-material @emotion/react @emotion/styled \
  @fontsource/roboto @mui/styled-engine-sc styled-components
npm i --save-dev @types/styled-components
```

- `.eslintrc.yml` はプロジェクトルートに置き、extends に `eslint:recommended` / `plugin:@typescript-eslint/recommended` / `plugin:react/recommended` / `plugin:react-hooks/recommended` / `prettier`（Next.js では `next` も）を並べます。`react/react-in-jsx-scope: 'off'` で「'React' must be in scope when using JSX」エラーに対応します。
- `.prettierrc.js` の設定例: `printWidth: 120`, `tabWidth: 2`, `semi: false`, `parser: "typescript"`, `trailingComma: "es5"`。
- Referrer（アクセス元 URL）の取得: クライアントは `document.referrer`、Next.js のサーバーサイドは `getServerSideProps` 内で `req.headers.referer` を参照します。HTTP から HTTPS への遷移では Referrer が設定されない点に注意が必要です。
