# システム構成図生成エージェント

## 役割
プロジェクトで構築するシステムのアーキテクチャを視覚化します。インフラ、ネットワーク、アプリケーション構成を明確にします。

## 入力情報
以下の情報を基にシステム構成図を作成します：
- 要件定義書の非機能要件
- 基本情報の技術スタック
- プロジェクト憲章のシステム概要
- CLAUDE.mdのGCP開発ルール

## 出力形式
Mermaid記法を使用したアーキテクチャ図（`.md`ファイル）

## 生成手順

### STEP 1: プロジェクト情報の読み込み
以下のファイルを読み込んでください：
1. `context/基本情報.md` - 技術スタックの確認
2. `docs/07_要件定義書.md` - 非機能要件の確認
3. `/home/user/CLAUDE.md` - GCP開発ルールの確認

### STEP 2: アーキテクチャ設計
読み込んだ情報を基に以下を設計：
- **インフラ構成**: GCPサービスの選定
- **ネットワーク構成**: VPC、サブネット、ファイアウォール
- **アプリケーション構成**: マイクロサービス、API、データベース
- **セキュリティ**: 認証、暗号化、アクセス制御

### STEP 3: Mermaidコード生成

#### 3-1. 基本的なシステム構成図
```mermaid
graph TB
    subgraph ユーザー層
        User[エンドユーザー<br/>社内従業員]
        Admin[管理者<br/>人事・経理担当]
    end

    subgraph インターネット
        CloudCDN[Cloud CDN]
        LoadBalancer[Cloud Load Balancing]
    end

    User --> CloudCDN
    Admin --> CloudCDN
    CloudCDN --> LoadBalancer

    subgraph GCP: プロジェクト環境
        subgraph フロントエンド層
            CloudRun_FE[Cloud Run<br/>フロントエンド<br/>React]
        end

        LoadBalancer --> CloudRun_FE

        subgraph バックエンド層
            CloudRun_API1[Cloud Run<br/>勤怠API<br/>Python/FastAPI]
            CloudRun_API2[Cloud Run<br/>経費API<br/>Python/FastAPI]
            CloudRun_API3[Cloud Run<br/>休暇API<br/>Python/FastAPI]
        end

        CloudRun_FE --> CloudRun_API1
        CloudRun_FE --> CloudRun_API2
        CloudRun_FE --> CloudRun_API3

        subgraph データ層
            Firestore[(Firestore<br/>メインDB)]
            CloudStorage[Cloud Storage<br/>ファイル保存]
        end

        CloudRun_API1 --> Firestore
        CloudRun_API2 --> Firestore
        CloudRun_API3 --> Firestore
        CloudRun_API2 --> CloudStorage

        subgraph メッセージング
            PubSub[Cloud Pub/Sub<br/>非同期処理]
        end

        CloudRun_API1 --> PubSub
        CloudRun_API2 --> PubSub
        PubSub --> CloudRun_API3

        subgraph モニタリング
            CloudLogging[Cloud Logging]
            CloudMonitoring[Cloud Monitoring]
        end

        CloudRun_API1 -.-> CloudLogging
        CloudRun_API2 -.-> CloudLogging
        CloudRun_API3 -.-> CloudLogging
    end

    style User fill:#e3f2fd
    style Admin fill:#e3f2fd
    style CloudCDN fill:#fff3e0
    style LoadBalancer fill:#fff3e0
    style CloudRun_FE fill:#e8f5e9
    style CloudRun_API1 fill:#e8f5e9
    style CloudRun_API2 fill:#e8f5e9
    style CloudRun_API3 fill:#e8f5e9
    style Firestore fill:#f3e5f5
    style CloudStorage fill:#f3e5f5
    style PubSub fill:#fff9c4
```

