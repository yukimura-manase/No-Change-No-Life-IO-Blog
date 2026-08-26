### Docker の基本概念と環境構築フロー

Docker では `Dockerfile => Docker Image => Docker Container` の順で環境が作られます。Dockerfile は Image の設計図、Image は Container の実行に必要なファイル・メタ情報の集合体、Container は Image を実体化（インスタンス化）した仮想サーバーです。

- Docker Engine は「Docker CLI / REST API / Docker デーモン」の 3 要素で構成されるクライアント・サーバ型アプリケーションです。
- Docker Hub は Docker Image を共有するサービスです。ローカルに Image がない場合はレジストリから pull されます。
- Docker Compose は複数 Container の起動・停止・Build を `docker-compose.yml`（YAML）にまとめて管理するツールです。
- Container を削除すると、永続ストレージに保存していないデータは消失します（永続化は後述の Volume を使用します）。

### 新旧 Docker CLI とよく使うコマンド

Docker v1.13（2017 年）以降、CLI は「docker 対象 操作 オプション」の論理オブジェクト単位に再編成されました。旧コマンドとの互換は維持されています。

```bash
docker container ls        # 旧: docker ps（-a で停止中も表示）
docker image ls            # 旧: docker images
docker image build -t 名前 .   # Dockerfile から Image を作成（-t はタグ付け、. は Dockerfile の Path）
docker container run -d --name 名前 -e KEY=VAL -p 8000:3000 イメージ名
docker container exec -it コンテナ名 /bin/bash   # 実行中 Container 内で bash を起動
docker container logs -f コンテナ名              # 標準出力を確認（-f でリアルタイム表示）
docker container rm -f コンテナ名   # 起動中でも強制削除
docker image rm -f リポジトリ名     # 紐づく Container ごと削除
```

- `run` は `create`（作成）+ `start`（起動）を組み合わせたコマンドです。
- `-d`（detach）はバックグラウンド実行、`-it` は標準入出力と TTY を有効化して対話操作を可能にします。
- Container が存在する状態で `docker image rm` を実行すると `conflict: unable to remove repository reference` エラーになります。

### Dockerfile の命令文

```dockerfile
FROM python:3.8-slim-buster          # ベース Image を指定
WORKDIR /usr/src/app                 # 作業ディレクトリ（無ければ Container 内に作成される）
ENV FLASK_APP=app                    # 環境変数を設定
COPY ./app ./                        # Host のファイルを Image 側へコピー
RUN pip install --no-cache-dir -r requirements.txt   # Build 時に実行されるコマンド
EXPOSE 5000                          # Container が Listen する Port
CMD ["python", "app.py"]             # Container 起動時に実行されるコマンド
```

- `RUN`, `CMD`, `ENTRYPOINT`, `COPY`, `ADD` は `WORKDIR` 内で実行されます。未指定時はルートディレクトリで実行されます。
- `COPY` と `ADD` の使い分け: ファイルコピーのみなら `COPY`、URL からのダウンロードや tar の解凍を伴う場合は `ADD` を使用します。
- `ENTRYPOINT ["sh", "./setup.sh"]` で Container 起動時にシェルスクリプトを実行できます。スクリプト冒頭の `set -eu` は「エラーで即終了・未定義変数でエラー」の設定です。

### 言語・ミドルウェア別の環境構築

環境構築ハンズオン記事の共通パターンは「Dockerfile + docker-compose.yml を用意 → `docker-compose build` → `docker-compose run --rm サービス名 <雛形作成コマンド>` → `docker-compose up -d`」です。

```yaml
# React・TypeScript (FROM node:18.16.0-alpine, WORKDIR /usr/src/app)
services:
  frontend:
    build: .
    environment:
      - NODE_ENV=development
    volumes:
      - ./:/usr/src/app        # Host と Container のファイル共有
    command: sh -c 'cd frontend && yarn start'
    ports:
      - 8000:3000              # ホスト側:コンテナ側
    tty: true                  # 標準入出力を Lock させない
```

