### 型・キャスト・真偽値・Null 判定

```php
gettype('ロボ玉');       // "string"（型名を文字列で返す）
is_string($v);           // 型ごとの真偽判定は is_* 系（is_array, is_object など）
$str = (string)12;       // 値の前に (型名) を付けてキャスト
$obj = (object)$assoc;   // 配列→オブジェクト: key がプロパティ名になる（stdClass 化）
$arr = (array)$instance; // オブジェクト→配列: 連想配列になる
```

- false 判定になる値は `false, null, 0, '0', '', []` の 6 つです。空配列 `[]` は false、`(object)[]` は true です。
- `is_null()` は null のみ true。`empty()` は `null, 0, "0", "", []` を「空」と判定します（`!isset($var) || $var == false` と同等）。`isset()` は「宣言済みかつ null 以外」で true（is_null の逆）です。
- 空配列の判定は `!($a == false)` / `count($a) !== 0` / `empty($a)` の 3 通りで書けます。
- key の存在確認はオブジェクト・クラスが `property_exists()`、連想配列が `array_key_exists()` です。後者は最初のレベルの key のみ探索します。

### 文字列操作

```php
$s = 'A' . 'B' . "\n";           // 連結は「 . 」、改行は "\n"
echo "名前は{$name}です";        // 変数展開はダブルクオートのみ。{} 付きが明示的
explode('/', $url);              // 区切り文字で分割。結果に区切り文字は含まれない
str_replace('なのだ！', '', $s); // 空文字への置換 = 削除
strlen('ロボ玉');                // 9（バイト数で数える）
mb_strlen('ロボ玉');             // 3（マルチバイト 1 文字を 1 と数える）
if (strpos($haystack, $needle) !== false) { /* 含まれる */ }
preg_match('/pattern/', $s);     // 1=マッチ, 0=非マッチ, false=失敗
preg_replace("/\r\n|\r|\n/", '', $s); // 改行コードの削除
```

- strpos は先頭一致で 0 を返すため `==` 比較だと false と誤判定します。必ず `===` / `!==` で比較し、マルチバイト文字には `mb_strpos()` を使います。
- HTML タグから属性値を取り出す例: `explode(" ", $tag)` → `preg_grep('/src=/', $parts)` → `str_replace('src=', '', $v)` の組み合わせです。
- HTML の変数への格納は、文字列連結のほか `ob_start()`（出力バッファリング）で HTML をそのまま記述して受け取る方法があります。

### 配列の操作（CRUD・検索・多次元配列）

```php
$a = ['x', 'y'];               // 作成は [] か array()
array_push($a, 'z');           // 追加（$a[] = 'z' も同じ）
$cut = array_splice($a, 1, 1); // index 指定で削除し、切り取った値を返す
unset($a[1]); $a = array_values($a); // unset は index が欠番になるため詰める
$a = array_values(array_diff($a, ['削除したい値'])); // 値そのものを指定して削除

in_array($needle, $array, true);     // 存在確認（真偽値）。第3引数で厳密比較
array_search($needle, $array, true); // 見つかった最初の key を返す
$names = array_column($records, 'type');         // 多次元配列から特定カラムの配列を生成
$map   = array_column($records, 'type', 'from'); // 第3引数で key にするカラムを指定
$hit   = $records[array_search('値', array_column($records, 'type'), true)]; // 行検索
```

- key に変数を使う場合は `$array[$varName] = 値;` や `$object->$varName = 値;` と書きます。
- foreach は `foreach($arr as $key => $value)` で配列・連想配列・オブジェクト・クラスインスタンスから key と value を取り出せます（private は対象外）。ループ制御は `break`（中断）と `continue`（スキップ）です。

### オブジェクト・stdClass・JSON

```php
$std = new stdClass();           // プロパティもメソッドも持たない標準クラス
$std->name = 'ロボ玉';           // 「->」でプロパティへアクセス・追加
$obj = (object)['a' => 1];       // スカラーや配列を object キャストすると stdClass になる

$json = json_encode($data, JSON_UNESCAPED_UNICODE); // 日本語を Unicode エスケープせず出力
$assoc = json_decode($json, true);  // 第2引数 true で連想配列、false で stdClass
```

