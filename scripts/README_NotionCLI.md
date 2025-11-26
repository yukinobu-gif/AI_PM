# Notion CLI ガイド

## 概要

Notion CLIは存在しますが、**公式ツールではありません**。いくつかのサードパーティ製CLIがあります。

---

## 🔍 利用可能なNotion CLI

### 1. `@coastal-programs/notion-cli` ⭐ 推奨

**特徴**:
- AI自動化に最適化
- Notion API v5.2.1対応
- キャッシング、リトライロジック搭載
- TypeScript製

**インストール**:
```bash
npm install @coastal-programs/notion-cli
```

**基本的な使い方**:
```bash
# ワークスペース情報取得
./node_modules/.bin/notion-cli workspace info

# ページ作成
./node_modules/.bin/notion-cli page create \
  --parent-id YOUR_PAGE_ID \
  --title "新規ページ"

# ブロック追加
./node_modules/.bin/notion-cli block append \
  --block-id YOUR_PAGE_ID \
  --content "コンテンツ"
```

**制限事項**:
- ❌ Markdownの複雑な構造は非対応
- ❌ Mermaid図は非対応
- ❌ 表の自動変換は非対応
- ⚠️ Node.js 22以降が必要（推奨環境）

---

### 2. `notion-cli` (bntzio製)

**特徴**:
- 最もシンプル
- 基本的なCRUD操作のみ

**インストール**:
```bash
npm install -g notion-cli
```

**問題点**:
- ⚠️ 2021年から更新なし
- ⚠️ 古いNotion APIに依存
- ❌ 非推奨

---

### 3. `@litencatt/notion-cli`

**特徴**:
- 日本人開発者による
- 最近まで更新されている

**インストール**:
```bash
npm install @litencatt/notion-cli
```

**制限事項**:
- ドキュメントが少ない
- 複雑な操作には向かない

---

## 🎯 結論: どれを使うべきか？

### 用途別の推奨ツール

| 用途 | 推奨ツール | 理由 |
|---|---|---|
| **Markdown文書の一括投稿** | **Pythonスクリプト** ⭐ | 複雑な構造に対応 |
| 簡単なページ作成 | `@coastal-programs/notion-cli` | 基本操作に便利 |
| API動作確認 | `@coastal-programs/notion-cli` | テスト用 |
| 自動化スクリプト | **Pythonスクリプト** ⭐ | 柔軟性が高い |

---

## 📊 比較表

| 機能 | Pythonスクリプト | Notion CLI |
|---|---|---|
| Markdown見出し変換 | ✅ | ⚠️ 制限あり |
| 箇条書き変換 | ✅ | ⚠️ 制限あり |
| コードブロック変換 | ✅ | ✅ |
| Mermaid図対応 | ⚠️ Calloutで案内 | ❌ |
| 表変換 | ⚠️ Paragraph | ❌ |
| 一括投稿 | ✅ | ❌ |
| 複雑な構造 | ✅ | ❌ |
| インストール簡単度 | `pip install` | `npm install` |
| カスタマイズ性 | ✅ 高い | ⚠️ 低い |

---

## 💡 実践的な推奨アプローチ

### プロジェクト文書のNotion投稿

**最適解: Pythonスクリプトを使用**

理由:
1. ✅ Markdown文書の複雑な構造に対応
2. ✅ 一括投稿が簡単
3. ✅ Mermaid図をCalloutで適切に案内
4. ✅ カスタマイズが容易

```bash
# 推奨: Pythonスクリプト
python3 scripts/export_to_notion.py \
  --dir 社内業務システム開発プロジェクト/docs/ \
  --pattern "1[2-8]_*.md"
```

---

## 🔧 Notion CLI を使いたい場合

### セットアップ

```bash
cd /home/user/AI駆動PM

# インストール（ローカル）
npm install @coastal-programs/notion-cli

# 環境変数設定
export NOTION_TOKEN="secret_xxx"
export NOTION_PAGE_ID="abc123"
```

### 基本コマンド

#### 1. ワークスペース情報取得

```bash
./node_modules/.bin/notion-cli workspace info
```

#### 2. シンプルなページ作成

```bash
./node_modules/.bin/notion-cli page create \
  --parent-id $NOTION_PAGE_ID \
  --title "テストページ" \
  --content "これはテストです"
```

#### 3. ブロック追加

```bash
# ページIDを取得後
./node_modules/.bin/notion-cli block append \
  --block-id YOUR_NEW_PAGE_ID \
  --content "追加コンテンツ"
```

---

## 🚀 実践例: Notion CLIでシンプル投稿

### 例1: 単一ページ作成

```bash
#!/bin/bash

export NOTION_TOKEN="secret_xxx"
export NOTION_PAGE_ID="abc123"

# ページ作成
./node_modules/.bin/notion-cli page create \
  --parent-id $NOTION_PAGE_ID \
  --title "ガントチャート" \
  --content "プロジェクトスケジュール全体図"
```

**制限**:
- ❌ Markdownファイルの内容は自動で投稿できない
- ❌ 見出しや箇条書きは手動で追加が必要

---

## 📝 結論とベストプラクティス

### ✅ 推奨: Pythonスクリプトを使用

**理由**:
1. **Markdown完全対応** - 見出し、箇条書き、コードブロックを自動変換
2. **一括投稿** - 7ファイルを一度に投稿可能
3. **Mermaid対応** - Calloutで適切に案内
4. **カスタマイズ可能** - 必要に応じて拡張可能

```bash
# これが最適解
python3 scripts/export_to_notion.py \
  --dir 社内業務システム開発プロジェクト/docs/ \
  --pattern "1[2-8]_*.md"
```

### ⚠️ Notion CLIは以下の用途のみ

- API動作テスト
- シンプルなページ作成（タイトルとテキストのみ）
- スクリプトでの基本的なCRUD操作

---

## 🎯 あなたの場合の最適解

### 顧客にPM文書を提示する場合

**方法1: Notion投稿（Pythonスクリプト）** ⭐ 推奨

```bash
# 準備
export NOTION_TOKEN="secret_xxx"
export NOTION_PAGE_ID="abc123"
pip install notion-client

# 実行
python3 scripts/export_to_notion.py \
  --dir 社内業務システム開発プロジェクト/docs/ \
  --pattern "1[2-8]_*.md"

# 仕上げ（手動）
# 1. Notionで各ページを開く
# 2. Mermaid図を https://mermaid.live/ で画像化
# 3. 表を整形
# 4. 顧客に共有
```

**方法2: PDF変換（Pandoc）**

```bash
# Pandocでローカル変換
sudo apt-get install pandoc
pandoc 12_ガントチャート.md -o 12_ガントチャート.pdf
```

**方法3: Googleドキュメント（手動）**

1. Mermaid図を https://mermaid.live/ で画像化
2. Markdownテキストをコピー&ペースト
3. 画像を挿入
4. PDFエクスポート

---

## 📞 サポート

質問や不明点があれば、以下を確認してください:

1. **Pythonスクリプトの使い方**: `scripts/README_Notion連携.md`
2. **Notion API公式ドキュメント**: https://developers.notion.com/
3. **Coastal Programs Notion CLI**: https://github.com/coastal-programs/notion-cli

---

**まとめ: Pythonスクリプトを使うのが最適です！** 🎉

Notion CLIは基本的な操作には便利ですが、Markdown文書の複雑な構造を扱うにはPythonスクリプトが最適です。

**作成日**: 2025-11-18
**更新日**: 2025-11-18
**バージョン**: 1.0.0