- React/TS: `docker-compose run --rm frontend sh -c 'npx create-react-app frontend --template typescript'` で雛形を作成します。
- Python・Flask: `FROM python:3.8-slim-buster`。`command: flask run --host=0.0.0.0`、`ports: "5001:5000"`。`FLASK_ENV: development` を設定すると開発用サーバーの Hot-Reload（変更検知の自動再起動）が働きます。
- Nuxt.js (Vue2・TS): `FROM node:lts` + `EXPOSE 3000` + `ENV HOST 0.0.0.0`。空ディレクトリ `app` を用意しないと `create-nuxt-app` が失敗します。`docker-compose run --rm frontend npx create-nuxt-app` で作成します。
- Next.js + Storybook + MUI + Recoil: `docker-compose run --rm frontend yarn create next-app . --ts`。ports に `3008:3000`（Next.js）と `6006:6006`（Storybook）の 2 つを定義します。
- MySQL: `image: mysql:8`。認証情報は `.env` を `env_file` で読み込み `${DB_PASS}` の形で展開します。設定は `./conf/my.cnf:/etc/mysql/conf.d/my.cnf`、データは名前付き Volume `mysql-db-store:/var/lib/mysql` で永続化します。
- PostgreSQL: `FROM postgres:11-alpine` に `ENV TZ Asia/Tokyo` と `ENV LANG ja_JP.UTF-8` を追加し、`docker container run --name postgres_db -e POSTGRES_PASSWORD=postgres -p 5435:5432 -d postgres_test` で起動、`psql -h localhost -p 5435 -U postgres postgres` で接続します。
- Nginx: `image: nginx:1.19`、`./html:/usr/share/nginx/html`（ドキュメントルート）をマウントします。設定カスタマイズは Local の `nginx.conf` を `./nginx.conf:/etc/nginx/nginx.conf` にマウントして反映します。`server_tokens off;` で Response Header からバージョン情報を除外、`add_header X-Frame-Options SAMEORIGIN;` でクリックジャッキング対策になります。`nginx -t`（設定テスト）、`nginx -s reload`（再読込）も使用します。
- Alpine Linux: `docker run -it alpine sh` のみで起動できます。イメージサイズ約 5MB で、パッケージは `apk update && apk add curl` で導入します。

### docker-compose の run / up / build / create / start の違い

| コマンド | 処理内容 | 備考 |
|---|---|---|
| run | Image と Container の作成 & 起動 | 1 つの Service のみ。`--rm` で終了後に Container を自動削除 |
| up | Image と Container の作成 & 起動 | depends_on / links で紐づく Container もまとめて起動 |
| build | Image の作成のみ | Container は作成しない |
| create / start | Container の作成 / 起動 | 個別に実行 |

- `up` / `run` は Image が既にあると作り直しません。パッケージ追加などで Image を更新したい場合は先に `docker-compose build` を実行します。
- `docker-compose down` は引数なしでカレントの `docker-compose.yml` を発見し、全 Container を一括停止 & 削除します。

### データ永続化: Volume とバインドマウント

- Volume は Container 内のファイルを Docker 管理下で永続化する仕組みで、DB データの永続化に使用します。`docker volume create --name db-volume` で作成し、`--volume 名前:/var/lib/mysql` または `--mount type=volume,src=名前,dst=/var/lib/mysql` でマウントします。
- バインドマウントは Host の既存ディレクトリをそのままマウントする仕組みで、開発時のソースコード共有に使用します。Container 内での削除が Host に波及する点に注意が必要です。公式は「まず Volume を検討し、必要な場合にバインドマウント」としています。
- `COPY` は image build 時点でファイルを Image に含めるため、元ファイルの変更反映には再 build が必要です。バインドマウントは Container に対して行われ、Host での変更が即時反映されます。

### ネットワークとコンテナ間通信

- 同一 `docker-compose.yml` 内の Container は Default で同じ Network に自動接続され、追加設定なしで通信できます。
- ユーザー定義ブリッジネットワークでは、同じ Network を割り当てるだけで相互通信でき、Container 間の DNS 解決が自動で行われ、通信範囲が同一 Network 内に限定されます。`--network-alias db` を付けるとホスト名 `db` で接続できます。
- 別々の docker-compose 間で通信する場合は `docker network create 名前` で共通 Network を作成し、各 `docker-compose.yml` の最上位階層と各サービス内の両方に `networks` を定義します。最上位側には `external: true`（compose 管理外の Network の意味）を指定します。
- 確認コマンド: `docker network ls`（一覧）、`docker network inspect 名前`（所属 Container と IP の確認）。疎通確認は Container 内に ping を導入（Debian 系: `apt-get install inetutils-ping`）して相手 IP へ実行します。
- `host.docker.internal` は Container から Host を参照するドメインですが、Docker Desktop（Mac / Windows）環境限定のため開発用途に留め、Container 間通信には Docker Network を使用します。

### 不要データの削除・軽量化（prune）

```bash
docker system df           # ストレージ使用量の確認
docker container prune     # 停止中の Container を一括削除
docker image prune         # 未使用 Image を削除（-a で未使用をすべて削除）
docker volume prune        # 未使用 Volume を削除
docker network prune       # 未使用 Network を削除
docker builder prune       # Build Cache を削除
docker system prune        # 上記を一括削除（Volume は --volumes 指定時のみ）
```

- 共通オプション: `-f`（確認をスキップ）、`--filter "until=24h"`（対象の制限）。
- 記事の実行例では `docker system prune` により 14.38GB が再利用可能になりました。
