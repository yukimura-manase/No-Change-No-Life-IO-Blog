# Docker入門：基本用語とDocker-Systemの構造を理解する

## 目次

1. [はじめに](#はじめに)
2. [なぜDockerは難しく感じるのか？](#なぜdockerは難しく感じるのか)
3. [Dockerの基本用語を理解する](#dockerの基本用語を理解する)
   - [Docker](#docker-コンテナ型の仮想環境を作成配布実行するためのプラットフォーム)
   - [Docker-Engine](#docker-engine)
   - [Docker-Hub](#docker-hub)
   - [Docker-Image](#docker-image)
   - [Docker-Container](#docker-container)
   - [Dockerfile](#dockerfile)
   - [Docker Compose](#docker-compose)
4. [用語の関係性を理解する](#用語の関係性を理解する)
5. [まとめ](#まとめ)
6. [参考資料](#参考資料)

## はじめに

こんにちは、フロントエンドエンジニアのまさにょんです！

今回は、Dockerの基本用語について解説していきます。Dockerを学び始めると、さまざまな用語が出てきて混乱することがありますよね。この記事では、初心者の方でも理解しやすいように、基本的な用語を整理して説明します。

## なぜDockerは難しく感じるのか？

Dockerが難しく感じる理由を、以下の3つのポイントにまとめました：

### 1. Docker関連のCLI多すぎ問題

Dockerには新旧のコマンド体系があり、初心者を混乱させることがあります。例えば：
- 旧コマンド: `docker run`, `docker ps`, `docker images`
- 新コマンド: `docker container run`, `docker container ls`, `docker image ls`

### 2. Docker用語いろいろありすぎ問題

Docker-Image、Docker-Container、Dockerfile、Docker-Compose など、似たような名前の用語が多く、それぞれの違いや関係性がわかりにくいです。

### 3. Docker-エコシステムが複雑な問題

純粋なDocker以外にも、Docker-Compose、Docker-Hub、Docker Swarm、Kubernetesなど、周辺のシステムやツールが多数存在します。

今回は、特に2番目の「Docker用語」に焦点を当てて、基本的な用語を整理していきます。

## Dockerの基本用語を理解する

### Docker: コンテナ型の仮想環境を作成・配布・実行するためのプラットフォーム

**Docker**は、Docker社が開発した、コンテナ型の仮想環境を作成・配布・実行するためのプラットフォームです。

プラットフォーム（platform）とは、土台、基盤、Base-Systemといった意味合いの英単語です。例えば：
- SNSのプラットフォーム: Twitter、Instagram
- メッセージングのプラットフォーム: LINE、Facebook Messenger
- 検索エンジンのプラットフォーム: Google

Dockerも同様に、仮想環境を簡単に作成・配布・実行できる「仮想環境構築のプラットフォーム」です。

### Docker-Engine

**Docker-Engine**は、Dockerの核となるアプリケーションです。主な役割は：

1. Docker-ImageのContainer化
2. Docker-Containerの動作管理
3. ホストOSとContainerの間のリソース管理

Docker-Engineは、Linux上で動作するデーモンプロセス（dockerd）として実行され、Docker CLIからのコマンドを受け取って処理します。

```bash
# Docker-Engineの情報を確認
docker version
docker info
```

### Docker-Hub

**Docker-Hub**は、Docker-Imageをクラウド上で共有できるサービスで、「**Docker版のGitHub**」のようなものです。

主な特徴：
- 公式イメージや検証済みパブリッシャーのイメージを提供
- 自作のイメージをアップロードして共有可能
- パブリック/プライベートリポジトリの作成が可能
- 自動ビルド機能やWebhook連携も可能

```bash
# Docker-Hubからイメージをダウンロード
docker pull nginx:latest

# Docker-Hubにイメージをアップロード
docker push myusername/myimage:tag
```

### Docker-Image

**Docker-Image**は、Containerを作るための設定ファイル（テンプレート）です。

主な特徴：
- 読み取り専用のレイヤー構造
- アプリケーションとその依存関係をパッケージ化
- Docker-Containerを作成するための設計図・クラスのようなもの
- DockerfileからビルドするかDocker-Hubからダウンロード可能

イメージに含まれるもの：
1. Webサーバー（Apache、nginxなど）
2. データベース（MySQL、PostgreSQLなど）
3. フレームワーク（Ruby on Rails、Laravelなど）
4. 言語ランタイム（Node.js、Python、Javaなど）

```bash
# イメージの一覧表示
docker images

# イメージの詳細情報
docker inspect nginx:latest

# イメージの履歴表示
docker history nginx:latest
```

### Docker-Container

**Docker-Container**は、Docker-Imageを「実体化」（インスタンス化）したものです。

主な特徴：
- アプリケーションの実行環境が入った箱（Container）
- 外部の環境から隔離された独立した環境
- ホストOSの一部のリソースを使用して動作
- 起動・停止・削除などのライフサイクル管理が可能

```bash
# コンテナの作成と起動
docker run -d --name myapp nginx:latest

# コンテナの状態確認
docker ps -a

# コンテナ内でコマンド実行
docker exec -it myapp bash

# コンテナのリソース使用状況
docker stats myapp
```

### Dockerfile

**Dockerfile**は、ユーザーが独自に定義した設定ファイルで、Docker-Imageを作成するためのテキストファイルです。

主な特徴：
- Docker-Hubの既存イメージをベースにカスタマイズ可能
- アプリケーション固有の設定や依存関係を定義
- 再現性のある環境構築が可能

基本的な構文例：

```dockerfile
# ベースイメージの指定
FROM node:18-alpine

# メタデータの設定
LABEL maintainer="your-email@example.com"

# 作業ディレクトリの設定
WORKDIR /app

# ファイルのコピー
COPY package*.json ./

# コマンドの実行
RUN npm install

# アプリケーションコードのコピー
COPY . .

# ポートの公開
EXPOSE 3000

# コンテナ起動時のコマンド
CMD ["npm", "start"]
```

Dockerfileを使った流れ：
```
Dockerfile → (docker build) → Docker-Image → (docker run) → Docker-Container
```

### Docker Compose

**Docker Compose**は、複数のDockerコンテナを定義し、管理するためのツールです。

主な特徴：
- YAML形式で複数のコンテナの設定を記述
- 依存関係のあるコンテナを一括で管理
- 開発環境の構築を簡素化
- ネットワークやボリュームの設定も統合管理

docker-compose.ymlの例：

```yaml
version: '3.8'

services:
  # Webアプリケーション
  web:
    build: .
    ports:
      - "3000:3000"
    depends_on:
      - db
    environment:
      - DATABASE_URL=postgres://user:pass@db:5432/mydb
    volumes:
      - .:/app
    
  # データベース
  db:
    image: postgres:15
    environment:
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=pass
      - POSTGRES_DB=mydb
    volumes:
      - db_data:/var/lib/postgresql/data

volumes:
  db_data:
```

Docker Composeの基本コマンド：

```bash
# サービスの起動
docker-compose up -d

# サービスの停止
docker-compose down

# ログの確認
docker-compose logs -f

# サービスの状態確認
docker-compose ps
```

## 用語の関係性を理解する

これらの用語の関係性を図で表すと：

```
┌─────────────────┐
│   Dockerfile    │ ──build──→ ┌─────────────────┐
└─────────────────┘             │  Docker-Image   │
                                └─────────────────┘
                                         │
┌─────────────────┐                     │run
│  Docker-Hub     │ ──pull/push──→      ↓
└─────────────────┘             ┌─────────────────┐
                                │Docker-Container │
┌─────────────────┐             └─────────────────┘
│ Docker-Engine   │ ←──────── 管理 ──────────┘
└─────────────────┘

┌─────────────────┐
│ Docker Compose  │ ──────→ 複数のContainerを
└─────────────────┘         一括管理
```

## まとめ

Dockerの基本用語を理解することで、Dockerの全体像が見えてきます：

1. **Docker**: コンテナ技術のプラットフォーム
2. **Docker-Engine**: Dockerの核となる実行環境
3. **Docker-Hub**: イメージの共有サービス
4. **Docker-Image**: コンテナの設計図
5. **Docker-Container**: 実際に動作する環境
6. **Dockerfile**: カスタムイメージの設定ファイル
7. **Docker Compose**: 複数コンテナの管理ツール

これらの用語と概念を理解することで、Dockerを使った開発がよりスムーズになるはずです。次のステップとして、実際にDockerを使って簡単なアプリケーションを動かしてみることをお勧めします。

## 参考資料

- [Docker公式ドキュメント](https://docs.docker.com/)
- [Docker Hub](https://hub.docker.com/)
- [Dockerfileリファレンス](https://docs.docker.com/engine/reference/builder/)
- [Docker Compose仕様](https://docs.docker.com/compose/)
- [Dockerベストプラクティス](https://docs.docker.com/develop/dev-best-practices/)

---

*最終更新日: 2025年1月*