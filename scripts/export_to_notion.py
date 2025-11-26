#!/usr/bin/env python3
"""
Markdown文書をNotionに自動投稿するスクリプト

使い方:
    python export_to_notion.py --token YOUR_NOTION_TOKEN --page-id YOUR_PAGE_ID --file 12_ガントチャート.md

前提条件:
    pip install notion-client markdown
"""

import argparse
import os
import re
from pathlib import Path
from typing import List, Dict, Any

try:
    from notion_client import Client
    NOTION_AVAILABLE = True
except ImportError:
    NOTION_AVAILABLE = False
    print("警告: notion-clientがインストールされていません")
    print("インストール: pip install notion-client")


def extract_mermaid_blocks(markdown_content: str) -> List[Dict[str, Any]]:
    """
    MarkdownコンテンツからMermaidブロックを抽出

    Returns:
        List of dicts with 'type': 'mermaid', 'code': '...'
    """
    mermaid_pattern = r'```mermaid\n(.*?)\n```'
    matches = re.findall(mermaid_pattern, markdown_content, re.DOTALL)

    results = []
    for match in matches:
        results.append({
            'type': 'mermaid',
            'code': match.strip()
        })

    return results


def markdown_to_notion_blocks(markdown_content: str) -> List[Dict[str, Any]]:
    """
    Markdownコンテンツをnotion blocksに変換

    Note:
        Mermaid図は手動で画像化が必要（Notion APIはMermaid非対応）
        代わりにCalloutブロックで「Mermaid図はこちら: mermaid.live」と案内
    """

    blocks = []
    lines = markdown_content.split('\n')

    i = 0
    in_code_block = False
    code_content = []
    code_language = None
    in_mermaid = False
    mermaid_content = []

    while i < len(lines):
        line = lines[i]

        # Mermaidブロック処理
        if line.strip().startswith('```mermaid'):
            in_mermaid = True
            mermaid_content = []
            i += 1
            continue

        if in_mermaid:
            if line.strip() == '```':
                # Mermaidブロック終了
                in_mermaid = False

                # Calloutブロックで案内
                blocks.append({
                    "object": "block",
                    "type": "callout",
                    "callout": {
                        "rich_text": [{
                            "type": "text",
                            "text": {
                                "content": "📊 Mermaid図: 以下のコードをhttps://mermaid.live/で表示できます\n\n" + '\n'.join(mermaid_content)
                            }
                        }],
                        "icon": {"emoji": "📊"},
                        "color": "blue_background"
                    }
                })
                mermaid_content = []
                i += 1
                continue
            else:
                mermaid_content.append(line)
                i += 1
                continue

        # コードブロック処理
        if line.strip().startswith('```') and not in_code_block:
            in_code_block = True
            code_language = line.strip()[3:].strip() or 'plain text'
            code_content = []
            i += 1
            continue

        if in_code_block:
            if line.strip() == '```':
                in_code_block = False
                blocks.append({
                    "object": "block",
                    "type": "code",
                    "code": {
                        "rich_text": [{
                            "type": "text",
                            "text": {"content": '\n'.join(code_content)}
                        }],
                        "language": code_language
                    }
                })
                code_content = []
                i += 1
                continue
            else:
                code_content.append(line)
                i += 1
                continue

        # 見出し処理
        if line.startswith('#'):
            level = len(line) - len(line.lstrip('#'))
            text = line.lstrip('#').strip()

            if level == 1:
                heading_type = "heading_1"
            elif level == 2:
                heading_type = "heading_2"
            else:
                heading_type = "heading_3"

            if text:
                blocks.append({
                    "object": "block",
                    "type": heading_type,
                    heading_type: {
                        "rich_text": [{
                            "type": "text",
                            "text": {"content": text}
                        }]
                    }
                })

        # 箇条書き処理
        elif line.strip().startswith('- ') or line.strip().startswith('* '):
            text = line.strip()[2:].strip()
            if text:
                blocks.append({
                    "object": "block",
                    "type": "bulleted_list_item",
                    "bulleted_list_item": {
                        "rich_text": [{
                            "type": "text",
                            "text": {"content": text}
                        }]
                    }
                })

        # 番号付きリスト処理
        elif re.match(r'^\d+\.\s', line.strip()):
            text = re.sub(r'^\d+\.\s', '', line.strip())
            if text:
                blocks.append({
                    "object": "block",
                    "type": "numbered_list_item",
                    "numbered_list_item": {
                        "rich_text": [{
                            "type": "text",
                            "text": {"content": text}
                        }]
                    }
                })

        # 水平線処理
        elif line.strip() in ['---', '***', '___']:
            blocks.append({
                "object": "block",
                "type": "divider",
                "divider": {}
            })

        # 通常のテキスト
        elif line.strip():
            # 表の処理（簡易版）
            if '|' in line:
                # 表はコードブロックとして扱う（Notion APIの制約）
                blocks.append({
                    "object": "block",
                    "type": "paragraph",
                    "paragraph": {
                        "rich_text": [{
                            "type": "text",
                            "text": {"content": line.strip()}
                        }]
                    }
                })
            else:
                blocks.append({
                    "object": "block",
                    "type": "paragraph",
                    "paragraph": {
                        "rich_text": [{
                            "type": "text",
                            "text": {"content": line.strip()}
                        }]
                    }
                })

        i += 1

    return blocks


