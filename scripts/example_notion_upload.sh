#!/bin/bash
# Notion自動投稿のサンプルスクリプト

set -e

echo "================================================"
echo "  Notion自動投稿スクリプト"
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
echo "   NOTION_TOKEN: ${NOTION_TOKEN:0:20}..."
echo "   NOTION_PAGE_ID: $NOTION_PAGE_ID"
echo ""

# Python環境チェック
if ! command -v python3 &> /dev/null; then
    echo "❌ エラー: python3がインストールされていません"
    exit 1
fi

# notion-clientチェック
if ! python3 -c "import notion_client" 2>/dev/null; then
    echo "⚠️  警告: notion-clientがインストールされていません"
    echo "   インストール中..."
    pip install notion-client
    echo "✅ インストール完了"
    echo ""
fi

# スクリプトディレクトリに移動
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

cd "$PROJECT_ROOT"

echo "📁 作業ディレクトリ: $PWD"
echo ""

# メニュー表示
echo "投稿モードを選択してください:"
echo ""
echo "  1. 単一ファイル投稿（テスト用）"
echo "  2. 視覚資料7つを一括投稿"
echo "  3. すべてのPM文書を一括投稿（18ファイル）"
echo "  4. カスタムパターンで投稿"
echo ""
read -p "選択 (1-4): " choice

case $choice in
    1)
        echo ""
        echo "📄 単一ファイル投稿モード"
        echo ""

        # ファイル一覧表示
        echo "利用可能なファイル:"
        ls -1 社内業務システム開発プロジェクト/docs/*.md | nl
        echo ""

        read -p "投稿するファイル番号を入力: " file_num

        file=$(ls -1 社内業務システム開発プロジェクト/docs/*.md | sed -n "${file_num}p")

        if [ -z "$file" ]; then
            echo "❌ エラー: 無効な番号です"
            exit 1
        fi

        echo ""
        echo "🚀 投稿開始: $file"
        echo ""

        python3 scripts/export_to_notion.py --file "$file"
        ;;

    2)
        echo ""
        echo "📊 視覚資料7つを一括投稿"
        echo ""
        echo "投稿するファイル:"
        ls -1 社内業務システム開発プロジェクト/docs/1[2-8]_*.md
        echo ""

        read -p "投稿を開始しますか？ (y/n): " confirm

        if [ "$confirm" != "y" ]; then
            echo "キャンセルしました"
            exit 0
        fi

        echo ""
        echo "🚀 投稿開始..."
        echo ""

        python3 scripts/export_to_notion.py \
            --dir 社内業務システム開発プロジェクト/docs/ \
            --pattern "1[2-8]_*.md"
        ;;

    3)
        echo ""
        echo "📚 すべてのPM文書を一括投稿（18ファイル）"
        echo ""
        echo "投稿するファイル:"
        ls -1 社内業務システム開発プロジェクト/docs/*.md | grep -v "キックオフ"
        echo ""

        read -p "投稿を開始しますか？ (y/n): " confirm

        if [ "$confirm" != "y" ]; then
            echo "キャンセルしました"
            exit 0
        fi

        echo ""
        echo "🚀 投稿開始..."
        echo ""

        python3 scripts/export_to_notion.py \
            --dir 社内業務システム開発プロジェクト/docs/ \
            --pattern "[0-9]*.md"
        ;;

    4)
        echo ""
        echo "🎨 カスタムパターン投稿"
        echo ""

        read -p "ディレクトリパス: " dir_path
        read -p "ファイルパターン (例: *.md): " pattern

        echo ""
        echo "投稿するファイル:"
        ls -1 "$dir_path"/$pattern 2>/dev/null || echo "❌ ファイルが見つかりません"
        echo ""

        read -p "投稿を開始しますか？ (y/n): " confirm

        if [ "$confirm" != "y" ]; then
            echo "キャンセルしました"
            exit 0
        fi

        echo ""
        echo "🚀 投稿開始..."
        echo ""

        python3 scripts/export_to_notion.py \
            --dir "$dir_path" \
            --pattern "$pattern"
        ;;

    *)
        echo "❌ エラー: 無効な選択です"
        exit 1
        ;;
esac

echo ""
echo "================================================"
echo "  投稿完了！"
echo "================================================"
echo ""
echo "💡 次のステップ:"
echo "   1. Notionページを開く"
echo "   2. Mermaid図をhttps://mermaid.live/で画像化"
echo "   3. 表を整形（必要に応じて）"
echo "   4. 顧客にNotionページを共有"
echo ""
