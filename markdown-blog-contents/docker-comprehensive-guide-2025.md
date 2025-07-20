# Docker完全ガイド 2025年版：コンテナ技術の基礎から実践まで

## はじめに

Dockerは、アプリケーションを**コンテナ**と呼ばれる軽量で移植可能な環境にパッケージ化する技術です。2025年現在、Dockerは開発からデプロイメントまでのワークフローを革新的に改善し、多くの開発チームで標準的なツールとなっています。

### なぜDockerが重要なのか？

1. **環境の一貫性**: 「私の環境では動く」問題を解決
2. **高速なデプロイメント**: 数秒でアプリケーションを起動
3. **リソースの効率化**: 仮想マシンより軽量
4. **スケーラビリティ**: 簡単に水平スケーリングが可能
5. **開発効率の向上**: チーム間での環境共有が容易

## 第1章：Dockerの基本概念

### 1.1 主要なコンポーネント

#### Dockerイメージ
- アプリケーションとその依存関係を含む**読み取り専用**のテンプレート
- レイヤー構造で効率的なストレージを実現
- Dockerfileから構築される

#### Dockerコンテナ
- イメージから作成される**実行可能なインスタンス**
- 独立したプロセスとして動作
- ライフサイクル：作成 → 実行 → 停止 → 削除

#### Docker Hub（レジストリ）
- イメージを保存・共有するためのクラウドサービス
- 公式イメージや検証済みパブリッシャーのイメージを提供
- プライベートレジストリも構築可能

### 1.2 アーキテクチャ

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Docker    │     │   Docker    │     │   Docker    │
│   Client    │────▶│   Daemon    │────▶│  Registry   │
│  (docker)   │     │ (dockerd)   │     │ (Docker Hub)│
└─────────────┘     └─────────────┘     └─────────────┘
```

## 第2章：Dockerのインストール

### 2.1 システム要件

#### Windows
- Windows 10/11 64-bit Pro/Enterprise/Education
- WSL 2 有効化
- 4GB以上のRAM
- BIOS仮想化機能の有効化

#### macOS
- macOS 10.15以降
- 4GB以上のRAM
- Apple Silicon (M1/M2) または Intel CPU

#### Linux
- 64-bit OS
- カーネル 3.10以降
- 4GB以上のRAM

### 2.2 インストール手順

#### Ubuntuの例：
```bash
# 古いバージョンの削除
sudo apt-get remove docker docker-engine docker.io containerd runc

# 必要なパッケージのインストール
sudo apt-get update
sudo apt-get install ca-certificates curl gnupg lsb-release

# Docker公式GPGキーの追加
sudo mkdir -p /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg

# リポジトリの設定
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

# Dockerのインストール
sudo apt-get update
sudo apt-get install docker-ce docker-ce-cli containerd.io docker-compose-plugin

# 動作確認
sudo docker run hello-world
```

## 第3章：基本的なDockerコマンド

### 3.1 イメージ操作

```bash
# イメージの検索
docker search nginx

# イメージのダウンロード
docker pull nginx:latest

# イメージ一覧の表示
docker images

# イメージの削除
docker rmi nginx:latest
```

### 3.2 コンテナ操作

```bash
# コンテナの作成と実行
docker run -d --name my-nginx -p 8080:80 nginx:latest

# 実行中のコンテナ一覧
docker ps

# 全てのコンテナ一覧（停止中も含む）
docker ps -a

# コンテナの停止
docker stop my-nginx

# コンテナの開始
docker start my-nginx

# コンテナの削除
docker rm my-nginx

# コンテナ内でコマンド実行
docker exec -it my-nginx bash

# コンテナのログ確認
docker logs my-nginx
```

### 3.3 その他の便利なコマンド

```bash
# システム情報の表示
docker info

# ディスク使用量の確認
docker system df

# 不要なリソースの削除
docker system prune -a
```

## 第4章：Dockerfileの作成

### 4.1 基本的なDockerfile

```dockerfile
# ベースイメージの指定
FROM node:18-alpine

# 作業ディレクトリの設定
WORKDIR /app

# 依存関係ファイルのコピー
COPY package*.json ./

# 依存関係のインストール
RUN npm ci --only=production

# アプリケーションコードのコピー
COPY . .

# ポートの公開
EXPOSE 3000

# アプリケーションの起動
CMD ["node", "server.js"]
```

### 4.2 マルチステージビルド（2025年推奨）

```dockerfile
# ビルドステージ
FROM node:18-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

# 本番ステージ
FROM node:18-alpine AS production
WORKDIR /app

# 非rootユーザーの作成
RUN addgroup -g 1001 -S nodejs
RUN adduser -S nodejs -u 1001

# ビルドステージから必要なファイルのみコピー
COPY --from=builder --chown=nodejs:nodejs /app/dist ./dist
COPY --from=builder --chown=nodejs:nodejs /app/package*.json ./

RUN npm ci --only=production

# ユーザーの切り替え
USER nodejs

EXPOSE 3000

# ヘルスチェックの設定
HEALTHCHECK --interval=30s --timeout=3s --start-period=40s --retries=3 \
  CMD node healthcheck.js

