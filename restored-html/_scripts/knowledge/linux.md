### 基本のファイル操作コマンド

```bash
pwd                  # カレントディレクトリのルートからのPathを表示 (print working directory)
ls                   # ファイル・ディレクトリ名の一覧表示
ls -l                # 権限設定などの詳細情報付きで表示
ls -al               # 隠しファイルを含むすべてを詳細付きで表示
clear                # コンソールの出力情報を消去
cd <Path>            # 指定ディレクトリへ移動 (cd / でルート、cd ~ でホーム、cd ../ で1つ上、cd ../.. で2つ上)
mkdir <dir>          # ディレクトリ作成
rmdir <dir>          # 空ディレクトリの削除 (中にファイルがあるとエラー)
touch <file>         # ファイル作成
cat <file>           # ファイルの中身を出力
cp <file> <コピー先>  # ファイルのコピー (ディレクトリは cp -a <dir> <コピー先>)
mv <対象> <名前orPath> # 名前変更 (拡張子も変更可) または移動
rm <file>            # ファイル削除
rm -r <dir>          # ディレクトリを中身ごと一括削除
```

- 中身のあるディレクトリは `rmdir` では削除できないため、`rm -r` で一括削除するか、`rm` で 1 つずつ消してから `rmdir` します。
- ルートディレクトリ「/」は階層の最上部、ホームディレクトリ「~」はログイン時に最初にいるディレクトリです。Mac では `/Users/<ユーザー名>` がホームに当たり、`.zshrc` などの設定ファイルはここに置かれます。

### パーミッションの読み方と chmod

```bash
ls -al
# -rw-r--r--  1 robotama staff 67 ... .gitconfig
#  ↑ 1文字目: - はファイル / d はディレクトリ / l はシンボリックリンク
#  ↑ 2〜4文字目=所有者, 5〜7文字目=所有グループ, 8〜10文字目=その他 (r=読取, w=書込, x=実行, -=権限なし)

chmod 777 file.txt      # 数値指定: r=4, w=2, x=1 の合計。桁は 所有者/グループ/その他 の順
chmod 744 file.txt      # 所有者のみ全権限、他は読み取りのみ
chmod a=r file.txt      # アルファベット指定: u/g/o/a × =(上書き)/+(追加)/-(削除) × rwx
chmod +x sample.sh      # 実行権限だけを追加 (ShellScript の permission denied 対策)
sudo chmod -R 777 packages/  # -R で再帰的にディレクトリ内すべてへ適用。Operation not permitted 時は sudo を付与
```

- 「permission denied」エラーは、読み・書き・実行いずれかの権限を解放することで解決できる場合がほとんどです。
- `=` は既存設定をすべて上書き、`+` は既存設定への追加という差があるので使い分けます。

### echo・リダイレクトとコマンド連結記号

```bash
echo 'Robotama'            # コンソールへ標準出力
echo $?                    # 直前のコマンドの終了ステータス (0=成功, 1=失敗, 127=コマンドが見つからない)
echo 'text' > file.txt     # ファイルへ出力 (中身をすべて上書き。ファイルが無ければ新規作成)
echo 'text' >> file.txt    # ファイルの末尾へ追記

mkdir Test && cd Test      # && : 左が成功 (返値0) のときだけ右を実行
mkdi Test; cd Test         # ;  : 成功・失敗に関わらず連続実行
mkdi Test || echo '失敗'   # || : 左が失敗したときだけ右を実行 (エラー処理向き)
ls -al | tee file.txt && open file.txt  # | : 左の実行結果を右のコマンドの入力に渡す
```

- `tee` は標準入力を受け取り、ファイルへ書き込みながら同時に標準出力するコマンドです。
- Linux コマンドは `;` 区切りで 1 行にまとめて実行できます。

### ShellScript の基本文法

```bash
robotama="ロボ玉"     # 変数定義。= の前後にスペースを入れるとエラー
echo ${robotama}      # 展開は $変数名 / "$変数名" / ${変数名}。'...'内では展開されない
readonly gunmar='神聖グンマー帝国'  # 定数 (再代入で readonly variable エラー)
echo `echo $robotama` # バッククオートは変数展開に加えコマンドも実行する
echo $(($x + 2))      # 算術は $(( )) を使う。POSIX準拠の全シェルで動作 (exprやletは環境依存)

array=(2 4 6)         # 配列は () と半角スペースで定義
echo ${array[0]}      # 要素参照。${array[@]}=全要素, ${#array[@]}=要素数
array+=(30 40)        # まとめて追加

# 条件式は test または [ ]。数値: -eq -ne -gt -ge -lt -le / 文字列: = != /
# ファイル: -nt(より新しい) -ot(より古い) -e(存在) -d(ディレクトリ) / 論理: -a -o !
if [ $x -ge 60 ]; then echo "60以上"
elif [ $x -ge 20 ]; then echo "20以上"
else echo "19以下"; fi

case $signal in
  "red") echo "stop!" ;;
  *) echo "..." ;;      # どれにも当てはまらない場合は *)
esac

while [ $i -lt 12 ]; do i=$(($i + 1)); echo $i; done  # while : で無限ループ。continue / break も使用可
for i in ${a[@]}; do echo $i; done

echo $0 $1 $2 $@ $#   # 実行ファイル名 / 引数1 / 引数2 / 全引数 / 引数の数
read key              # ユーザー入力を変数へ格納 (入力とEnterを待機)
select option in Gunma Saitama Tokyo; do echo $option; break; done  # 番号選択式の入力
function JoJo () { local i=12; echo "$1・$2"; }  # 関数。変数は既定でグローバル、local でローカル化
```