def upload_to_notion(notion_token: str, page_id: str, markdown_file: Path):
    """
    MarkdownファイルをNotionページに投稿

    Args:
        notion_token: Notion Integration Token
        page_id: 投稿先のNotion Page ID
        markdown_file: Markdownファイルパス
    """

    if not NOTION_AVAILABLE:
        print("エラー: notion-clientがインストールされていません")
        print("インストール: pip install notion-client")
        return

    # Notion Client初期化
    notion = Client(auth=notion_token)

    # Markdownファイル読み込み
    with open(markdown_file, 'r', encoding='utf-8') as f:
        markdown_content = f.read()

    # ファイル名からタイトル抽出
    title = markdown_file.stem

    print(f"📄 ファイル読み込み: {markdown_file.name}")

    # Markdownをnotion blocksに変換
    print("🔄 Notion形式に変換中...")
    blocks = markdown_to_notion_blocks(markdown_content)

    # Notionに投稿
    print(f"🚀 Notionに投稿中... (Page ID: {page_id})")

    try:
        # 子ページを作成
        new_page = notion.pages.create(
            parent={"page_id": page_id},
            properties={
                "title": [
                    {
                        "text": {
                            "content": title
                        }
                    }
                ]
            },
            children=blocks[:100]  # Notion API制限: 一度に100ブロックまで
        )

        print(f"✅ 投稿完了!")
        print(f"📝 Notionページ: {new_page['url']}")

        # 100ブロック以上ある場合は追加投稿
        if len(blocks) > 100:
            remaining_blocks = blocks[100:]
            batch_size = 100

            for i in range(0, len(remaining_blocks), batch_size):
                batch = remaining_blocks[i:i+batch_size]
                notion.blocks.children.append(
                    block_id=new_page['id'],
                    children=batch
                )
                print(f"📝 追加ブロック投稿: {i+len(batch)}/{len(remaining_blocks)}")

        print("\n💡 Mermaid図について:")
        print("   Notion APIはMermaid図を直接表示できません。")
        print("   以下の手順で画像化してください:")
        print("   1. https://mermaid.live/ を開く")
        print("   2. Calloutブロックのコードをコピー&ペースト")
        print("   3. PNG画像でダウンロード")
        print("   4. Notionページに画像として挿入")

    except Exception as e:
        print(f"❌ エラー: {e}")


def main():
    parser = argparse.ArgumentParser(
        description='Markdown文書をNotionに自動投稿',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用例:
  # 単一ファイルを投稿
  python export_to_notion.py --token secret_xxx --page-id abc123 --file docs/12_ガントチャート.md

  # 複数ファイルを一括投稿
  python export_to_notion.py --token secret_xxx --page-id abc123 --dir docs/ --pattern "1[2-8]_*.md"

環境変数での設定も可能:
  export NOTION_TOKEN="secret_xxx"
  export NOTION_PAGE_ID="abc123"
  python export_to_notion.py --file docs/12_ガントチャート.md
        """
    )

    parser.add_argument('--token',
                        default=os.getenv('NOTION_TOKEN'),
                        help='Notion Integration Token (または環境変数 NOTION_TOKEN)')
    parser.add_argument('--page-id',
                        default=os.getenv('NOTION_PAGE_ID'),
                        help='投稿先のNotion Page ID (または環境変数 NOTION_PAGE_ID)')
    parser.add_argument('--file',
                        type=Path,
                        help='投稿するMarkdownファイル')
    parser.add_argument('--dir',
                        type=Path,
                        help='投稿するMarkdownファイルのディレクトリ')
    parser.add_argument('--pattern',
                        default='*.md',
                        help='ファイルパターン（--dir使用時）')

    args = parser.parse_args()

    # 引数チェック
    if not args.token:
        print("❌ エラー: Notion Tokenが指定されていません")
        print("   --token オプションまたは環境変数 NOTION_TOKEN を設定してください")
        parser.print_help()
        return

    if not args.page_id:
        print("❌ エラー: Notion Page IDが指定されていません")
        print("   --page-id オプションまたは環境変数 NOTION_PAGE_ID を設定してください")
        parser.print_help()
        return

    if not args.file and not args.dir:
        print("❌ エラー: --file または --dir を指定してください")
        parser.print_help()
        return

    # 単一ファイル処理
    if args.file:
        if not args.file.exists():
            print(f"❌ エラー: ファイルが見つかりません: {args.file}")
            return

        upload_to_notion(args.token, args.page_id, args.file)

    # ディレクトリ処理
    elif args.dir:
        if not args.dir.exists():
            print(f"❌ エラー: ディレクトリが見つかりません: {args.dir}")
            return

        import fnmatch
        files = sorted([f for f in args.dir.glob('*.md') if fnmatch.fnmatch(f.name, args.pattern)])

        if not files:
            print(f"❌ エラー: パターンに一致するファイルが見つかりません: {args.pattern}")
            return

        print(f"📁 {len(files)}個のファイルを投稿します")

        for i, file in enumerate(files, 1):
            print(f"\n--- [{i}/{len(files)}] {file.name} ---")
            upload_to_notion(args.token, args.page_id, file)


if __name__ == '__main__':
    main()
