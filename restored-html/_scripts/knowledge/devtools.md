### Git/GitHub: 新規プロジェクトを Git 管理して GitHub に Push する流れ

```bash
git init              # ローカルリポジトリを生成（.git が作られる）
git add -A            # 変更点をすべてステージングに追加
git commit -m "基本機能完成"
git remote add origin git@github.com:<user>/<repo>.git
git remote -v         # リモートとのリンク確認（未設定なら何も表示されない）
git push origin master
rm -rf .git           # Git 管理を終わらせる場合は .git を削除
```

- リモート名は慣習的に `origin` を使います。`git status` で管理状況、`git log` でコミット履歴と HEAD の位置を確認できます。

### Git/GitHub: クローンとリモートブランチの取得

```bash
git clone git@github.com:<user>/<repo>.git
cd <repo> && npm install   # node_modules はクローンされないためローカルで再インストール

git fetch origin           # リモートの最新状態を取得
git branch -r              # リモートブランチ一覧（-a でローカル・リモート両方）
git checkout new_remote_branch  # リモートに存在するブランチ名を指定すると、ローカルに作成して切り替わる
```

### Git/GitHub: ブランチ操作

```bash
git branch                  # ローカル一覧（* が現在のブランチ）
git branch <name>           # 作成
git checkout -b <name>      # 作成と切り替えを同時に実施
git branch -d <name>        # 削除（マージ済みでないと拒否される。-D で強制削除）
git branch -m <old> <new>   # ブランチ名変更（リモート反映は git push origin -u <new>）
```

- `feature/user` がある状態で `feature/user/list` を作ると `fatal: cannot lock ref` エラーになります（`/` 区切りのブランチはディレクトリ構造で管理されるため）。対処は `feature/user_list` のように `/` を避けるか、重複するブランチを削除することです。

### Git/GitHub: 変更の取り消し・一時退避（reset / checkout / stash）

```bash
git reset <file>            # add の一部取り消し（git reset . で全部）
git reset HEAD <file>       # ステージング済みファイルの取り消し
git reset --soft HEAD^      # 直前のコミット取り消し（変更はステージングに残る）
git update-ref -d HEAD      # 最初のコミットを取り消す場合（--soft HEAD^ はエラーになる）
git checkout <file>         # ワークツリーの変更を取り消し（. で全部）

git stash                   # commit せずに一時保存（-m "メッセージ" 付与可）
git stash list              # 一覧
git stash pop               # 最新の stash を適用して削除
git stash apply stash@{0}   # 指定 stash を適用（削除しない）
git stash drop / clear      # 削除 / 全削除
```

### Git/GitHub: diff とパッチファイル

```bash
git diff                        # 変更内容の確認（ファイル名指定も可）
git diff --name-only            # 変更ファイル一覧のみ
git diff --cached --name-only   # ステージ済みファイル一覧
git diff <commit1> <commit2> --name-only  # 2 コミット間の変更ファイル一覧
git diff before-commit after-commit > filename.patch  # パッチファイル作成
```

- パッチ作成手順: 初期プロジェクトを `git init`→`add`→`commit`、完成版を上書きして再度 `add`→`commit` し、2 コミット間の `git diff` をファイルにリダイレクトします。

### Git/GitHub: .gitignore とその他コマンド

```bash
# .gitignore の記述例（# でコメント）
*.log           # 拡張子指定で除外
__pycache__/    # ディレクトリを除外
```

```bash
# 追跡済みファイルを後から .gitignore で除外したい場合
git rm -r --cached .
git add .
git commit -m "Removed files from git tracking"

git config -l                              # 設定一覧
git config --global user.name 'name'       # user.name / user.email の登録
git grep -i keyword                        # リポジトリ内テキスト検索（-i で大文字小文字を区別しない）
```

### Node.js/npm/yarn: Node.js のインストール（Mac / nodebrew）

```bash
brew install nodebrew
nodebrew ls-remote                # インストール可能なバージョン一覧
mkdir -p ~/.nodebrew/src
nodebrew install-binary v18.12.1  # latest / stable も指定可
nodebrew ls                       # current が有効化中のバージョン
nodebrew use v18.12.1             # 有効化
echo 'export PATH=$HOME/.nodebrew/current/bin:$PATH' >> ~/.zshrc
node -v                           # ターミナル再起動後に確認
```

### Node.js/npm/yarn: npm の基本コマンドと package.json

```bash
npm init -y                    # 質問をスキップして package.json を生成
npm install                    # package.json 記載のパッケージをインストール
npm install <pkg>              # ローカルインストール（-g でグローバル）
npm install <pkg>@<version>    # バージョン指定
npm install <pkg> --save-dev   # devDependencies に追加（--save は dependencies）
npm uninstall <pkg>            # アンインストール（un / remove / rm も可）
npm list --depth=0             # 直接インストールしたパッケージのみ表示
npm outdated                   # 更新可能なパッケージの確認
npm update <pkg>               # アップデート（省略で全パッケージ）
npm info <pkg> versions        # インストール可能なバージョン一覧
```

