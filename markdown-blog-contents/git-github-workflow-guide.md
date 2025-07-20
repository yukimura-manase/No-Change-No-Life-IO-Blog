# Git・GitHub入門ガイド：個人開発でのバージョン管理を完全攻略

## 目次

1. [はじめに](#はじめに)
2. [前提条件](#前提条件)
3. [Git・GitHubワークフローの全体像](#git・githubワークフローの全体像)
4. [ステップ1: プロジェクトのGit管理状況を確認](#ステップ1-プロジェクトのgit管理状況を確認)
5. [ステップ2: ローカルリポジトリの初期化](#ステップ2-ローカルリポジトリの初期化)
6. [ステップ3: ファイルの追加とコミット](#ステップ3-ファイルの追加とコミット)
7. [ステップ4: GitHubでリモートリポジトリを作成](#ステップ4-githubでリモートリポジトリを作成)
8. [ステップ5: ローカルとリモートを連携](#ステップ5-ローカルとリモートを連携)
9. [ステップ6: リモートへのプッシュ](#ステップ6-リモートへのプッシュ)
10. [ステップ7: ローカルリポジトリの削除（任意）](#ステップ7-ローカルリポジトリの削除任意)
11. [よく使うGitコマンド一覧](#よく使うgitコマンド一覧)
12. [トラブルシューティング](#トラブルシューティング)
13. [2025年のベストプラクティス](#2025年のベストプラクティス)
14. [まとめ](#まとめ)
15. [参考資料](#参考資料)

## はじめに

こんにちは、フロントエンドエンジニアのまさにょんです。

今回は、個人開発でのGit・GitHubの使い方と、基本的なバージョン管理の流れについて初心者向けに解説します。

この記事では、ローカルPC内の個人開発プロジェクトを**Git**の管理対象にして、リモートにある自分の**GitHub**にプッシュして、最終的にローカルのプロジェクトを削除（クリーンアップ）するまでの一連の流れを実践的に説明します。

## 前提条件

この記事を実践するために、次の2つの条件をクリアしていることを確認してください：

1. **ローカルPCにGitがインストールされていること**
   - [Git公式サイト](https://git-scm.com/)からダウンロード・インストール
   - `git --version`コマンドで確認可能

2. **GitHubアカウントを作成していること**
   - [GitHub](https://github.com/)でアカウント登録
   - SSH キーの設定（推奨）

## Git・GitHubワークフローの全体像

以下が今回説明する基本的なワークフローです：

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│  ローカル        │    │    GitHub       │    │   チーム/       │
│  プロジェクト     │───▶│  リポジトリ      │───▶│   他のPC        │
│                │    │                │    │                │
└─────────────────┘    └─────────────────┘    └─────────────────┘
    git init               git push              git clone
    git add                                      git pull
    git commit
```

## ステップ1: プロジェクトのGit管理状況を確認

まず、GitHubにプッシュして管理したい個人開発のプロジェクトが、Gitの管理対象となっているかを確認します。

つまり、**ローカルリポジトリがあるかどうかの確認**が必要です。

### git statusで確認

プロジェクトディレクトリに移動して、以下のコマンドを実行します：

```bash
git status
```

**Gitリポジトリでない場合の結果：**
```
fatal: not a git repository (or any of the parent directories): .git

# 翻訳
致命的: gitリポジトリ（または親ディレクトリのいずれか）ではありません: .git
```

### その他の確認方法

```bash
# .gitディレクトリの存在確認
ls -al

# git logでコミット履歴確認
git log
```

💡 **初心者向けのポイント**
- `.git`ディレクトリがあれば、そのディレクトリはGit管理下にあります
- `.git`は隠しディレクトリなので、`ls -al`で確認する必要があります

## ステップ2: ローカルリポジトリの初期化

Gitリポジトリでない場合、`git init`でローカルリポジトリを作成します。

```bash
git init
```

**実行結果：**
```
Initialized empty Git repository in /Users/YourName/Desktop/ProjectName/.git/

# 翻訳
/Users/YourName/Desktop/ProjectName/.git/ で空のGitリポジトリを初期化しました
```

### 初期化後の確認

```bash
# .gitディレクトリが作成されたことを確認
ls -al

# Git管理状況を確認
git status
```

**git statusの結果例：**
```
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        index.html
        style.css
        script.js
        README.md

nothing added to commit but untracked files present (use "git add" to track)
```

💡 **初心者向けのポイント**
- `Untracked files`は、まだGit管理下にないファイルのリストです
- `git add`でファイルをステージングエリアに追加する必要があります

## ステップ3: ファイルの追加とコミット

### ステージングエリアにファイルを追加

Gitの**ステージングエリア**（コミット前の待機エリア）に変更点をすべて追加します：

```bash
# 全てのファイルを追加
git add -A

# または、個別にファイルを追加
git add index.html
git add style.css
git add script.js
```

**主要なgit addオプション：**
- `git add -A` または `git add --all`: すべての変更を追加
- `git add .`: カレントディレクトリ以下の変更を追加
- `git add <ファイル名>`: 特定のファイルのみ追加

### コミットの実行

コメント付きでコミット（変更を確定・反映）します：

```bash
git commit -m "初回コミット: プロジェクトの基本構造を追加"
```

**良いコミットメッセージの例：**
```bash
git commit -m "feat: ユーザー登録機能を追加"
git commit -m "fix: ログインバグを修正"
git commit -m "docs: READMEファイルを更新"
git commit -m "style: コードフォーマットを統一"
```

💡 **初心者向けのポイント**
- コミットメッセージは後で見返したときに何をしたかわかるように書く
- 英語でも日本語でもOKですが、プロジェクト内で統一する
- 一般的な接頭辞（feat, fix, docs, style, refactor, test）を使うと整理しやすい

## ステップ4: GitHubでリモートリポジトリを作成

### GitHubでの新規リポジトリ作成手順

1. **GitHubにログイン**して、右上の「**+**」ボタンをクリック
2. 「**New repository**」を選択
3. リポジトリ情報を入力：
   - **Repository name**: プロジェクト名
   - **Description**: プロジェクトの説明（任意）
   - **Public/Private**: 公開設定を選択
   - **Add a README file**: チェックを外す（既にローカルにある場合）
4. 「**Create repository**」ボタンをクリック

### リポジトリURL の取得

作成されたリポジトリページで、以下の形式のURLを取得します：

**SSH形式（推奨）：**
```
git@github.com:ユーザー名/リポジトリ名.git
```

**HTTPS形式：**
```
https://github.com/ユーザー名/リポジトリ名.git
```

💡 **初心者向けのポイント**
- SSH接続を使用する場合、事前にSSHキーの設定が必要です
- HTTPS接続の場合、プッシュ時にユーザー名とパスワード（またはトークン）が必要です

## ステップ5: ローカルとリモートを連携

### リモートリポジトリの追加

ローカルリポジトリにリモートリポジトリをリンク（追加）します：

```bash
git remote add origin git@github.com:ユーザー名/リポジトリ名.git
```

**コマンドの説明：**
- `git remote add`: リモートリポジトリを追加
- `origin`: ローカルでのリモートリポジトリ名（慣習的に使われる名前）
- 最後のURL: GitHubで取得したリポジトリURL

### リモート接続の確認

```bash
git remote -v
```

**実行結果例：**
```
origin    git@github.com:ユーザー名/リポジトリ名.git (fetch)
origin    git@github.com:ユーザー名/リポジトリ名.git (push)
```

### ブランチの設定（推奨）

モダンなGitでは、デフォルトブランチ名を`main`にすることが推奨されています：

```bash
# ブランチ名をmainに変更（必要に応じて）
git branch -M main
```

## ステップ6: リモートへのプッシュ

### 初回プッシュ

ローカルの変更をリモートリポジトリに反映させます：

```bash
git push -u origin main
```

**コマンドの説明：**
- `git push`: ローカルの変更をリモートに送信
- `-u`: アップストリーム（追跡ブランチ）を設定
- `origin`: リモートリポジトリ名
- `main`: プッシュするブランチ名

**実行結果例：**
```
Enumerating objects: 10, done.
Counting objects: 100% (10/10), done.
Delta compression using up to 8 threads
Compressing objects: 100% (8/8), done.
Writing objects: 100% (10/10), 2.5 KiB | 2.5 MiB/s, done.
Total 10 (delta 0), reused 0 (delta 0), pack-reused 0
To github.com:ユーザー名/リポジトリ名.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

### 2回目以降のプッシュ

初回プッシュ後は、以下のシンプルなコマンドでプッシュできます：

```bash
git push
```

💡 **初心者向けのポイント**
- `-u`フラグは初回のみ必要です
- これによりローカルの`main`ブランチとリモートの`origin/main`が紐づけられます

## ステップ7: ローカルリポジトリの削除（任意）

管理する必要がなくなったローカルリポジトリは、以下のコマンドで削除できます：

```bash
# .gitディレクトリを削除
rm -rf .git
```

⚠️ **注意**
- この操作により、ローカルのGit履歴がすべて削除されます
- 実行前に本当に削除してよいか十分確認してください

## よく使うGitコマンド一覧

### 基本的なワークフロー

```bash
# 現在の状態確認
git status

# ファイルをステージング
git add <ファイル名>
git add .  # 全ての変更をステージング

# コミット
git commit -m "コミットメッセージ"

# プッシュ
git push

# プル（リモートの変更を取得）
git pull
```

### 履歴確認

```bash
# コミット履歴表示
git log

# コンパクトな履歴表示
git log --oneline

# グラフィカルな履歴表示
git log --graph --oneline --all
```

### ブランチ操作

```bash
# ブランチ一覧表示
git branch

# 新しいブランチ作成
git branch <ブランチ名>

# ブランチ切り替え
git checkout <ブランチ名>

# ブランチ作成と切り替えを同時実行
git checkout -b <ブランチ名>
```

### その他便利なコマンド

```bash
# 差分確認
git diff

# ファイルのステージング取り消し
git reset HEAD <ファイル名>

# 直前のコミットを修正
git commit --amend

# リモートリポジトリ情報表示
git remote -v
```

## トラブルシューティング

### よくあるエラーと解決方法

#### 1. "Permission denied (publickey)" エラー

**原因**: SSH キーが正しく設定されていない

**解決方法**:
```bash
# SSH キーの生成
ssh-keygen -t ed25519 -C "your_email@example.com"

# SSH エージェントにキーを追加
ssh-add ~/.ssh/id_ed25519

# 公開キーをGitHubに登録
cat ~/.ssh/id_ed25519.pub
```

#### 2. "fatal: remote origin already exists" エラー

**原因**: リモートリポジトリが既に設定されている

**解決方法**:
```bash
# 既存のリモートを削除
git remote remove origin

# 新しいリモートを追加
git remote add origin <新しいURL>
```

#### 3. "Your branch is ahead of 'origin/main'" メッセージ

**原因**: ローカルにプッシュしていないコミットがある

**解決方法**:
```bash
# リモートにプッシュ
git push
```

## 2025年のベストプラクティス

### 1. ブランチ戦略

```bash
# 機能開発用ブランチの作成
git checkout -b feature/user-authentication

# 作業完了後、mainブランチにマージ
git checkout main
git merge feature/user-authentication
```

### 2. コミットメッセージの規約

**Conventional Commits**形式を採用：

```bash
# 機能追加
git commit -m "feat: ユーザー認証機能を追加"

# バグ修正
git commit -m "fix: ログイン時のバリデーションエラーを修正"

# ドキュメント更新
git commit -m "docs: API仕様書を更新"

# リファクタリング
git commit -m "refactor: ユーザー管理クラスを最適化"
```

### 3. .gitignoreの活用

プロジェクトルートに`.gitignore`ファイルを作成：

```gitignore
# 依存関係
node_modules/
vendor/

# ビルド成果物
dist/
build/

# 環境設定
.env
.env.local

# IDE設定
.vscode/
.idea/

# OS生成ファイル
.DS_Store
Thumbs.db
```

### 4. プッシュ前のチェック

```bash
# リントチェック
npm run lint

# テスト実行
npm test

# ビルド確認
npm run build
```

## まとめ

この記事では、個人開発でのGit・GitHubの基本的な使い方を実践的に解説しました。

### 重要なポイント

1. **git init**: ローカルリポジトリの初期化
2. **git add**: ファイルをステージングエリアに追加
3. **git commit**: 変更をコミット（確定）
4. **git remote add**: リモートリポジトリを追加
5. **git push**: ローカルの変更をリモートに送信

### 次のステップ

- ブランチを使った開発フローの習得
- プルリクエスト（Pull Request）の活用
- イシュー（Issue）管理の習得
- GitHub Actionsを使ったCI/CD

これらの基本操作をマスターすることで、効率的なバージョン管理ができるようになり、開発の生産性が大幅に向上します。

## 参考資料

### 公式ドキュメント
- [Git公式ドキュメント](https://git-scm.com/doc)
- [GitHub Docs](https://docs.github.com/)
- [Pro Git book（日本語版）](https://git-scm.com/book/ja/v2)

### 学習リソース
- [GitHub Skills](https://skills.github.com/)
- [Atlassian Git tutorials](https://www.atlassian.com/git/tutorials)
- [Git入門（サル先生）](https://backlog.com/ja/git-tutorial/)

### ツール
- [GitKraken](https://www.gitkraken.com/) - Git GUI クライアント
- [Sourcetree](https://www.sourcetreeapp.com/) - 無料 Git GUI
- [Visual Studio Code](https://code.visualstudio.com/) - Git統合エディタ

---

*最終更新日: 2025年1月*