- 実行は `./sample.sh` のようにパス指定します。`permission denied` の場合は `chmod +x sample.sh` で実行権限を付与します。
- 日付は `date` コマンドで取得します。GNU 版では `date -d '2 days ago'` のような過去・未来指定や `date '+%Y-%m-%d'` のフォーマット指定ができます。Mac (BSD 系) の date はオプション体系が異なる点に注意します。

### プロセス・ポートの調査と強制終了

```bash
lsof -i :3000    # 指定ポートを使用中のプロセスを表示 (未使用なら何も表示されない)
pgrep node       # プロセス名から PID を検索 (ユーザー・グループ等のパターンも指定可)
lsof -p 1234     # PID から開いているファイルやネットワーク接続の詳細を確認
kill 15487       # PID を指定してプロセスを強制終了 (ポート解放にも使う)
```

- 「ポート番号 → PID」は `lsof -i :ポート番号`、「プロセス名 → PID」は `pgrep`、終了はどちらも `kill PID` という組み合わせで対処します。

### curl・ping によるネットワーク確認

```bash
curl http://example.jp/                # HTTPメソッド未指定は GET になる
curl -X GET https://jsonplaceholder.typicode.com/todos/1   # REST API の GET 通信テスト
curl -X POST http://httpbin.org/post -H "content-type: application/json" -d '{"robotama": "kawaii"}'
                                       # POST は -X POST 必須。-H でヘッダー追加、-d で送信ボディ指定
curl -v URL     # リクエスト/レスポンスヘッダー・ボディをすべて表示 (Debug向き。ステータスコードも確認できる)
curl -i URL     # レスポンスヘッダー + ボディを表示
curl -I URL     # レスポンスヘッダーのみ表示
curl URL > out.html      # 実行結果をファイルへ出力 (curl -o out.html URL でも同じ)
curl -O URL/file.html    # リクエスト先のファイル名のまま保存
curl -h all              # help の全表示。curl -h http のようにカテゴリ別表示も可

ping google.com          # ネットワーク疎通確認。Ctrl+C で統計表示
ping google.com -c 3     # -c で送信回数を指定
```

- curl は「client for URL」の略で、HTTP 以外にも FTP・SMTP・POP3 など多数のプロトコルに対応します。
- その他の curl オプション: `-L`(リダイレクト追従)、`-u`(ユーザー名・パスワード)、`-b`(クッキー)、`-F`(ファイルアップロード)、`-s`(余計な出力を抑止)、`-S`(エラー表示)、`-w`(出力フォーマット指定)。
- ping の結果では「packet loss」に注目します。0.0% なら疎通に問題なし、損失がある場合は過大なトラフィックや伝送誤りなどでパケットが届いていないことを示します。

### IPアドレスの確認と VPN 接続 (Mac)

```bash
ifconfig                     # ローカルIP (プライベートIP) の確認。inet や 192. で検索し 192.168.XXX.XXX を探す
curl ipecho.net/plain; echo  # グローバルIPの確認
curl inet-ip.info            # グローバルIPの確認 (別サービス)
```

- グローバル IP は CMAN などの確認用 Web サイトでも調べられます。
- Mac の VPN 接続は「システム設定 > ネットワーク > VPN構成を追加」で設定します。VPN 接続してもグローバル IP が変わらない場合は「サービスの順序を設定」で VPN を Wi-Fi より上位にすると、VPN 側のグローバル IP が使用されます。

### Mac の Shell 設定と PATH・環境変数

```bash
echo $SHELL          # 使用中の Shell を確認 (通常 zsh か bash。Catalina 以降のデフォルトは zsh)
cat /etc/shells      # 設定可能な Shell の一覧
chsh -s /bin/zsh     # デフォルト Shell の変更 (change shell)。変更後はターミナルを再起動
bash                 # 一時的に bash と対話モードになる (exit で抜ける)

echo $PATH           # PATH の確認。「:」が区切り文字
export PATH=$PATH:通したいPATH   # PATH の追加 (export 単体ではターミナルを閉じると消える一時設定)
echo 'export PATH=$HOME/.nodebrew/current/bin:$PATH' >> ~/.zshrc  # 設定ファイルへ追記して永続化
source ~/.zshrc      # 設定ファイルの再読み込み (これかターミナル再起動をしないと反映されない)

which ls             # コマンドの実体 Path を調べる (not found なら Path が通っていない)
env                  # 設定済みの環境変数をすべて表示 (printenv も同じ)
locate psql          # 事前作成されたデータベースからファイル・ディレクトリを高速検索
```

- 永続化用の設定ファイルは zsh なら `~/.zshrc`、bash なら `~/.bash_profile` で、ターミナルを新規に開いたときに読み込まれます。無ければ `touch .zshrc` で作成します。
- 環境変数設定の基本形は `export 環境変数名=環境変数の値` です。
- Shell は、ユーザーのコマンドを OS のカーネルに伝える仲介プログラムです。sh (Bourne Shell) が最古で、bash は sh の拡張、zsh は bash から派生した Shell という関係にあり、現在のシェルスクリプト作成では bash や zsh の使用が推奨されます。
