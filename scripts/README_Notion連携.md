# Notion自動連携ガイド

## 概要

Markdown形式のPM文書を**自動的にNotionに投稿**するスクリプトです。

---

## 📋 準備

### 1. Notion Integration作成

#### ステップ1: Integrationを作成

1. https://www.notion.so/my-integrations にアクセス
2. 「+ New integration」をクリック
3. 以下を入力:
   - **Name**: `AI駆動PM連携`（任意の名前）
   - **Associated workspace**: 自分のワークスペースを選択
4. 「Submit」をクリック
5. **Internal Integration Token**をコピー
   - 形式: `secret_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`
   - ⚠️ このTokenは外部に漏らさないこと！

#### ステップ2: Notionページを作成

1. Notionで新規ページを作成
   - 例: 「社内業務システムプロジェクト」
2. ページが作成されたら、URLをコピー
   - 例: `https://www.notion.so/My-Project-abc123def456...`
   - `abc123def456...` の部分が**Page ID**

#### ステップ3: Integrationに権限を付与

1. 作成したNotionページを開く
2. 右上の「**⋯**（三点リーダー）」をクリック
3. 「**Add connections**」をクリック
4. 作成したIntegration（`AI駆動PM連携`）を選択
5. 「Confirm」をクリック

✅ これで準備完了！

---

## 🚀 使い方

### インストール

```bash
# 必要なPythonライブラリをインストール
pip install notion-client
```

### 基本的な使い方

#### 環境変数を設定（推奨）

```bash
# Notion Integration Tokenを設定
export NOTION_TOKEN="secret_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"

# 投稿先のNotion Page IDを設定
export NOTION_PAGE_ID="abc123def456789"
```

#### 単一ファイルを投稿

```bash
cd /home/user/AI駆動PM

# ガントチャートを投稿
python scripts/export_to_notion.py \
  --file 社内業務システム開発プロジェクト/docs/12_ガントチャート.md
```

#### 複数ファイルを一括投稿

```bash
# 視覚資料7つを一括投稿
python scripts/export_to_notion.py \
  --dir 社内業務システム開発プロジェクト/docs/ \
  --pattern "1[2-8]_*.md"
```

#### 環境変数を使わない場合

```bash
python scripts/export_to_notion.py \
  --token "secret_xxxxxxxx" \
  --page-id "abc123def456" \
  --file 社内業務システム開発プロジェクト/docs/12_ガントチャート.md
```

---

## 📊 投稿される内容

### 変換される要素

| Markdown要素 | Notion表示 |
|---|---|
| `# 見出し1` | Heading 1 |
| `## 見出し2` | Heading 2 |
| `### 見出し3` | Heading 3 |
| `- 箇条書き` | Bulleted List |
| `1. 番号付きリスト` | Numbered List |
| `---` | Divider（水平線） |
| ` ```コード``` ` | Code Block |
| 通常テキスト | Paragraph |

### Mermaid図について

⚠️ **重要**: Notion APIはMermaid図を直接表示できません。

**スクリプトの対応**:
- Mermaid図は**Calloutブロック**として投稿
- Mermaidコードがテキストで表示される
- 手動で画像化が必要

**画像化の手順**:
1. Calloutブロックに表示されたMermaidコードをコピー
2. https://mermaid.live/ を開く
3. コードをペースト
4. 「PNG」ボタンで画像ダウンロード
5. Notionページに画像として挿入

---

## 🎯 実行例

### 例1: ガントチャートを投稿

```bash
cd /home/user/AI駆動PM

python scripts/export_to_notion.py \
  --file 社内業務システム開発プロジェクト/docs/12_ガントチャート.md
```

**結果**:
- Notionに「12_ガントチャート」という子ページが作成される
- 見出し、表、テキストが自動変換される
- Mermaidガントチャートは「📊 Mermaid図」というCalloutとして表示

### 例2: すべての視覚資料を一括投稿

```bash
python scripts/export_to_notion.py \
  --dir 社内業務システム開発プロジェクト/docs/ \
  --pattern "1[2-8]_*.md"
```