- `package.json` は直接依存するパッケージを記載し、`package-lock.json` は間接依存も含む全依存関係を記録します。lock ファイルがあればその内容が優先され、なければ package.json を元に最新バージョンがインストールされます。

### Node.js/npm/yarn: yarn と npm の対応

```bash
yarn install          # package.json 記載の依存をインストール（= npm install 引数なし）
yarn add <pkg>        # 新規パッケージ追加（= npm install <pkg>）
yarn add --dev <pkg>  # devDependencies へ追加（= npm install --save-dev <pkg>）
yarn remove <pkg>     # = npm uninstall <pkg>
yarn upgrade <pkg>    # = npm update <pkg>
```

- npm は install 1 コマンドで「既存依存の解決」と「新規追加」を兼ねますが、yarn は `install` と `add` に分離されています。
- `yarn.lock` の役割は `package-lock.json` と同様です。yarn は npm の package.json をそのまま使えます。

### Node.js/npm/yarn: npm エラーの対処

```bash
# 「No matching version found for <pkg>」など原因不明のエラー
npm cache clean --force   # キャッシュ強制クリア後に npm install を再実行

# 「npm ERR! code ERESOLVE could not resolve」（依存解決エラー）
npm install --legacy-peer-deps

# Proxy 関連（SocksProxyAgent is not a constructor など）
npm config list                       # proxy / https-proxy / registry の設定確認
npm -g config set proxy "http://<server>:<port>/"
npm -g config set registry "http://registry.npmjs.org/"
npm -g config delete proxy            # 設定の解除
```

- 上記で解決しない場合: (1) node_modules を削除して再インストール、(2) キャッシュクリア後に再インストール、(3) プロジェクトを破棄して GitHub から再クローン（ローカルの変更・ブランチのバックアップが必要）。

### Node.js/npm/yarn: CommonJS と ES Modules

```javascript
// CommonJS（Node.js が Default で採用）
const { robotama } = require("robotama");

// ES Modules（ES2015 で策定。ブラウザが Default で採用）
import { robotama } from "robotama";
export const variable = 123;
```

- 互換性: ES Modules から CommonJS モジュールは import できますが、CommonJS から ES Modules を require() するとエラーになります。
- Node で ES Modules を使う方法は 3 つ: package.json に `"type": "module"` を設定（`main` の設定が必要）、`--input-type=module` を付けて実行、拡張子を `.mjs` に変更。

### VSCode: Live Server でリアルタイムプレビュー

- 拡張機能『Live Server』を導入すると、HTML ファイル上で右クリック →「Open with Live Server」で Port 5500 にサーバーが立ち上がります。
- 保存すると Hot-Reload（自動リロード）されます。終了は右下の「Port: 5500」表示をクリックします。

### VSCode: 保存時の自動整形（settings.json）

```json
{
  "editor.defaultFormatter": "esbenp.prettier-vscode",
  "editor.tabSize": 2,
  "editor.formatOnSave": true
}
```

- 手順は 2 つ: 言語に対応するフォーマッター拡張（JavaScript/TypeScript なら Prettier）を導入し、設定画面右上の「設定(JSON)を開く」から settings.json に上記を追加します。

### VSCode: 主要ショートカット（Mac / Windows）

```text
ファイル名検索:        command P        / Ctrl P
コマンドパレット:      command Shift P  / Ctrl Shift P
フォーマットせず保存:  command K → S    / Ctrl K → S
行の複製:              Shift option 上下 / Shift Alt 上下
行の移動:              option 上下       / Alt 上下
定義移動から戻る:      Ctrl -           / Alt ←
カーソル追加:          option クリック   / Alt クリック
上下にカーソル追加:    option command 上下 / Ctrl Alt 上下
```

- ブラウザ側では、command Shift R（Ctrl Shift R）でキャッシュをクリアして再読み込み（Super Reload）、option command I（Alt Ctrl I）で DevTools を開けます。

### VSCode: リモートサーバー接続（SFTP / Remote-SSH）

```json
// SFTP 拡張の .vscode/sftp.json（コマンドパレット > SFTP: Config で生成）
{
  "name": "Robotama-Server",
  "host": "192.168.101.163",
  "protocol": "sftp",
  "port": 22,
  "username": "robotama",
  "remotePath": "/home/robotama/app/data/packages",
  "uploadOnSave": false
}
```

- SFTP は右クリックの「Upload Folder / Upload File」でアップロードします。`uploadOnSave: true` で保存時に自動アップロードされます。
- Remote-SSH（Microsoft 製拡張）は、先にターミナルで `ssh user@host` の接続確認をしてから、SSH の config に `Host` / `HostName` / `User` / `Port` を記述し、SSH ターゲットからホストに接続します。
