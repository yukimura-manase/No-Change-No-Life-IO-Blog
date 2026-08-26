### 環境構築とコマンド（pyenv / pip / Jupyter）

M1 Mac では Homebrew → pyenv → Python の順に導入します。pyenv は複数の Python バージョンを切り替えるためのツールです。

```bash
brew install pyenv

# ~/.zshrc に追記する
PYENV_ROOT=$HOME/.pyenv
PATH=$PYENV_ROOT/bin:$PATH
eval "$(pyenv init -)"

pyenv install --list   # install できるバージョンの一覧
pyenv install 3.11.3
pyenv global 3.11.3    # 指定バージョンを有効化
pyenv versions         # 有効化状況の確認（* が現在のバージョン）
```

pip の頻出コマンドは次のとおりです。

```bash
pip install パッケージ名==1.0        # バージョン指定 install
pip install --upgrade パッケージ名   # バージョンアップ
pip list | grep パッケージ名          # 導入済みパッケージの検索
pip check                            # 依存関係の問題を確認
pip freeze > requirements.txt        # 一覧をファイル化
pip install -r requirements.txt      # 一覧から一括 install
python -m pip install --upgrade pip setuptools  # pip 自体の更新
```

- `pip list` は pip / setuptools 自身も含む全パッケージをタブ区切りで表示し、`pip freeze` は `パッケージ名==バージョン` 形式で表示します。requirements.txt の作成には `pip freeze` を使用します。
- Jupyter Notebook は `pip install jupyter` → `jupyter notebook` で、Jupyter Lab は `pip install jupyterlab` → `jupyter lab` で起動します。Jupyter Lab はモジュールベースの UI で、ファイルエクスプローラーとターミナルが統合されています。

### HTTP 通信（requests）と SSL エラー対処

requests モジュールで GET / POST 通信を実装します（`pip install requests` が必要です。標準ライブラリは urllib）。

```python
import requests

# GET
response = requests.get("https://jsonplaceholder.typicode.com/todos/1")
response.json()         # レスポンスボディを dict として取得
response.status_code    # 200 など
response.text           # ボディを文字列で取得
response.headers        # レスポンスヘッダ
response.url            # リクエスト時の URL

# POST（ボディは json=、ヘッダは headers= で指定）
request_body = {'title': 'robotama', 'body': 'purupuru', 'userId': 1}
response = requests.post("https://jsonplaceholder.typicode.com/posts", json=request_body)
```

- `response.json()` の戻り値は dict 型のため、`jsonData['id']` のように key 名で参照します。`vars(response)` を pprint すると Response オブジェクトの内部を確認できます。
- 自己署名証明書のサーバーへ https 通信すると `ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED]` が発生します。対処は 2 通りです。

```python
# 1. 証明書の検証を無効化する（開発環境・イントラネット向け）
response = requests.post(POST_URL, json=request_body, verify=False)

# 2. SSL 証明書までのファイル Path を渡して検証させる
response = requests.post(POST_URL, json=request_body, verify='/etc/ssl/certs')
```

### 型の宣言・確認・変換（キャスト）

Python は動的型付け言語ですが、`変数: 型` の形で型を宣言できます。型の確認は `type()`、変換は `型名(データ)` です。

```python
import datetime

string: str = 'ロボ玉'
integer: int = 12
double: float = 12.34
boolean: bool = True
array: list = ['a', 'b']
dictionary: dict = {'key': 'value'}

type(string)          # <class 'str'>

int('12')             # str -> int
float('12.34')        # str -> float
str(30)               # int -> str

# datetime <-> str の相互変換
date1 = datetime.datetime(2022, 9, 30, 22, 15, 30)
date1.strftime("%Y/%m/%d %H:%M:%S")                            # datetime -> str
datetime.datetime.strptime('2022/09/30 22:15:30', '%Y/%m/%d %H:%M:%S')  # str -> datetime
```

### JSON / CSV の読み書きと変換

JSON ファイルの読み込みは `json.load()`、dict から JSON 文字列の作成は `json.dumps()` です。

```python
import json

jsonFile = open('./Robotama.json', 'r', encoding="utf-8")
parseData = json.load(jsonFile)   # JSON 文字列をパース -> dict 型になる
parseData['skill']['purupuru']    # dict として key で参照

# dict -> JSON 文字列（encode）。戻り値は str 型
jsonEncode = json.dumps(parseData, ensure_ascii=False, indent=2)
```

- `ensure_ascii=False` で日本語を Unicode エスケープせずそのまま出力し、`indent=2` で半角スペース 2 つ分のインデントを付与します。

CSV → JSON 変換は `csv.DictReader` と `json.dumps` の組み合わせで実装できます。

```python
import csv, json

with open(csv_file_path, 'r') as csv_file:
    csv_data = csv.DictReader(csv_file)
    json_data = json.dumps([row for row in csv_data], ensure_ascii=False)

with open('robotama.json', 'w') as json_file:
    json_file.write(json_data)
```

