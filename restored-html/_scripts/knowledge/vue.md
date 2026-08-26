### Vue Component の基本構造テンプレート

Vue 2 系（Options API）の Component の雛形です。よく使用するプロパティを一通り並べています。

```vue
<template>
  <div><h2>Sample_Template</h2></div>
</template>
<script>
export default {
  name: 'SampleComponent',
  components: {},
  props: {
    title: { type: String, default: 'ロボ玉の冒険', required: true },
    titleStyle: { type: Object, default: () => ({}) },
    list: { type: Array, default: () => [] },
  },
  data() {
    return {}
  },
  computed: {},
  watch: {},
  methods: {},
  created() {
    // Data & Props（Vuex 導入時は Store.State も）を確認する
    console.log('this.$data', this.$data)
    console.log('this.$props', this.$props)
    console.log('this.$store.state', this.$store.state)
  },
  mounted() {},
}
</script>
<style scoped></style>
```

- Object / Array 型の props の `default` は、`() => ({})` のように関数で返します。

### Atomic Component の Props 設計パターン

見出し・Card・数値 input などの Atomic Component に共通する設計です。表示内容（文字列）と Style（Object）を両方 props で受け取り、`:style` でバインドします。

```vue
<!-- Heading.vue: h1〜h6 を props で切り替える見出し Component -->
<template>
  <div v-if="!isSubTitle" v-html="createTittle" :style="this.titleStyling"></div>
  <div v-else>
    <span v-html="createTittle" :style="this.titleStyling"></span>
    <span v-text="this.subTitle" :style="this.subTitleStyling"></span>
  </div>
</template>
<script>
export default {
  props: {
    hLevel: { type: String, default: "1", required: true },
    mainTitle: { type: String, default: "", required: true },
    subTitle: { type: String, default: "" },
    titleStyle: { type: Object, default: () => ({}) },
  },
  computed: {
    isSubTitle() {
      return this.subTitle !== "";
    },
    createTittle() {
      return `<h${this.hLevel}>${this.mainTitle}</h${this.hLevel}>`;
    },
  },
};
</script>
```

- タグのレベル（h1〜h6）のような動的な HTML は、computed でタグ文字列を組み立てて `v-html` で描画します。
- Card 型 Component では `cardStyle` / `iconStyle` / `mainMsgStyle` など部位ごとの Style Object を props にし、`default` にデザインの初期値（flex 配置・boxShadow など）を持たせます。
- 数値 input Component では `min` / `max` / `disabled` を props で受け取り、`@input` のハンドラで値を最小値・最大値の範囲に丸めます。プラス・マイナスボタンの `increment` / `decrement` も境界値でガードします。
- ハンバーガーメニューは `data` の真偽値（`activeMenu`）を Click で反転し、`v-show` + `<transition>` で開閉、`:class="{ btn_line01: activeMenu }"` の Object 構文でアニメーション用 class を付け替えます。

### ファイル入力とプレビュー表示（$refs・URL.createObjectURL）

FileInput から画像を受け取り、プレビュー表示する ProfileBar Component の要点です。

```vue
<template>
  <label for="user_profile_icon">
    <img v-if="isSetIcon" :src="iconPath" alt="User Profile Icon" />
    <img v-else src="~/assets/image/icon/icon_user.svg" alt="No Image Icon" />
    <input type="file" id="user_profile_icon" accept="image/*"
      @change="handleFileChange" ref="user_icon" />
  </label>
</template>
<script>
export default {
  methods: {
    handleFileChange(event) {
      const file = event.target.files[0];
      // File 情報から一時的な Blob URL を作成する
      this.iconPath = URL.createObjectURL(file);
    },
  },
};
</script>
```

- File 情報の取得経路は 2 つあります。`event.target.files[0]`（$event 経由）と `this.$refs.user_icon.files[0]`（$refs 経由）です。
- `URL.createObjectURL(file)` はブラウザ上で一時的な URL を生成するため、ファイルの実際のパスや内容を直接公開せずにプレビュー表示できます。
- `input[type="file"]` は CSS で `display: none` にし、`<label>` 経由でクリックさせるとアイコン画像を入力 UI にできます。

### ライフサイクルフック一覧（Vue 2 系）

```js
export default {
  beforeCreate() {},  // 初期化前。データ監視・イベント設定の前
  created() {},       // 依存解決・データ監視の設定完了後。データ初期化や非同期取得に使う
  beforeMount() {},   // DOM マウント前。テンプレートのコンパイル完了後
  mounted() {},       // DOM マウント後。DOM 操作や外部ライブラリの初期化に使う
  beforeUpdate() {},  // データ変更後、DOM 更新前。変更前の状態にアクセスできる
  updated() {},       // DOM 更新後。このフック内でのデータ変更は無限ループの原因になるため避ける
  beforeDestroy() {}, // 破棄前。クリーンアップ・リソース解放に使う
  destroyed() {},     // 破棄後。後処理に使う
};
```

### computed・watch による変更検知（ページ移動・v-model）

ページ移動の検知は `$route` を computed または watch で参照します。