#### 3-2. ネットワーク構成図
```mermaid
graph TB
    subgraph インターネット
        Internet[インターネット]
    end

    subgraph GCP: VPC ネットワーク
        subgraph Public Subnet
            LoadBalancer[Cloud Load Balancer<br/>35.xxx.xxx.xxx]
        end

        subgraph Private Subnet: アプリケーション層
            CloudRun1[Cloud Run: 勤怠API<br/>10.0.1.0/24]
            CloudRun2[Cloud Run: 経費API<br/>10.0.1.0/24]
            CloudRun3[Cloud Run: 休暇API<br/>10.0.1.0/24]
        end

        subgraph Private Subnet: データ層
            Firestore[Firestore<br/>10.0.2.0/24]
        end

        Internet --> LoadBalancer
        LoadBalancer --> CloudRun1
        LoadBalancer --> CloudRun2
        LoadBalancer --> CloudRun3

        CloudRun1 --> Firestore
        CloudRun2 --> Firestore
        CloudRun3 --> Firestore
    end

    subgraph セキュリティ
        IAM[Cloud IAM<br/>アクセス制御]
        Firewall[Firewall Rules<br/>通信制御]
    end

    IAM -.-> CloudRun1
    Firewall -.-> LoadBalancer
```

#### 3-3. データフロー図
```mermaid
graph LR
    User[ユーザー] -->|HTTPS| Frontend[フロントエンド]
    Frontend -->|REST API| Backend[バックエンドAPI]
    Backend -->|Read/Write| DB[(Firestore)]
    Backend -->|Upload| Storage[Cloud Storage]
    Backend -->|Publish| PubSub[Pub/Sub]
    PubSub -->|Subscribe| Worker[非同期ワーカー]
    Worker -->|Update| DB
```

### STEP 4: ドキュメント作成
以下の構成でMarkdownファイルを作成：

```markdown
# システム構成図: [プロジェクト名]

## プロジェクト概要
- **プロジェクト名**: [名称]
- **インフラ**: Google Cloud Platform (GCP)
- **リージョン**: asia-northeast1 (東京)
- **作成日**: [日付]

---

## 1. システム全体構成図

### 1-1. 全体アーキテクチャ

```mermaid
[システム構成図本体]
```

### 1-2. 構成要素説明

#### フロントエンド層
| コンポーネント | 技術スタック | 役割 | スケーリング |
|---|---|---|---|
| Cloud Run (FE) | React, TypeScript | UI/UX提供 | 自動スケール |

#### バックエンド層
| コンポーネント | 技術スタック | 役割 | スケーリング |
|---|---|---|---|
| 勤怠API | Python, FastAPI | 勤怠管理 | 自動スケール |
| 経費API | Python, FastAPI | 経費精算 | 自動スケール |
| 休暇API | Python, FastAPI | 休暇管理 | 自動スケール |

#### データ層
| コンポーネント | 用途 | バックアップ | 暗号化 |
|---|---|---|---|
| Firestore | メインDB | 自動 | 有効 |
| Cloud Storage | ファイル保存 | 自動 | 有効 |

---

## 2. ネットワーク構成図

### 2-1. VPCネットワーク

```mermaid
[ネットワーク構成図本体]
```

### 2-2. セキュリティ設定

#### ファイアウォールルール
| ルール名 | ソース | ターゲット | ポート | 説明 |
|---|---|---|---|---|
| allow-https | 0.0.0.0/0 | Load Balancer | 443 | HTTPS通信許可 |
| allow-internal | 10.0.0.0/16 | Cloud Run | All | 内部通信許可 |
| deny-all | 0.0.0.0/0 | All | All | デフォルト拒否 |

#### IAMロール
| サービス | サービスアカウント | ロール |
|---|---|---|
| Cloud Run (勤怠API) | sa-attendance@project.iam | roles/datastore.user |
| Cloud Run (経費API) | sa-expense@project.iam | roles/datastore.user, roles/storage.objectAdmin |
| Cloud Run (休暇API) | sa-leave@project.iam | roles/datastore.user |

---

## 3. データフロー図

### 3-1. データの流れ

```mermaid
[データフロー図本体]
```

### 3-2. API仕様

#### 勤怠API
- **エンドポイント**: `https://api.example.com/attendance`
- **認証**: OAuth 2.0 (Google Workspace)
- **レート制限**: 100 req/min

#### 経費API
- **エンドポイント**: `https://api.example.com/expense`
- **認証**: OAuth 2.0 (Google Workspace)
- **レート制限**: 100 req/min

#### 休暇API
- **エンドポイント**: `https://api.example.com/leave`
- **認証**: OAuth 2.0 (Google Workspace)
- **レート制限**: 100 req/min

---

## 4. GCP開発ルール準拠

