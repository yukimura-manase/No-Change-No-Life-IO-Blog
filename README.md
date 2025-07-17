# WordPress サイト - No Change No Life

このリポジトリは、SANGOテーマを使用したWordPressサイトのソースコードです。

## 概要

- **CMS**: WordPress
- **テーマ**: SANGO v2.19.6（日本製プレミアムテーマ）+ 子テーマ
- **ホスティング**: ConoHa
- **言語**: 日本語

## 技術スタック

### コアコンポーネント
- WordPress（最新版）
- SANGO Theme by SARUWAKA
- SANGO Child Theme（カスタマイズ用）
- MySQL（ConoHa提供）

### 主要プラグイン

#### セキュリティ
- **SiteGuard WP Plugin** - ログインURLのカスタマイズ、セキュリティ強化
- **Invisible reCAPTCHA** - スパム対策

#### SEO・パフォーマンス
- **Rank Math SEO** - SEO最適化
- **EWWW Image Optimizer** - 画像最適化
- **Cache Clear ConoHa** - キャッシュ管理

#### コンテンツ管理
- **SANGO Theme Gutenberg** - SANGOテーマ専用ブロック
- **Contact Form 7** - お問い合わせフォーム
- **Table of Contents Plus** - 目次自動生成
- **Highlighting Code Block** - コードハイライト

#### その他
- **WP Multibyte Patch** - 日本語処理の最適化（必須）
- **Broken Link Checker** - リンク切れチェック
- **Google Site Kit** - Google サービス連携
- **Ad Invalid Click Protector** - 不正クリック対策

## セットアップ

### 前提条件
- PHP 7.4以上
- MySQL 5.7以上
- Apache/Nginx

### インストール手順

1. リポジトリをクローン
```bash
git clone [repository-url]
```

2. データベース設定
   - `wp-config.php`のデータベース情報を環境に合わせて更新

3. ファイルをWebサーバーに配置

4. WordPressのインストールウィザードを実行

### 重要な設定

#### ログインURL
セキュリティのため、管理画面のURLが変更されています：
```
https://[ドメイン]/login_03968/
```
（通常の`/wp-admin/`ではありません）

#### データベース
- ホスト: `mysql90.conoha.ne.jp`
- 文字セット: UTF-8

## 開発ガイドライン

### テーマのカスタマイズ

すべてのカスタマイズは**子テーマ**で行ってください：

- CSS: `/wp-content/themes/sango-theme-child/style.css`
- エディタースタイル: `/wp-content/themes/sango-theme-child/my-gutenberg.css`
- PHP: `/wp-content/themes/sango-theme-child/functions.php`

**注意**: 親テーマ（SANGOテーマ本体）のファイルは直接編集しないでください。

### コーディング規約
- WordPress コーディング規約に準拠
- 日本語コメントOK
- マルチバイト文字対応必須

### Git運用
- 機密情報（パスワード、APIキーなど）はコミットしない
- `wp-config.php`の本番環境情報は含めない
- アップロードファイル（`/wp-content/uploads/`）は除外

## ディレクトリ構造

```
.
├── wp-admin/          # WordPress管理画面
├── wp-content/        # コンテンツディレクトリ
│   ├── languages/     # 言語ファイル（日本語）
│   ├── plugins/       # プラグイン
│   ├── themes/        # テーマ
│   │   ├── sango-theme/       # 親テーマ（編集禁止）
│   │   └── sango-theme-child/ # 子テーマ（カスタマイズ用）
│   └── uploads/       # メディアファイル（Gitで管理しない）
├── wp-includes/       # WordPressコア
└── wp-config.php      # 設定ファイル
```

## セキュリティ

### 実装済みのセキュリティ対策
1. カスタムログインURL（SiteGuard）
2. ログイン試行回数制限
3. 画像認証（CAPTCHA）
4. WAFチューニングサポート
5. 管理ページアクセス制限

### セキュリティ上の注意
- 定期的なWordPress本体・プラグインの更新
- 強力なパスワードの使用
- 不要なプラグインの削除
- バックアップの定期実行

## メンテナンス

### バックアップ
- BackWPupの設定推奨
- データベースとファイルの両方をバックアップ

### 更新手順
1. バックアップを取る
2. ステージング環境でテスト
3. プラグインを更新
4. テーマを更新
5. WordPress本体を更新
6. 動作確認

### パフォーマンス最適化
- EWWW Image Optimizerで画像を自動最適化
- ConoHaのキャッシュ機能を活用
- 不要なプラグインの無効化

## トラブルシューティング

### よくある問題

1. **ログインできない場合**
   - URL: `/login_03968/` を使用しているか確認
   - ブラウザのキャッシュをクリア

2. **日本語の文字化け**
   - WP Multibyte Patchが有効か確認
   - データベースの文字コードを確認

3. **キャッシュの問題**
   - Cache Clear ConoHaでキャッシュをクリア
   - ConoHaコントロールパネルからサーバーキャッシュもクリア

## ライセンス

- WordPress: GPLv2
- SANGOテーマ: 商用ライセンス（要購入）
- 各プラグイン: それぞれのライセンスに準拠

## サポート

- SANGOテーマ: [公式サポートフォーラム](https://saruwakakun.design)
- WordPress: [日本語フォーラム](https://ja.wordpress.org/support/)
- ConoHa: [公式サポート](https://www.conoha.jp/support/)

## 貢献

このプロジェクトへの貢献を歓迎します：
1. このリポジトリをフォーク
2. 機能ブランチを作成（`git checkout -b feature/amazing-feature`）
3. 変更をコミット（`git commit -m '素晴らしい機能を追加'`）
4. ブランチにプッシュ（`git push origin feature/amazing-feature`）
5. プルリクエストを作成

---

最終更新: 2025年7月