```js
computed: {
  // 現在の URL パスの Top_Path を取得する
  currentTopPath() {
    return this.$route.path.split("/")[1];
  },
},
watch: {
  // Path の変化（Page 移動）を監視する
  $route(newRoute, oldRoute) {
    const topPath = newRoute.path.split("/")[1];
  },
},
```

v-model でバインドした CheckBox の更新時に処理を実行するには、`@change` を併用します。

```vue
<input type="checkbox" v-model="isChecked" @change="handleCheckboxChange" />
```

- `@change` 発生時に呼ばれるメソッド内で `this.isChecked` を参照すれば、チェックの ON / OFF で処理を分岐できます。
- 画面遷移の実行は `this.$router.push({ path: "/login" })` です。

### Vuex の state 変更検知と mutation エラー対策

「do not mutate vuex store state outside mutation」エラーは、State を Mutation を使わずに変更したときに発生します。Shallow Copy では Copy 元と Copy 先が同じメモリを参照するため、Component 側の変更が State 本体に及ぶことが原因です。対策は getters で Deep Copy したデータを渡すことです。

```js
// store/index.js
export const state = () => ({ user: {}, cartItemList: [] });

// getters で Deep Copy（JSON.parse(JSON.stringify())）した Data を渡す
export const getters = {
  user: (states) => JSON.parse(JSON.stringify(states.user)),
  cartItemList: (states) => JSON.parse(JSON.stringify(states.cartItemList)),
};

// State の更新は Mutation で行う
export const mutations = {
  setUser: (states, user) => (states.user = user),
  setCartItemList: (states, itemList) => (states.cartItemList = itemList),
};
```

State の変更を Component 側で検知するには、computed で getters を参照し、その computed を watch に登録します。

```js
computed: {
  getUserData() {
    return this.$store.getters.user;
  },
},
watch: {
  // Store.State が変更されたら watch が検知する
  getUserData(newValue, oldValue) {
    this.user = newValue;
  },
},
```

### Vue Router のナビゲーションガード

Route 遷移の前後に処理を差し込む機能で、認証チェック・リダイレクト・遷移のキャンセルに使用します。種類は 3 つです。

1. グローバル・ガード: `router.beforeEach` / `afterEach`
2. ルート単位ガード: ルート設定オブジェクトの `beforeEnter`
3. コンポーネント内ガード: `beforeRouteEnter` / `beforeRouteUpdate` / `beforeRouteLeave`

```js
export default {
  // Route に入る前（Component の Instance 生成前）: this にアクセスできない
  beforeRouteEnter(to, from, next) {
    next((vm) => {
      vm.prevRoute = from.path; // vm（生成後の Instance）にデータを Set できる
    });
    // next(false) でナビゲーションを取り消せる
  },
  // 同一 Component が再利用される Path 切り替え時（user/hoge → user/fuga など）
  beforeRouteUpdate(to, from, next) {
    next(); // Instance 生成済みのため this が使える。next() の呼び出しが必須
  },
  // Route から抜ける前: Instance が存在するため this が使える
  beforeRouteLeave(to, from, next) {
    next();
  },
};
```

- Component が再利用される Path 切り替えでは `beforeRouteEnter` は呼ばれず、`beforeRouteUpdate` で対応します。

### Nuxt.js の SSR エラー対応と nuxt.config.js 設定

SSR で `ReferenceError: document is not defined` などが発生するのは、サーバー処理の段階では `document` / `window` / `localStorage` などブラウザ側の Object にアクセスできないためです。対応は 3 通りです。

```vue
<template>
  <!-- 1. no-ssr タグで囲み、SSR のタイミングでは動作させない -->
  <no-ssr><CartItems :cartItemList="cartItemList" /></no-ssr>
</template>
```

```js
// 2. process.client でクライアントサイドのみ処理する
if (process.client) {
  return window.location.origin;
}
// 3. SSR 非対応 plugin には ssr: false を付ける (nuxt.config.js)
plugins: [{ src: '~/plugins/util', ssr: false }],
```

nuxt.config.js のその他の設定です。

```js
export default {
  head: {
    title: "Robotama Project",
    htmlAttrs: { lang: "ja" },
    meta: [
      // Page (HTML) の Cache を無効化する
      { httpEquiv: "Pragma", content: "no-cache" },
      { httpEquiv: "Cache-Control", content: "no-cache" },
    ],
    // favicon は static/ 配置のファイルを href: "/favicon.ico" で参照する
    link: [{ rel: "icon", type: "image/x-icon", href: "/favicon.ico" }],
  },
  // BASIC 認証（nuxt-basic-auth-module を install して使用）
  modules: ['nuxt-basic-auth-module'],
  basic: {
    name: 'robotama',
    pass: 'purupuru',
    enabled: true,
    // match で特定ページの path だけに認証をかける（正規表現も可）
    match: (req) => req.originalUrl === '/articles/robotama-special',
  },
  // PWA モジュール併用時は lang が en に上書きされるため pwa 側にも設定する
  pwa: { manifest: { lang: 'ja' } },
};
```

- BASIC 認証は `nuxt-basic-auth-module` を `yarn add` で導入します。`match` に条件関数を渡すと特定ページのみに認証をかけられます。
