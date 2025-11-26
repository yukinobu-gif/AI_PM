#!/bin/bash
# Notion CLI を使った簡単アップロードスクリプト

set -e

echo "================================================"
echo "  Notion CLI による自動投稿"
echo "================================================"
echo ""

# 環境変数チェック
if [ -z "$NOTION_TOKEN" ]; then
    echo "❌ エラー: NOTION_TOKEN が設定されていません"
    echo ""
    echo "設定方法:"
    echo "  export NOTION_TOKEN=\"secret_xxxxxxxx\""
    echo ""
    exit 1
fi

if [ -z "$NOTION_PAGE_ID" ]; then
    echo "❌ エラー: NOTION_PAGE_ID が設定されていません"
    echo ""
    echo "設定方法:"
    echo "  export NOTION_PAGE_ID=\"abc123def456\""
    echo ""
    exit 1
fi

echo "✅ 環境変数確認OK"
echo ""

# Notion CLI のパス
NOTION_CLI="./node_modules/.bin/notion-cli"

if [ ! -f "$NOTION_CLI" ]; then
    echo "❌ エラー: Notion CLIがインストールされていません"
    echo ""
    echo "インストール方法:"
    echo "  npm install @coastal-programs/notion-cli"
    echo ""
    exit 1
fi

# 使い方を表示
cat << 'EOF'
📝 Notion CLIの基本コマンド:

1. ワークスペース情報を取得
   ./node_modules/.bin/notion-cli workspace info

2. ページを作成
   ./node_modules/.bin/notion-cli page create \
     --parent-id $NOTION_PAGE_ID \
     --title "新規ページ" \
     --content "ページ内容"

3. ブロックを追加
   ./node_modules/.bin/notion-cli block append \
     --block-id $NOTION_PAGE_ID \
     --content "追加するコンテンツ"

⚠️  注意:
  Notion CLIは基本的なAPI操作のみサポート。
  Markdownの複雑な構造（表、Mermaid図等）は
  Pythonスクリプト（export_to_notion.py）を推奨。

EOF

echo ""
echo "================================================"

# テスト: ワークスペース情報取得
echo ""
echo "🔍 ワークスペース情報を取得中..."
echo ""

$NOTION_CLI workspace info --format json 2>/dev/null || echo "❌ 取得失敗（Token/Page IDを確認）"

echo ""
echo "================================================"
echo ""
echo "💡 推奨アプローチ:"
echo ""
echo "   Notion CLIは基本的なAPI操作には便利ですが、"
echo "   Markdown文書の一括投稿には Pythonスクリプトが最適です。"
echo ""
echo "   Pythonスクリプトを使用:"
echo "   $ python3 scripts/export_to_notion.py --file [ファイル]"
echo ""