CMD ["node", "dist/server.js"]
```

## 第5章：2025年のDockerベストプラクティス

### 5.1 セキュリティ

#### 1. 非rootユーザーでの実行
```dockerfile
# ユーザーの作成と切り替え
RUN adduser -D -u 1001 appuser
USER appuser
```

#### 2. 最小権限の原則
```bash
# 読み取り専用ファイルシステムでの実行
docker run --read-only --tmpfs /tmp nginx
```

#### 3. イメージスキャン
```bash
# Trivyを使用した脆弱性スキャン
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \
  aquasecurity/trivy image myapp:latest
```

#### 4. シークレット管理
```dockerfile
# ビルド時のシークレット（Docker BuildKit使用）
# syntax=docker/dockerfile:1
FROM alpine
RUN --mount=type=secret,id=mysecret \
  cat /run/secrets/mysecret
```

### 5.2 イメージの最適化

#### 1. 適切なベースイメージの選択
```dockerfile
# ❌ 非推奨：大きなイメージ
FROM ubuntu:latest

# ✅ 推奨：軽量なAlpineベース
FROM alpine:3.18

# ✅ 推奨：言語固有の軽量イメージ
FROM node:18-alpine
```

#### 2. レイヤーの最小化
```dockerfile
# ❌ 非推奨：複数のRUN命令
RUN apt-get update
RUN apt-get install -y curl
RUN apt-get install -y git

# ✅ 推奨：1つのRUN命令にまとめる
RUN apt-get update && \
    apt-get install -y \
      curl \
      git \
    && rm -rf /var/lib/apt/lists/*
```

#### 3. .dockerignoreの活用
```
# .dockerignore
node_modules
npm-debug.log
.git
.gitignore
README.md
.env
.DS_Store
.vscode
```

### 5.3 パフォーマンスの最適化

#### 1. ビルドキャッシュの活用
```dockerfile
# 依存関係を先にコピー（キャッシュ効率化）
COPY package*.json ./
RUN npm ci
# その後にアプリケーションコードをコピー
COPY . .
```

#### 2. リソース制限の設定
```bash
# CPUとメモリの制限
docker run -d \
  --name myapp \
  --cpu-shares 512 \
  --memory 1g \
  --memory-reservation 750m \
  myapp:latest
```

## 第6章：Docker Compose

### 6.1 基本的な構成

```yaml
# docker-compose.yml
services:
  web:
    build: .
    ports:
      - "3000:3000"
    environment:
      - NODE_ENV=production
    depends_on:
      - db
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:3000/health"]
      interval: 30s
      timeout: 10s
      retries: 3

  db:
    image: postgres:15-alpine
    environment:
      POSTGRES_DB: myapp
      POSTGRES_USER: user
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  redis:
    image: redis:7-alpine
    command: redis-server --appendonly yes
    volumes:
      - redis_data:/data

volumes:
  postgres_data:
  redis_data:
```

### 6.2 Composeコマンド

```bash
# サービスの起動
docker compose up -d

# ログの確認
docker compose logs -f web

# サービスの停止
docker compose down

# サービスの再構築
docker compose build --no-cache

# 特定のサービスのみ起動
docker compose up -d db redis
```

## 第7章：本番環境での運用

### 7.1 ロギングとモニタリング

```dockerfile
# 構造化ログの出力
FROM node:18-alpine
RUN npm install -g pino-pretty
ENV NODE_ENV=production
CMD ["node", "server.js", "|", "pino-pretty"]
```

### 7.2 ヘルスチェック

```dockerfile
HEALTHCHECK --interval=30s --timeout=3s --start-period=40s --retries=3 \
  CMD curl -f http://localhost:3000/health || exit 1
```

### 7.3 グレースフルシャットダウン

```javascript
// server.js
process.on('SIGTERM', () => {
  console.log('SIGTERM signal received: closing HTTP server');
  server.close(() => {
    console.log('HTTP server closed');
    process.exit(0);
  });
});
```

## 第8章：CI/CDとの統合

### 8.1 GitHub Actionsの例

```yaml
name: Docker Build and Push

on:
  push:
    branches: [ main ]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Docker Buildx
      uses: docker/setup-buildx-action@v2
    
    - name: Login to Docker Hub
      uses: docker/login-action@v2
      with:
        username: ${{ secrets.DOCKER_USERNAME }}
        password: ${{ secrets.DOCKER_TOKEN }}
    
    - name: Build and push
      uses: docker/build-push-action@v4
      with:
        context: .
        push: true
        tags: |
          myuser/myapp:latest
          myuser/myapp:${{ github.sha }}
        cache-from: type=gha
        cache-to: type=gha,mode=max
```

## まとめ

Dockerは2025年においても、モダンなアプリケーション開発に欠かせないツールです。本記事で紹介した内容を実践することで：

1. **開発効率の向上**: 環境構築の時間を削減
2. **セキュアな運用**: ベストプラクティスに従った安全な設定
3. **スケーラブルなアーキテクチャ**: コンテナベースの設計
4. **継続的なデリバリー**: CI/CDパイプラインとの統合

これらの知識を活用して、より効率的で安全なアプリケーション開発を実現しましょう。

## 参考リンク

- [Docker公式ドキュメント](https://docs.docker.com/)
- [Docker Hub](https://hub.docker.com/)
- [Dockerfile リファレンス](https://docs.docker.com/engine/reference/builder/)
- [Docker Compose仕様](https://docs.docker.com/compose/compose-file/)

---

*最終更新日: 2025年1月*