CSV を指定行数まで切り取る場合は pandas の `iloc`（integer location: 整数の位置指定で行・列を切り取るメソッド）を使います。

```python
import pandas as pd

df = pd.read_csv(csv_file_path, encoding="utf-8")
cut_df = df.iloc[0:8, :]                     # 0〜8 行目の区間を切り取る
cut_df.to_csv('result.csv', index=None, header=True)  # CSV として Export
```

Word / Excel / PowerPoint / PDF / txt からのテキスト抽出は、それぞれ `docx`・`openpyxl`・`pptx.Presentation`・`pdfminer` を使用します。txt / CSV は `chardet.detect` でエンコーディングを判定してから読み込むと、Shift_JIS などにも対応できます。

```python
from chardet import detect

with open(file, 'rb') as f:
    b = f.read()
enc = detect(b)                    # エンコーディングを判定
s = b.decode(encoding=enc['encoding'])
```

### 例外処理（try / except / else / finally）とログ出力（logging）

例外処理の各ブロックの役割は次のとおりです。

```python
import traceback

try:
    # 通常の処理。失敗として扱いたい箇所では raise Exception("メッセージ") を使う
    value = data['skill']['robotama']
except Exception as error:
    # 異常系の処理。traceback.format_exc() で例外の詳細情報を取得できる
    error_msg: str = traceback.format_exc()
    print(error_msg)
else:
    # 正常系（例外が発生しなかったとき）の処理
    print(value)
finally:
    # 成功 / 失敗に関わらず必ず実行される処理
    pass  # 例外を無視したい場合は except 内で pass を使う
```

ログ出力は標準ライブラリ logging を使用します。ログレベルは重要度の高い順に CRITICAL > ERROR > WARNING > INFO > DEBUG の 5 段階で、設定したレベル以上のログだけが出力されます（WARNING 設定時は WARNING / ERROR / CRITICAL のみ）。

```python
import logging
from logging.handlers import TimedRotatingFileHandler

logging.basicConfig(level=logging.WARNING)
logger = logging.getLogger('log_test.py')  # 引数がログの出力名になる

# フォーマット: 実行時間: ファイル名: 行番号: ログレベル名: メッセージ
formatter = logging.Formatter('%(asctime)s: %(filename)s: %(lineno)d: %(levelname)s: %(message)s')

# ファイル出力
file_handler = logging.FileHandler('./logs/test.log', encoding='utf-8')
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)

# 標準出力へも出す場合は StreamHandler を追加する
sh = logging.StreamHandler()
sh.setFormatter(formatter)
logger.addHandler(sh)

# ログローテーション: 1 日ごとに切り替え、20 ファイル(20 日分)まで保存
day_handler = TimedRotatingFileHandler(
    filename='./logs/day.log', when='D', interval=1, backupCount=20, encoding='utf-8'
)
day_handler.suffix = "%Y%m%d"  # ローテーション時にファイル名へ年月日を付加
```

- `when` は 'S', 'M', 'H', 'D', 'midnight' を指定できます。

### スクリプト実行の制御とデバッグ出力

`__name__` の値はファイルの読み込み・実行状況で変わります。

```python
def func():
    print('__name__ is', __name__)

if __name__ == '__main__':
    # python コマンドで直接実行されたときだけ動く
    func()
```

- 他ファイルから import されたとき: `__name__` はモジュール名（ファイル名）になります。
- `python ファイル名.py` でスクリプトとして実行したとき: `__name__` は `'__main__'` になります。import された場合は `if __name__ == '__main__':` 以下は実行されません。

デバッグ用の出力関数は 3 種類を使い分けます。

```python
import pprint
pprint.pprint(robotamaList)  # list や dict を要素ごとに改行して整形出力

from IPython.core.display import display
display(df)                  # DataFrame の表レイアウトを保持して表示
```

- `print()` は改行せず 1 行でそのまま出力、`pprint()`（pretty-print）は複雑・長大なデータ構造を整形して出力します。
- スクリプトの実行ユーザーは `os.getlogin()` または `getpass.getuser()` で取得できます。

### import 系エラーの解決

`AttributeError: partially initialized module 'requests' has no attribute 'get' (most likely due to a circular import)` は、実行ファイル名がモジュール名（例: `http.py`）と一致し、自分自身をモジュールとして import して循環している状態が原因です。ファイル名を変更すれば解決します。

VSCode で「インポート "XXXXX" をソースから解決できませんでした」と表示される場合は、Pylance の警告であり、プログラム自体は正常に実行できます。`pip show パッケージ名` の Location でモジュール格納ディレクトリを確認し、setting.json に追加すると解消します。

```json
"python.analysis.extraPaths": [
  "/Users/yourName/.pyenv/versions/3.11.3/lib/python3.11/site-packages"
]
```
