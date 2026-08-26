### SELECT 文の基本と絞り込み条件

```sql
-- 基本形: SELECT カラム指定 FROM テーブル指定 WHERE 条件指定
SELECT DISTINCT release_year FROM books;             -- 重複行を1つにまとめる
SELECT name AS "書籍名" FROM books;                   -- カラムに別名を付ける
SELECT * FROM books WHERE name LIKE '%マンガ%';       -- 曖昧検索
SELECT * FROM authors WHERE gender = '男性' LIMIT 3;  -- 取得行数を制限
SELECT * FROM books WHERE release_year IS NOT NULL;  -- Null を除外
SELECT * FROM books WHERE total_page BETWEEN 300 AND 400;
SELECT * FROM books WHERE release_year IN (2004, 2008, 2018);
SELECT book_id, price * 1.1 AS tax_included_price FROM book_sales;  -- 取得時に計算
```

- LIKE のワイルドカードは `%`（任意の 0 文字以上）と `_`（任意の 1 文字）です。
- 比較演算子は `=` `<` `>` `<=` `>=` `<>`（不一致）が使えます。
- 文字列はシングルクォーテーションで囲むのが基本です。識別子は大文字・小文字を区別せず、小文字として認識させたい場合にダブルクォーテーションを使います。
- LIMIT の取得開始位置は OFFSET で指定します（先頭を 0 とカウント）。

### 集計・グループ化・並び替え

```sql
SELECT COUNT(*) FROM authors WHERE gender = '女性';   -- 行数 (SUM/AVG/MAX/MIN も同様)
SELECT release_year, COUNT(*) AS books_num FROM books
GROUP BY release_year
HAVING COUNT(*) >= 2
ORDER BY books_num DESC;
```

- 集計関数は SUM（合計）・MAX・MIN・AVG（平均）・COUNT（行数）で、GROUP BY と組み合わせてグループごとの集計に使えます。
- WHERE と HAVING の差は評価タイミングです。「WHERE → GROUP BY → HAVING」の順に処理され、WHERE はグループ化前の元データへの条件、HAVING はグループ化後の集計結果への条件です。
- `ORDER BY 列 ASC` は昇順（小→大。ascending の略）、`DESC` は降順（大→小。descending の略）です。日付なら昇順は古い→新しい、文字列なら a→z の順です。
- JavaScript 側の並び替えは `sort((a, b) => a - b)` が昇順、`(a, b) => b - a` が降順です。`sort()` は元配列を変更する破壊的メソッド、`toSorted()` はコピーを返し元配列を変更しません。

### INSERT / UPDATE / DELETE と一括 INSERT

```sql
INSERT INTO events (id, name, max_num) VALUES (3, '2022 WEBデザイントレンド', 100);
UPDATE events SET max_num = 30 WHERE name = '最新の英語学習法を学ぼう';
DELETE FROM events WHERE name = '最新の英語学習法を学ぼう';

-- 1回の INSERT で複数行を一括挿入する (VALUES をカンマ区切りで並べる)
INSERT INTO `brand_relation_statistics` (`id`, `brand_id`, `brand_post_count`) VALUES
('1534264577', 2, 17),
('7729387562', 2, 28),
('388052213', 2, 42);
```

- UPDATE / DELETE は WHERE で対象レコードを特定してから実行するのが基本です。一括 INSERT はテストデータの投入時に使えます。

### サブクエリと JOIN

```sql
-- サブクエリ: () 内の結果を1つのテーブルとみなしてメインクエリが実行される
SELECT * FROM books
WHERE total_page > (SELECT total_page FROM books WHERE name = 'コードと回路');

-- 中間テーブルを介した3テーブル結合
SELECT books.name AS book_name, authors.name AS author_name
FROM books
JOIN book_authors ON books.id = book_authors.book_id
JOIN authors ON book_authors.author_id = authors.id;
```

- 実行順序は「サブクエリ → メインクエリ」です。サブクエリ単体を先に実行して結果を確認してから、メインクエリに組み込む手順で組み立てられます。
- JOIN の ON 句には、結合する 2 テーブルで相互に等しい値を持つカラム（多くの場合 id）を左辺・右辺に指定します。

### SQL の分類とトランザクション

- DDL（データ定義言語）: CREATE / ALTER / DROP。DB やテーブルの構造を定義します。
- DML（データ操作言語）: SELECT / INSERT / UPDATE / DELETE。レコードを操作します。
- DCL（データ制御言語）: GRANT / REVOKE。アクセス権限を制御します。
- TCL（トランザクション制御言語）: BEGIN / COMMIT / ROLLBACK。整合性を保つための制御です。
- トランザクションは「処理の開始から終了までをワンセット」とする処理単位で、COMMIT（結果を確定・反映）か ROLLBACK（開始前の状態へ取り消し）のどちらかで終了します。COMMIT されるまで処理は反映されず、処理途中のエラーによる中途半端な結果の反映を防ぐのが ROLLBACK です。