- json_encode は連想配列を Object 構造の JSON に変換します。日本語は `JSON_UNESCAPED_UNICODE` を付けないと Unicode エスケープ表記になります。
- クラスインスタンスの json_encode は public プロパティのみ変換し、private・protected・メソッドは失われます。json_decode で戻しても stdClass になり、元クラスの Getter は呼び出せません。
- デバッグ出力は `var_dump()`（型・要素数付きで詳細、戻り値なし）、`var_export()`（有効な PHP コード形式）、`print_r()`（key/value を平易に表示）を使い分けます。後者 2 つは第 2 引数 true で文字列を返すため、`error_log(var_export($v, true), 3, "./debug.txt")` でファイル出力もできます。

### HTTP 通信（curl）と JavaScript 連携

```php
$curl = curl_init($url);  // 1. コネクションを開く
curl_setopt($curl, CURLOPT_CUSTOMREQUEST, "POST");  // GET/POST/PUT/DELETE を指定
curl_setopt($curl, CURLOPT_HTTPHEADER, ["Content-type: application/json"]);
curl_setopt($curl, CURLOPT_POSTFIELDS, json_encode($params)); // 送信データは JSON 化
curl_setopt($curl, CURLOPT_RETURNTRANSFER, true);   // レスポンスを文字列で受け取る
$response = curl_exec($curl);  // 2. 実行
$info = curl_getinfo($curl);   // 3. http_code などの通信情報を取得（200 判定に使う）
curl_close($curl);             // 4. コネクションを閉じる
```

- POST でデータ未設定だと「Error 411. The request must be chunked or have a content length.」が発生します。ボディ無しなら `CURLOPT_POSTFIELDS` に空配列か `array('Content-Length: 0')` を設定します。
- PHP → JS へは `json_encode()` した値を `<?php echo ?>` で埋め込み、JS 側で `JSON.parse()`（または直接展開）で受け取ります。連想配列は JS では Object になります。
- JS → PHP へは fetch API で `headers: {'Content-Type':'application/json'}`、`body: JSON.stringify(data)` を送信し、PHP 側は `file_get_contents('php://input')` → `json_decode()` で受け取り `echo json_encode($response)` で返却します。Cookie 経由（JS で Set → PHP で参照）でも受け渡せます。

### 日付・時間の操作

```php
date_default_timezone_set('Asia/Tokyo'); // タイムゾーンは忘れずに設定する
$now  = date("Y-m-d H:i:s");             // 現在日時をフォーマット指定で取得
$ts   = strtotime("2018-04-01");         // 日時文字列 → タイムスタンプ（int）
$date = date("Y-m-d H:i:s", $ts);        // タイムスタンプ → 日時文字列
date('Y/m/d', strtotime("+1 day"));      // 相対指定: +1 week / next Thursday なども可
$w = date('w');                          // 曜日番号（日曜 0 〜 土曜 6）
if ($w == 0 || $w == 6) { /* 土日判定 */ }
```

- 日時の比較計算は strtotime() でタイムスタンプ（数値）化してから大小比較します。深夜判定（例: 22 時〜5 時）は現在・開始・終了の各時刻をタイムスタンプ化して範囲比較で実装します。時刻フォーマットは H / G / h / g（24h・12h × 0 埋め有無）の 4 種から採用を決めておきます。

### 例外処理・強制終了・実行環境

```php
try {
    if (!$file_name) throw new Exception("Error file name not set.", 101);
    file_put_contents($path, 'text');               // ファイル作成 or 上書き
    file_put_contents($path, "\n追記", FILE_APPEND); // 第3引数 FILE_APPEND で追記
    $data = file_get_contents($path);               // 読み込み
    unlink($path);                                  // 削除
} catch (Exception $e) {
    $res = ['result' => false, 'error' => $e->getMessage(), 'code' => $e->getCode()];
} finally {
    return json_encode($res); // 成否に関わらず実行される（Response 返却などに使う）
}
```

