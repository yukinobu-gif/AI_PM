# PM文書を顧客に提示する方法【完全ガイド】

## 概要

Markdown形式のPM文書を顧客に提示する方法を、**難易度別・用途別**に解説します。

---

## 🎯 用途別の最適な方法

| 用途 | 推奨方法 | 難易度 | 所要時間 | 品質 |
|---|---|---|---|---|
| **キックオフ会議** | PowerPoint | 中 | 2-3時間 | ⭐⭐⭐⭐⭐ |
| **週次報告** | Notion（自動） | 低 | 10分 | ⭐⭐⭐⭐ |
| **正式納品** | PDF（Pandoc） | 低 | 30分 | ⭐⭐⭐⭐ |
| **継続的共有** | Notion（自動） | 低 | 10分 | ⭐⭐⭐⭐⭐ |
| **印刷資料** | PDF（Pandoc） | 低 | 30分 | ⭐⭐⭐⭐ |

---

## 📋 方法1: Notion自動投稿（最も簡単！）⭐ 推奨

### メリット
- ✅ **自動化**: コマンド1つで投稿
- ✅ **リアルタイム共有**: 顧客とリアルタイムで共有
- ✅ **コメント機能**: フィードバック受付
- ✅ **バージョン管理**: 履歴追跡
- ✅ **継続更新**: 簡単に再投稿

### デメリット
- ⚠️ Mermaid図は手動で画像化が必要
- ⚠️ 表は手動で整形が必要

### 手順

#### STEP 1: 準備（初回のみ、5分）

```bash
# 1. Notion Integration作成
#    https://www.notion.so/my-integrations
#    → "New integration" → Token取得

# 2. Notionページ作成 & Integration接続
#    ページ右上「⋯」→「Add connections」

# 3. 環境変数設定
export NOTION_TOKEN="secret_xxx"
export NOTION_PAGE_ID="abc123"

# 4. Pythonライブラリインストール
pip install notion-client
```

#### STEP 2: 投稿（5分）

```bash
cd /home/user/AI駆動PM

# 対話式で投稿
./scripts/example_notion_upload.sh
# メニューで「2. 視覚資料7つを一括投稿」を選択

# または、直接コマンド
python3 scripts/export_to_notion.py \
  --dir 社内業務システム開発プロジェクト/docs/ \
  --pattern "1[2-8]_*.md"
```

#### STEP 3: 仕上げ（Notion上で、30分）

1. **Mermaid図を画像化**
   - Calloutブロックのコードをコピー
   - https://mermaid.live/ で画像化
   - Notionに画像として挿入

2. **表を整形**（必要に応じて）
   - 崩れた表を「Table」ブロックに変換

3. **レイアウト調整**
   - 見出しの調整
   - カラム配置

#### STEP 4: 顧客に共有（1分）

```
Notion右上「Share」
→ 「Share to web」ON（公開）
→ または顧客のメールアドレスを招待（限定公開）
→ リンクをコピーして送付
```

### 詳細ドキュメント
- `scripts/README_Notion連携.md`

---

## 📋 方法2: PDF変換（Pandoc）

### メリット
- ✅ **簡単**: コマンド1つで変換
- ✅ **印刷可能**: 紙資料として配布可能
- ✅ **フォーマル**: 正式納品に最適
- ✅ **自己完結**: Notionアカウント不要

### デメリット
- ⚠️ Mermaid図は事前に画像化が必要
- ⚠️ レイアウト調整が必要な場合あり

### 手順

#### STEP 1: Pandocインストール

```bash
sudo apt-get update
sudo apt-get install pandoc texlive-xetex texlive-lang-japanese
```

#### STEP 2: Mermaid図を画像化（手動、30分）

```bash
# Mermaid CLIをインストール（初回のみ）
npm install -g @mermaid-js/mermaid-cli

# 各Markdown内のMermaidコードを抽出
# → https://mermaid.live/ で画像化
# → images/12_gantt.png として保存
```

#### STEP 3: Markdownを編集（画像パス追加）

```markdown
# 元のMermaidブロックを削除して、画像に置き換え
![ガントチャート](images/12_gantt.png)
```

#### STEP 4: PDF変換

```bash
cd 社内業務システム開発プロジェクト/docs/

# 単一ファイル変換
pandoc 12_ガントチャート.md -o 12_ガントチャート.pdf \
  --pdf-engine=xelatex \
  -V documentclass=ltjarticle

# 複数ファイル一括変換
for file in 1[2-8]_*.md; do
  pandoc "$file" -o "${file%.md}.pdf" \
    --pdf-engine=xelatex \
    -V documentclass=ltjarticle
done
```

#### STEP 5: 顧客に送付

```bash
# PDFファイルをメールで送付、またはクラウドストレージで共有
```

---

## 📋 方法3: PowerPointプレゼン作成

### メリット
- ✅ **プレゼン最適**: キックオフ会議に最適
- ✅ **視覚的**: 図表が見やすい
- ✅ **柔軟**: レイアウト自由度が高い

### デメリット
- ⚠️ 手動作業が多い（2-3時間）
- ⚠️ 自動化が難しい

### 手順

#### STEP 1: PowerPoint作成

1. PowerPointを開く
2. 新規プレゼンテーション作成

#### STEP 2: スライド構成