### MySQL (MariaDB) の運用コマンド

```bash
mysql -u root -p -h 127.0.0.1 -P 3308 RobotamaDB   # ログイン (localhost は 127.0.0.1 指定が安全)
mysqldump -u root -p RobotamaCMS > robotama.dump   # Dump 取得 (ログイン不要)
mysql -u root -p RobotamaCMS < robotama.dump       # Restore
mysql -u root -p -e "select * from users" test_db > /tmp/mysql.txt  # 実行結果をファイル出力
```

```sql
CREATE USER 'ユーザ名'@'ホスト名' IDENTIFIED BY 'パスワード';
GRANT ALL PRIVILEGES ON RobotamaDB.* TO Robotama@localhost;
SHOW GRANTS FOR 'Robotama'@'localhost';
FLUSH PRIVILEGES;                       -- 権限設定が反映されない時にリロード
SHOW DATABASES; USE robotamadb; SHOW TABLES;
DESC users;                             -- テーブル設計の確認
SHOW FULL COLUMNS FROM users;           -- Collation・Comment 含む詳細
SHOW VARIABLES LIKE 'port';             -- ポート確認 (既定 3306)
SHOW ENGINES;                           -- ストレージエンジン一覧 (InnoDB が DEFAULT)
```

- 環境によっては接続先を `localhost` のままにするとログインエラーが発生するため、`127.0.0.1` を指定します。
- `DROP TABLE IF EXISTS` を使うと、テーブルが存在しない場合のエラーを回避できます。

### PostgreSQL の運用コマンド

```bash
psql -h <host> -p <port> -U <username> -d <database_name>   # 接続 (既定ポート 5432)
```

```sql
\l               -- データベース一覧    \c <DB>   -- DB 切り替え
\dt              -- テーブルのみ一覧    \d <TABLE> -- テーブル構造の詳細
\du              -- ロール一覧          \dn        -- スキーマ一覧
\dp <TABLE>      -- テーブルの操作権限確認 (\z も同じ)
CREATE ROLE robotama LOGIN;
ALTER ROLE robotama NOLOGIN;
GRANT SELECT, INSERT, UPDATE, DELETE ON users TO robotama;
REVOKE SELECT, INSERT, UPDATE, DELETE ON users FROM robotama;
CREATE DATABASE test OWNER robotama ENCODING UTF8;
```

- ロール属性は login / superuser / createdb / createrole / replication / password の 6 つです。
- `\d` は View・Index・Sequence を含む一覧、`\dt` はテーブルのみの一覧です。ヘルプは `\h`（SQL）と `\?`（psql メタコマンド）で参照できます。

### MariaDB/MySQL のログ設定・チューニングとエラー対応

```ini
# my.ini (Windows) / my.cnf (Linux) に設定
log-error = error.log                  # error ログ
slow_query_log = 1                     # slow query ログ (1 で有効)
slow_query_log_file = slow.log
long_query_time = 1                    # 何秒以上のクエリを記録するか (1 秒未満も指定可)
log_queries_not_using_indexes = 1      # インデックス未使用クエリも記録
general_log = 1                        # query ログ (全 SQL を記録・容量増大に注意)
general_log_file = query.log
log-bin = mysql-bin                    # バイナリログ (差分復旧・レプリケーション用)
expire_logs_days = 7                   # バイナリログの保持期間

innodb_buffer_pool_size = 10G          # InnoDB がデータを保持するメモリ領域
max_connections = 150                  # スレッドの最大接続数
thread_cache_size = 100                # スレッドキャッシュ保持最大数
```

- チューニングは「DB 設定 (Config) の最適化」（全体への適用）と「Query の最適化」（Slow Query の個別改善）の 2 系統に分かれます。
- InnoDB はほぼすべてのデータを `innodb_buffer_pool_size` のメモリ内に保存するため、この値の設定が最重要です。搭載メモリーの 50〜80% を割り当て、DB 専用サーバーなら 80% 程度まで割り当てます（記事の例では 16GB 中 10GB）。
- 接続クライアント数が多い場合は max_connections と thread_cache_size を拡張します。スレッド増加分だけメモリ消費も増えるため、接続数が非常に多い場合は読み取り専用レプリケーションサーバーでの負荷分散を検討します。
- query ログ (general_log) は全 SQL を記録するため容量が増大しやすく、開発時のデバッグや一時調査向けです。Windows には logrotate がないため、常用するなら bat ファイルの定期実行でローテーションを組みます。
- エラー「InnoDB: (Duplicate key) writing word node to FTS auxiliary index table」は Index の重複・破損が原因で、該当 DB の Dump を取って再投入すると Index が自動で再生成され解消します。
- エラー「a foreign key constraint fails」への対応は、`SET FOREIGN_KEY_CHECKS = 0;` で外部キー制約を一時的に無効化し、対象レコードを削除後に `SET FOREIGN_KEY_CHECKS = 1;` で戻します。