**結果**:
- 12_ガントチャート.md
- 13_業務フロー図.md
- 14_プロジェクト体制図.md
- 15_システム構成図.md
- 16_RACI図.md
- 17_リスクマトリクス図.md
- 18_画面遷移図.md

上記7つのファイルが自動的にNotionに投稿される

---

## 🛠️ トラブルシューティング

### エラー: `notion-client`がインストールされていません

```bash
pip install notion-client
```

### エラー: 認証に失敗しました

- Notion Tokenが正しいか確認
- Integrationがページに接続されているか確認（Add connections）

### エラー: ファイルが見つかりません

- ファイルパスが正しいか確認
- カレントディレクトリを確認（`pwd`コマンド）

### 投稿されたがMermaid図が表示されない

**正常な動作です**。Notion APIの制約により、Mermaid図は直接表示できません。

**対処方法**:
1. Calloutブロックに表示されたMermaidコードをコピー
2. https://mermaid.live/ で画像化
3. 画像をNotionに挿入

---

## 📝 よくある質問

### Q1: 表はどうなりますか？

**A**: Notion APIは表の直接挿入に制限があります。現在は以下のように表示されます:
- Markdownの表は**Paragraphブロック**として投稿
- 見た目は崩れますが、内容は保持される
- 手動で「Table」ブロックに変換することをお勧めします

### Q2: 一度に何ファイルまで投稿できますか？

**A**: 制限はありませんが、Notion APIのレート制限があります:
- 1秒あたり3リクエストまで
- 大量投稿時は自動的に待機します

### Q3: 既存のNotionページを更新できますか？

**A**: 現在のスクリプトは**新規子ページ作成**のみ対応しています。
更新機能が必要な場合は、スクリプトを拡張する必要があります。

### Q4: 画像は自動で投稿されますか？

**A**: いいえ。Markdownに埋め込まれた画像は投稿されません。
手動でNotionに画像をアップロードしてください。

---

## 🎨 実用的なワークフロー

### 推奨手順: 顧客へのNotion共有

#### Phase 1: 初回投稿

```bash
# 1. 環境変数設定
export NOTION_TOKEN="secret_xxx"
export NOTION_PAGE_ID="abc123"

# 2. 視覚資料を一括投稿
cd /home/user/AI駆動PM
python scripts/export_to_notion.py \
  --dir 社内業務システム開発プロジェクト/docs/ \
  --pattern "1[2-8]_*.md"
```

#### Phase 2: Mermaid図の画像化

1. Notionで各ページを開く
2. Calloutブロックを見つける
3. Mermaidコードをコピー
4. https://mermaid.live/ で画像化
5. 画像をダウンロード
6. Calloutブロックの下に画像を挿入

#### Phase 3: 表の整形

1. 表が崩れている箇所を確認
2. Notionの「Table」ブロックを挿入
3. データを手動でコピー

#### Phase 4: 顧客に共有

1. Notionページ右上の「Share」をクリック
2. 「Share to web」をONにする（公開）
   - または、顧客のメールアドレスを招待（限定公開）
3. リンクをコピーして顧客に送付

---

## 🚀 高度な使い方

### カスタマイズ例1: 自動画像化（Puppeteerを使用）

Mermaid図を自動で画像化したい場合は、以下のツールを追加できます:

```bash
# Mermaid CLIをインストール
npm install -g @mermaid-js/mermaid-cli

# Mermaid図を画像化
mmdc -i input.mmd -o output.png
```

### カスタマイズ例2: 定期的な自動同期

cronで定期的にNotionを更新:

```bash
# crontab -e
# 毎日12:00にNotionを更新
0 12 * * * cd /home/user/AI駆動PM && python scripts/export_to_notion.py --dir 社内業務システム開発プロジェクト/docs/ --pattern "1[2-8]_*.md"
```

---

## 📞 サポート

質問やバグ報告は、プロジェクトのIssueトラッカーに投稿してください。

---

**作成日**: 2025-11-18
**更新日**: 2025-11-18
**バージョン**: 1.0.0