- exit() は文字列なら出力して正常終了（ステータス 0）、数値（0〜254）なら終了ステータスになります（0 が正常、他は異常終了。255 は PHP 予約）。die() は exit() と等価です。
- 「Allowed memory size of XXX bytes exhausted」はメモリ不足です。php.ini の `memory_limit` を拡張して Web サーバーを再起動するか、`ini_set('memory_limit', '3G')` で一時変更します。長い処理では `unset($data)` の明示的な解放も有効です。php.ini の場所は `php --ini` か `php -i | grep php.ini` で確認できます。
- 外部コマンド実行は system()（結果をそのまま出力）と exec()（出力せず第 2 引数の変数に格納）を使い分けます。
- namespace はクラス・関数・定数・interface をグループ化して命名衝突を回避する仕組みで、`use 名前空間\クラス名`（`as` で別名可）でインポートします。可変長引数は `function f($a, ...$rest)` で定義し、可変部分は末尾に置きます。

### Laravel

```bash
composer create-project --prefer-dist laravel/laravel myapp "6.*"  # バージョン指定で作成
php artisan serve --host=localhost --port=8000  # 開発サーバー
php artisan route:list        # ルーティング一覧
php artisan make:controller RobotamaController
php artisan optimize:clear    # 全キャッシュを一括クリア
php artisan cache:clear       # 個別: config:clear / route:clear / view:clear
composer dump-autoload        # pull 後に動かない時、autoload を再生成
```

- 開発環境ではキャッシュ（`config:cache` で生成）は作成しない運用にします。変更が即反映されないためです。
- POST の「419 unknown status」は CSRF トークン未使用が原因です。フォームに `@csrf` を追加するか、`/app/Http/Kernel.php` の `VerifyCsrfToken::class` をコメントアウトして無効化します。
- CORS 設定は Laravel 7.0 以降は `/config/cors.php`（allowed_methods / allowed_origins / allowed_headers など）で行い、7.0 以前は `make:middleware Cors` で作ったミドルウェアに `Access-Control-Allow-Origin` 等のヘッダーを設定して Kernel.php に登録します。
- 「Target class [xxxController] does not exist」は Laravel 8 以降で発生します。RouteServiceProvider.php の `$namespace` 設定を有効化する（8 系はコメント解除、9 系は routes() 内に `->namespace($this->namespace)` を追加）か、use 文でコントローラーを追加して `Route::get('/path', [XxxController::class, 'method']);` の新記法へ移行します。

### Concrete5 (ConcreteCMS)

```php
use Concrete\Core\Support\Facade\Log;
\Log::addEntry('Debug-Message');               // 管理画面 > レポート > ログ で確認
\Log::addEntry(json_encode($array_or_object)); // 配列・Object は JSON 文字列化して出力
get_class($form);                              // Class 名を確認（API ドキュメント検索用）

// Express（組み込み簡易 DB）の CRUD
$entity  = Express::getObjectByHandle('table_name'); // Entity = テーブルの取得
$entries = (new EntryList($entity))->getResults();   // Entry = レコード一覧
Express::buildEntry('table_name')->setAttribute('name', 'ロボ玉')->save(); // 作成
Express::deleteEntry($entry->getId());               // 削除
```

- Express の用語対応: テーブル=エンティティ（ExpressObject）、カラム=属性（Attribute）、レコード=エントリー（Entry）、識別 ID=ハンドル（Handle）です。
- Job 内では例外を投げるだけでエラー結果が管理画面 UI に表示されます。API から Express へのデータ投入 Job は「既存 Entry を全削除 → curl で取得 → buildEntry / setAttribute で投入」の流れで実装できます。
- エンティティと属性の作成は `Express::buildObject()` と `addAttribute()` を使います。セレクト属性の選択肢は `SelectValueOption` に値・表示順・OptionList を設定し、`\Database::connection()->getEntityManager()` の persist / flush で保存します。全選択肢の削除は属性の Controller から `$controller->setOptions([]);` です。
- 画面が真っ白になる等の原因不明エラーはキャッシュ削除で解決することが多く、管理画面に入れなければ `/application/files/cache` を直接削除します。開発中はキャッシュ設定を OFF にします。プリティー URL・メンテナンスモードは `/application/config/generated_overrides/concrete.php` の `'url_rewriting'` / `'maintenance_mode'` を false で戻します。
- 日本語情報が少ないため、英語検索・ConcreteCMS API ドキュメント・有志の「Concrete CMS Cheat Sheet V8+」が参照先になります。