```
1. 表紙: プロジェクト名、日付
2. 目次
3. プロジェクト概要（01_プロジェクト憲章.md）
4. プロジェクト体制図（14_プロジェクト体制図.md）
5. スケジュール（12_ガントチャート.md）
6. 業務フロー - 勤怠（13_業務フロー図.md）
7. 業務フロー - 経費（13_業務フロー図.md）
8. システム構成図（15_システム構成図.md）
9. RACI図（16_RACI図.md）
10. リスクマトリクス（17_リスクマトリクス図.md）
11. 画面遷移図（18_画面遷移図.md）
12. まとめ・Q&A
```

#### STEP 3: Mermaid図を画像化して挿入

1. https://mermaid.live/ でMermaidコードを画像化
2. PNG形式でダウンロード
3. PowerPointスライドに挿入

#### STEP 4: テキスト・表を追加

- Markdownのテキストをコピー&ペースト
- 表はExcelから貼り付け、またはPowerPoint表で再作成

---

## 📋 方法4: Googleドキュメント（手動）

### メリット
- ✅ **共同編集**: リアルタイム編集可能
- ✅ **無料**: Googleアカウントのみで利用可能
- ✅ **コメント機能**: フィードバック受付

### デメリット
- ⚠️ 手動作業が多い（1-2時間）

### 手順

#### STEP 1: Mermaid図を画像化

1. https://mermaid.live/ でMermaidコードを画像化
2. PNG形式でダウンロード

#### STEP 2: Googleドキュメント作成

1. 新規Googleドキュメント作成
2. Markdownテキストをコピー&ペースト
3. 見出しを設定（H1, H2, H3）
4. 箇条書きを設定

#### STEP 3: 画像挿入

- Mermaid図の箇所に画像を挿入

#### STEP 4: 共有

- 「共有」→ 顧客のメールアドレスを招待
- または「リンクを知っている全員」に設定

---

## 🎯 推奨フロー: あなたの場合

### ケース1: 顧客と継続的に共有したい場合

**推奨**: **Notion自動投稿** ⭐⭐⭐⭐⭐

```bash
# 初回セットアップ（5分）
export NOTION_TOKEN="secret_xxx"
export NOTION_PAGE_ID="abc123"
pip install notion-client

# 投稿（5分）
python3 scripts/export_to_notion.py \
  --dir 社内業務システム開発プロジェクト/docs/ \
  --pattern "1[2-8]_*.md"

# 仕上げ（30分）
# Notionで画像化・整形

# 共有（1分）
# Notion「Share」でリンク送付
```

**合計時間**: 約40分

---

### ケース2: キックオフ会議で説明したい場合

**推奨**: **PowerPoint** ⭐⭐⭐⭐⭐

```
1. Mermaid図を画像化（30分）
2. PowerPointスライド作成（1.5時間）
3. リハーサル（30分）
```

**合計時間**: 約2.5時間

---

### ケース3: 正式な納品資料として提出したい場合

**推奨**: **PDF（Pandoc）** ⭐⭐⭐⭐

```bash
# Mermaid図を画像化（30分）
# Markdown内の画像パスを更新（10分）

# PDF変換（5分）
for file in 1[2-8]_*.md; do
  pandoc "$file" -o "${file%.md}.pdf" \
    --pdf-engine=xelatex \
    -V documentclass=ltjarticle
done
```

**合計時間**: 約45分

---

## 📊 方法比較表

| 方法 | 自動化 | 所要時間 | 共同編集 | コメント | 印刷 | 品質 |
|---|---|---|---|---|---|---|
| **Notion自動** | ⭐⭐⭐⭐⭐ | 40分 | ✅ | ✅ | ❌ | ⭐⭐⭐⭐⭐ |
| **PDF (Pandoc)** | ⭐⭐⭐⭐ | 45分 | ❌ | ❌ | ✅ | ⭐⭐⭐⭐ |
| **PowerPoint** | ⭐⭐ | 2.5時間 | ⚠️ | ⚠️ | ✅ | ⭐⭐⭐⭐⭐ |
| **Googleドキュメント** | ⭐⭐ | 1.5時間 | ✅ | ✅ | ✅ | ⭐⭐⭐⭐ |

---

## 💡 実践的な推奨

### 初回提示: Notion + PowerPoint

1. **Notion**: 詳細資料として共有（継続的に更新）
2. **PowerPoint**: キックオフ会議で説明

### 週次報告: Notion

- 更新が簡単
- 顧客がいつでも最新版を閲覧可能

### 正式納品: PDF

- フォーマルな印象
- 改ざん防止

---

## 🚀 今すぐ始める

### 最速で顧客に提示する方法（40分で完了）

```bash
# 1. 環境変数設定（1分）
export NOTION_TOKEN="secret_xxx"
export NOTION_PAGE_ID="abc123"

# 2. ライブラリインストール（2分）
pip install notion-client

# 3. Notion投稿（5分）
cd /home/user/AI駆動PM
python3 scripts/export_to_notion.py \
  --dir 社内業務システム開発プロジェクト/docs/ \
  --pattern "1[2-8]_*.md"

# 4. Mermaid図を画像化（30分）
# https://mermaid.live/ で各図を画像化
# Notionに挿入

# 5. 顧客に共有（1分）
# Notion「Share」→ リンク送付
```

**完了！顧客がNotionで閲覧できます！** 🎉

---

## 📞 サポート

各方法の詳細は以下を参照:

- **Notion自動投稿**: `scripts/README_Notion連携.md`
- **Notion CLI**: `scripts/README_NotionCLI.md`
- **Pandoc変換**: https://pandoc.org/MANUAL.html

---

**作成日**: 2025-11-18
**更新日**: 2025-11-18
**バージョン**: 1.0.0