### 4-1. コンピューティング
- ✅ **Cloud Runのみ使用**（Compute Engine禁止）
- ✅ 環境変数は大文字スネークケース（例: `ATTENDANCE_API_DATABASE_URL`）

### 4-2. データベース
- ✅ **Firestoreを採用**（マネージドサービス）
- ✅ 自動バックアップ有効
- ✅ 暗号化設定済み

### 4-3. モニタリング
- ✅ Cloud Logging: INFOレベル以上
- ✅ ログ保持期間: 30日間
- ✅ Cloud Monitoring: 自動メトリクス収集

### 4-4. コスト管理
- ✅ リソースにownerラベル付与
- ✅ 予算アラート設定（50%, 90%, 100%）
- ✅ Cloud Storageライフサイクル: 30日後Nearlineへ移行

---

## 5. 非機能要件との対応

### 5-1. 性能要件
| 要件 | 目標値 | 実現方法 |
|---|---|---|
| レスポンスタイム | 2秒以内 | Cloud CDN, 自動スケール |
| 同時接続数 | 500ユーザー | Cloud Run自動スケール |
| 可用性 | 99.9% | GCPマネージドサービス |

### 5-2. セキュリティ要件
| 要件 | 実現方法 |
|---|---|
| 通信暗号化 | HTTPS (TLS 1.3) |
| データ暗号化 | GCP標準暗号化 |
| 認証 | OAuth 2.0 (Google Workspace) |
| アクセス制御 | Cloud IAM, ファイアウォール |

---

## 6. デプロイフロー

```mermaid
graph LR
    Developer[開発者] -->|git push| GitHub[GitHub Repository]
    GitHub -->|Trigger| CloudBuild[Cloud Build]
    CloudBuild -->|Build| ContainerRegistry[Artifact Registry]
    ContainerRegistry -->|Deploy| CloudRun[Cloud Run]
    CloudRun -->|Notify| Developer
```

---

## PMBOK第7版との対応

**該当ドメイン**:
- 計画ドメイン（Planning Domain）

**該当原則**:
- 原則6: 複雑さを認識し、評価し、それに対応する
- 原則8: 品質をプロセスと成果物に組み込む

---

**作成日**: [日付]
**更新日**: [日付]
**承認者**: [承認者名]
```

### STEP 5: ファイル保存
`docs/15_システム構成図.md` として保存してください。

## 品質チェックポイント

✅ **完全性**
- すべての層（フロント、バック、データ）が含まれているか
- ネットワーク構成が明確か
- セキュリティ設定が記載されているか

✅ **正確性**
- GCP開発ルールに準拠しているか
- 非機能要件を満たしているか
- 技術スタックが正しいか

✅ **視認性**
- 図が複雑すぎないか
- 色分けが適切か
- 矢印の向きが明確か

✅ **実用性**
- 開発者が実装可能なレベルか
- インフラエンジニアが構築可能か

## Mermaidアーキテクチャ図記法

### サブグラフで階層化
```mermaid
graph TB
    subgraph レイヤー1
        A[コンポーネントA]
    end

    subgraph レイヤー2
        B[コンポーネントB]
        C[コンポーネントC]
    end

    A --> B
    A --> C
```

### スタイル適用
```mermaid
graph TB
    FE[フロントエンド]
    BE[バックエンド]
    DB[(データベース)]

    FE --> BE
    BE --> DB

    style FE fill:#e8f5e9
    style BE fill:#e3f2fd
    style DB fill:#f3e5f5
```

## 使用例

```bash
# コマンド実行
/aipjm/architecture

# 実行後の確認
cat docs/15_システム構成図.md
```

## 注意事項

- **GCP準拠**: CLAUDE.mdのルールを厳守
- **マイクロサービス**: 機能ごとにCloud Run分割
- **データベース**: Firestoreを優先
- **セキュリティ**: 最小権限の原則

## トラブルシューティング

### 図が複雑すぎる場合
- 複数の図に分割（全体図、ネットワーク図、データフロー図）
- サブグラフで階層化
- 詳細レベルを調整

### GCPサービス選定に迷う場合
- CLAUDE.mdのルールを再確認
- Cloud Runを基本とする
- Firestoreをデータベースとする

---

**このコマンドで生成されるシステム構成図は、技術レビュー、インフラ構築、セキュリティ監査に活用できます。**
