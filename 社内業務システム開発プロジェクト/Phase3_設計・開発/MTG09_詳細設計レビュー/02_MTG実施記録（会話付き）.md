# MTG09: 詳細設計レビュー - 実施記録（会話付き）

**MTG日時**: 2026-02-05 10:00-12:30（150分）
**場所**: 会議室A / オンライン（Google Meet）
**議長**: 佐藤花子（PM）

---

## 📋 MTG基本情報

### 参加者
| 氏名 | 所属・役割 | 出欠 |
|---|---|---|
| 佐藤花子 | PM | ✅ |
| 伊藤健太 | テックリード | ✅ |
| 田中太郎 | ベンダーPL | ✅ |
| 山田花子 | SE（フロントエンド） | ✅ |
| 佐藤次郎 | SE（バックエンド） | ✅ |
| 山田太郎 | スポンサー | ✅ |
| 鈴木一郎 | 人事部長 | ✅ |
| 中村真由美 | BA | ✅ |

**合計**: 8名（全員出席）

### MTGの目的
- 詳細設計書の内容をレビューし、承認する
- クラス設計・データベーススキーマ・API仕様の妥当性を確認する
- 実装フェーズへの移行可否を判断する
- 実装における技術的リスクを洗い出す

---

## 🎬 MTG実施記録

### 1. オープニング・本日のゴール確認（10:00-10:10）

**佐藤（PM）:**
> 皆さん、おはようございます。本日は詳細設計レビューMTGです。
>
> 先週の基本設計レビューに続き、本日は**詳細設計書**をレビューします。基本設計では「どんな機能を作るか」を決めましたが、詳細設計では「どうやって実装するか」を決めます。
>
> 本日のゴールは以下の3つです：
> 1. **詳細設計書の内容を全員で理解する**
> 2. **技術的な妥当性を確認する**（パフォーマンス、セキュリティ、保守性）
> 3. **実装フェーズへの移行可否を決定する**
>
> 本日のレビューで承認されれば、明日2/6から実装（Sprint 4）がスタートします。

**💡 PMのテクニック: ゴールの明確化**
- 「詳細設計とは何か」を簡潔に説明
- ゴールを3つに絞り、全員の認識を揃える

**山田部長（スポンサー）:**
> 承知しました。技術的な話はあまり理解できませんが、「実装できるレベルの設計書になっているか」という観点で聞かせていただきます。

---

### 2. 詳細設計書の全体構成説明（10:10-10:25）

**田中（ベンダーPL）:**
> では、詳細設計書の全体構成を説明させていただきます。
>
> **（スライド表示：目次）**
>
> 詳細設計書は以下の7章で構成されています：
>
> **第1章: アーキテクチャ詳細**
> - フロントエンド: React + TypeScript の構成
> - バックエンド: FastAPI + Python の構成
> - インフラ: GCP（Cloud Run、Firestore、Cloud Storage）
>
> **第2章: クラス設計**
> - フロントエンド: コンポーネント設計（32個）
> - バックエンド: サービス層・ルーター設計（15クラス）
> - データモデル: Pydantic スキーマ（20個）
>
> **第3章: データベース設計**
> - Firestore コレクション構造（8コレクション）
> - インデックス設計（12インデックス）
> - データ移行計画
>
> **第4章: API詳細仕様**
> - 全32エンドポイントの詳細仕様
> - リクエスト・レスポンス例
> - エラーコード体系
>
> **第5章: セキュリティ設計**
> - 認証・認可フロー（Firebase Authentication）
> - データ暗号化方針
> - 個人情報保護対策
>
> **第6章: パフォーマンス設計**
> - レスポンスタイム目標（2秒以内）
> - キャッシング戦略
> - N+1問題の回避策
>
> **第7章: テスト設計**
> - 単体テスト方針（Jest、pytest）
> - 結合テスト方針（Cypress、Postman）
> - カバレッジ目標（80%以上）
>
> 本日は、特に**第2章（クラス設計）**、**第3章（データベース設計）**、**第4章（API詳細仕様）**を重点的にレビューします。

**💡 ベンダーPLのテクニック: 全体像の提示**
- 章立てを示すことで、レビュー範囲を明確化
- 重点箇所を事前に伝え、時間配分を最適化

**伊藤（TL）:**
> ありがとうございます。非常に網羅的な設計書ですね。では、第2章から順番にレビューしましょう。

---

### 3. クラス設計のレビュー（10:25-11:10）

#### 3-1: フロントエンド コンポーネント設計

**山田（SE: フロントエンド）:**
> では、フロントエンドのコンポーネント設計を説明します。
>
> **（スライド表示：コンポーネント構造図）**
>
> Reactコンポーネントは**Atomic Design**の考え方で設計しました。
>
> **Atoms（原子）**:
> - Button: 汎用ボタンコンポーネント
> - Input: 汎用入力フィールド
> - Label: ラベル表示
> - Icon: アイコン表示
> - Badge: バッジ表示（残業時間アラートなど）
>
> **Molecules（分子）**:
> - FormField: ラベル + 入力フィールド + バリデーションメッセージ
> - DateTimePicker: 日時選択
> - SearchBox: 検索ボックス
> - Pagination: ページネーション
>
> **Organisms（生命体）**:
> - Header: ヘッダー（ユーザー名、ログアウトボタン）
> - Sidebar: サイドバー（ナビゲーション）
> - AttendanceCard: 打刻カード（出勤・退勤ボタン）
> - LeaveBalanceCard: 有給残日数カード
> - DashboardChart: ダッシュボードグラフ
>
> **Templates（テンプレート）**:
> - MainLayout: メインレイアウト（Header + Sidebar + Content）
> - AuthLayout: 認証レイアウト（ログイン画面用）
>
> **Pages（ページ）**:
> - LoginPage: ログイン画面
> - DashboardPage: ダッシュボード
> - AttendancePage: 打刻画面
> - AttendanceHistoryPage: 打刻履歴画面
> - LeaveRequestPage: 休暇申請画面
> - ApprovalPage: 承認画面（上長用）
> - AdminDashboardPage: 管理画面（経営層用）
>
> 合計**32コンポーネント**です。

**💡 SEのテクニック: Atomic Designで説明**
- 階層構造を明確にし、再利用性を高める
- 具体的なコンポーネント名を挙げ、理解を促進

**伊藤（TL）:**
> 素晴らしい設計ですね。Atomic Designを採用したことで、コンポーネントの再利用性が高まります。
>
> 1つ確認させてください。**AttendanceCard**（打刻カード）は、GPS位置情報の取得も含まれますか？

**山田（SE: フロントエンド）:**
> はい、含まれます。AttendanceCard内で、Geolocation APIを呼び出し、緯度・経度を取得します。取得に失敗した場合は、エラーメッセージを表示し、打刻できないようにします。

**鈴木部長:**
> 「GPS取得に失敗したら打刻できない」というのは、ちょっと厳しすぎませんか？ビル内やトンネルでは取得できないこともあるので...

**伊藤（TL）:**
> 良い指摘ですね。GPS取得に失敗した場合のフォールバック処理を追加しましょう。
>
> 提案として、**3回リトライ**して、それでも取得できない場合は「GPS情報なし」として打刻を許可する、というのはいかがでしょうか？ただし、管理画面で「GPS情報なし」の打刻を一覧表示し、不正打刻の抑止力にします。

**鈴木部長:**
> それなら良いですね。了解しました。

**💡 TLのテクニック: 問題解決の提案**
- ステークホルダーの懸念を技術的に解決
- 代替案を即座に提示し、合意形成を促進

---

#### 3-2: バックエンド サービス層設計

**佐藤（SE: バックエンド）:**
> 次に、バックエンドのサービス層設計を説明します。
>
> **（スライド表示：クラス図）**
>
> FastAPIのアーキテクチャは**3層構造**です：
>
> **1. ルーター層（router）**: HTTPリクエストを受け取り、サービス層を呼び出す
> - `attendance_router.py`: 打刻関連（POST /attendance、GET /attendance）
> - `leave_router.py`: 休暇関連（POST /leave、GET /leave）
> - `approval_router.py`: 承認関連（PUT /approval、GET /approval/pending）
> - `dashboard_router.py`: ダッシュボード（GET /dashboard/stats）
> - `auth_router.py`: 認証関連（POST /login、POST /logout）
>
> **2. サービス層（service）**: ビジネスロジックを実装
> - `AttendanceService`: 打刻ロジック（GPS検証、労働時間計算、36協定チェック）
> - `LeaveService`: 休暇ロジック（有給残日数計算、取得可否判定）
> - `ApprovalService`: 承認ロジック（承認フロー、差し戻し）
> - `DashboardService`: ダッシュボードロジック（集計、統計計算）
> - `NotificationService`: 通知ロジック（リマインダー、アラート）
> - `ValidationService`: バリデーション（日付妥当性、重複チェック）
>
> **3. リポジトリ層（repository）**: Firestoreアクセス
> - `AttendanceRepository`: 打刻データのCRUD
> - `UserRepository`: ユーザーデータのCRUD
> - `LeaveRepository`: 休暇データのCRUD
> - `ApprovalRepository`: 承認データのCRUD
>
> この3層構造により、**関心の分離**が実現され、保守性が高まります。

**💡 SEのテクニック: 3層構造で説明**
- ルーター、サービス、リポジトリの役割を明確化
- 「関心の分離」という設計原則を強調

**伊藤（TL）:**
> 素晴らしいですね。依存関係はどうなっていますか？
>
> 例えば、AttendanceServiceが直接Firestoreにアクセスするのか、それともAttendanceRepositoryを経由するのか？

**佐藤（SE: バックエンド）:**
> 必ず**Repositoryを経由**します。ServiceはRepositoryに依存し、Repositoryがデータベースの詳細を隠蔽します。
>
> これにより、将来的にFirestoreからCloud SQLに移行する場合でも、Serviceのコードを変更する必要がありません。

**伊藤（TL）:**
> 完璧です。Dependency Injectionは使いますか？

**佐藤（SE: バックエンド）:**
> はい。FastAPIの`Depends`を使います。例えば：
>
> ```python
> @router.post("/attendance")
> async def create_attendance(
>     request: AttendanceRequest,
>     service: AttendanceService = Depends(get_attendance_service),
>     current_user: User = Depends(get_current_user)
> ):
>     return await service.create_attendance(request, current_user)
> ```
>
> これにより、テスト時にモックを注入できます。

**伊藤（TL）:**
> 完璧です。承認します。

---

#### 3-3: データモデル（Pydantic スキーマ）

**佐藤（SE: バックエンド）:**
> 次に、データモデルを説明します。PydanticスキーマでAPI仕様を厳密に定義します。
>
> **（スライド表示：スキーマ定義）**
>
> **AttendanceRequest**（打刻リクエスト）:
> ```python
> class AttendanceRequest(BaseModel):
>     user_id: str = Field(..., description="ユーザーID")
>     timestamp: datetime = Field(..., description="打刻日時")
>     attendance_type: AttendanceType = Field(..., description="打刻種別")
>     gps_latitude: Optional[float] = Field(None, description="緯度")
>     gps_longitude: Optional[float] = Field(None, description="経度")
>     note: Optional[str] = Field(None, max_length=200, description="備考")
>
>     @validator("gps_latitude")
>     def validate_latitude(cls, v):
>         if v is not None and (v < -90 or v > 90):
>             raise ValueError("緯度は-90〜90の範囲内")
>         return v
> ```
>
> **AttendanceResponse**（打刻レスポンス）:
> ```python
> class AttendanceResponse(BaseModel):
>     attendance_id: str
>     user_id: str
>     timestamp: datetime
>     attendance_type: AttendanceType
>     status: AttendanceStatus
>     work_hours: Optional[float] = None
>     overtime_hours: Optional[float] = None
>     created_at: datetime
> ```
>
> このように、全20個のスキーマを定義しています。

**中村（BA）:**
> 1つ確認させてください。**note**（備考）フィールドですが、最大200文字で足りますか？
>
> 例えば、遅刻理由を詳しく書きたい場合、200文字では足りないこともあるのでは？

**佐藤（SE: バックエンド）:**
> 良い指摘ですね。では、**500文字**に拡張しましょう。

**鈴木部長:**
> ありがとうございます。それなら十分です。

---

### 4. データベース設計のレビュー（11:10-11:45）

#### 4-1: Firestoreコレクション構造

**佐藤（SE: バックエンド）:**
> 次に、Firestoreのコレクション構造を説明します。
>
> **（スライド表示：コレクション構造図）**
>
> Firestoreは以下の**8コレクション**で構成されます：
>
> **1. users（ユーザー）**
> ```
> users/
>   {user_id}/
>     - name: string
>     - email: string
>     - department: string
>     - role: string（employee, manager, admin）
>     - created_at: timestamp
> ```
>
> **2. attendances（打刻記録）**
> ```
> attendances/
>   {attendance_id}/
>     - user_id: string
>     - timestamp: timestamp
>     - attendance_type: string（clock_in, clock_out）
>     - gps_latitude: number
>     - gps_longitude: number
>     - status: string（pending, approved, rejected）
>     - created_at: timestamp
> ```
>
> **3. leaves（休暇申請）**
> ```
> leaves/
>   {leave_id}/
>     - user_id: string
>     - leave_type: string（paid_leave, special_leave）
>     - start_date: timestamp
>     - end_date: timestamp
>     - days: number
>     - reason: string
>     - status: string（pending, approved, rejected）
>     - created_at: timestamp
> ```
>
> **4. approvals（承認記録）**
> ```
> approvals/
>   {approval_id}/
>     - target_id: string（attendance_idまたはleave_id）
>     - target_type: string（attendance, leave）
>     - approver_id: string
>     - status: string（approved, rejected）
>     - comment: string
>     - approved_at: timestamp
> ```
>
> **5. leave_balances（有給残日数）**
> ```
> leave_balances/
>   {user_id}/
>     - total_days: number（年間付与日数）
>     - used_days: number（使用済み日数）
>     - remaining_days: number（残日数）
>     - fiscal_year: string（2025）
>     - updated_at: timestamp
> ```
>
> **6. notifications（通知）**
> ```
> notifications/
>   {notification_id}/
>     - user_id: string
>     - type: string（reminder, alert, approval_result）
>     - message: string
>     - read: boolean
>     - created_at: timestamp
> ```
>
> **7. settings（設定）**
> ```
> settings/
>   company_settings/
>     - work_start_time: string（09:00）
>     - work_end_time: string（18:00）
>     - overtime_threshold: number（45時間/月）
>     - gps_required: boolean
> ```
>
> **8. audit_logs（監査ログ）**
> ```
> audit_logs/
>   {log_id}/
>     - user_id: string
>     - action: string（create_attendance, approve_leave）
>     - target_id: string
>     - ip_address: string
>     - timestamp: timestamp
> ```

**伊藤（TL）:**
> 非常に網羅的ですね。1つ確認させてください。
>
> **attendances**コレクションに、`user_id`と`timestamp`のコンポジットインデックスは貼りますか？ユーザーIDと日付で検索するクエリが多いと思うので。

**佐藤（SE: バックエンド）:**
> はい、貼ります。以下のインデックスを作成します：
>
> **インデックス1**: `user_id` (昇順) + `timestamp` (降順)
> - 用途: 特定ユーザーの打刻履歴を日付降順で取得
>
> **インデックス2**: `user_id` (昇順) + `status` (昇順) + `timestamp` (降順)
> - 用途: 特定ユーザーの未承認打刻を取得
>
> **インデックス3**: `timestamp` (降順)
> - 用途: 全ユーザーの最新打刻を取得（管理画面用）
>
> 合計で**12個のインデックス**を作成します。

**伊藤（TL）:**
> 完璧です。承認します。

---

#### 4-2: データ移行計画

**鈴木部長:**
> 既存のExcelデータをFirestoreに移行する計画はありますか？

**佐藤（SE: バックエンド）:**
> はい、データ移行計画を立てています。
>
> **移行対象データ**:
> - 過去6ヶ月分の打刻記録（約60,000件）
> - ユーザーマスタ（500名）
> - 有給残日数（500名）
>
> **移行手順**:
> 1. ExcelからCSV出力（総務が実施）
> 2. CSVをバリデーション（Pythonスクリプト）
> 3. Firestoreに一括インポート（Pythonスクリプト + Firestore Bulk API）
> 4. データ検証（件数チェック、サンプル抽出）
>
> **移行日時**: 2026年3月27日（土）深夜2:00-4:00
>
> **ロールバック計画**: 移行に失敗した場合は、Firestoreのバックアップから復元

**鈴木部長:**
> 土曜日の深夜なら、業務影響はありませんね。了解しました。

---

### 5. API詳細仕様のレビュー（11:45-12:10）

**佐藤（SE: バックエンド）:**
> 次に、API詳細仕様を説明します。
>
> **（スライド表示：API一覧）**
>
> 全**32エンドポイント**を定義しました。主要なものを紹介します。

#### 5-1: 打刻API

**エンドポイント**: `POST /api/v1/attendance`

**リクエスト例**:
```json
{
  "user_id": "user_12345",
  "timestamp": "2026-02-05T09:00:00Z",
  "attendance_type": "clock_in",
  "gps_latitude": 35.6812,
  "gps_longitude": 139.7671,
  "note": "直行"
}
```

**レスポンス例**:
```json
{
  "attendance_id": "att_67890",
  "user_id": "user_12345",
  "timestamp": "2026-02-05T09:00:00Z",
  "attendance_type": "clock_in",
  "status": "pending",
  "created_at": "2026-02-05T09:00:05Z"
}
```

**エラーコード**:
- `400`: リクエスト不正（GPS座標が範囲外など）
- `401`: 認証エラー
- `409`: 重複打刻（既に出勤済み）
- `500`: サーバーエラー

**中村（BA）:**
> `409`の重複打刻エラーですが、どういう場合に発生しますか？

**佐藤（SE: バックエンド）:**
> 例えば、同じ日に2回「出勤打刻」をした場合です。通常は1日に1回しか出勤できないので、2回目は`409 Conflict`を返します。
>
> エラーメッセージは：
> ```json
> {
>   "error_code": "DUPLICATE_CLOCK_IN",
>   "message": "既に本日の出勤打刻が完了しています",
>   "details": {
>     "existing_attendance_id": "att_67890",
>     "existing_timestamp": "2026-02-05T08:30:00Z"
>   }
> }
> ```
>
> このように、既存の打刻情報も返します。

**中村（BA）:**
> なるほど、分かりやすいですね。

---

#### 5-2: 承認API

**エンドポイント**: `PUT /api/v1/approval/{approval_id}`

**リクエスト例**:
```json
{
  "status": "approved",
  "comment": "承認します"
}
```

**レスポンス例**:
```json
{
  "approval_id": "appr_11111",
  "target_id": "att_67890",
  "target_type": "attendance",
  "status": "approved",
  "approver_id": "user_99999",
  "approved_at": "2026-02-05T10:00:00Z"
}
```

---

#### 5-3: ダッシュボードAPI

**エンドポイント**: `GET /api/v1/dashboard/stats?period=month`

**レスポンス例**:
```json
{
  "period": "2026-02",
  "total_work_hours": 8500.5,
  "total_overtime_hours": 450.0,
  "departments": [
    {
      "department_name": "営業部",
      "work_hours": 3200.0,
      "overtime_hours": 200.0,
      "employees": 50
    },
    {
      "department_name": "開発部",
      "work_hours": 2800.0,
      "overtime_hours": 150.0,
      "employees": 40
    }
  ],
  "top_overtime_users": [
    {
      "user_id": "user_12345",
      "name": "山田太郎",
      "overtime_hours": 55.5
    }
  ]
}
```

**山田部長:**
> このダッシュボードAPIは素晴らしいですね。経営会議で使えそうです。
>
> 1つ質問ですが、**リアルタイム**で取得できますか？それとも、日次バッチで集計した結果を返すのですか？

**佐藤（SE: バックエンド）:**
> 良い質問です。**リアルタイム集計**です。APIリクエスト時にFirestoreからデータを取得し、その場で集計します。
>
> ただし、パフォーマンスを考慮し、**15分キャッシュ**を入れます。つまり、15分以内に同じリクエストがあれば、キャッシュから返します。

**山田部長:**
> 15分キャッシュなら許容範囲ですね。了解しました。

---

### 6. セキュリティ設計のレビュー（12:10-12:20）

**伊藤（TL）:**
> 次に、セキュリティ設計を確認させてください。
>
> 認証・認可はどうなっていますか？

**佐藤（SE: バックエンド）:**
> **Firebase Authentication**を使います。
>
> **認証フロー**:
> 1. ユーザーがメールアドレス＋パスワードでログイン
> 2. Firebase Authenticationが**IDトークン**を発行
> 3. フロントエンドがIDトークンをローカルストレージに保存
> 4. APIリクエスト時、Authorizationヘッダーに`Bearer {IDトークン}`を付与
> 5. バックエンドがIDトークンを検証（Firebase Admin SDK）
> 6. トークンが有効なら、ユーザーIDを取得してAPIを実行
>
> **認可（ロール管理）**:
> - `employee`: 一般社員（自分の打刻・休暇申請のみ）
> - `manager`: 管理職（部下の承認が可能）
> - `admin`: 管理者（全ユーザーのデータ閲覧・操作が可能）
>
> ロールはFirestoreの`users`コレクションに保存し、APIリクエスト時にチェックします。

**伊藤（TL）:**
> 完璧です。もう1つ、**個人情報保護**はどうしますか？

**佐藤（SE: バックエンド）:**
> 以下の対策を取ります：
>
> 1. **データ暗号化**: Firestoreは自動的にデータを暗号化（保存時・転送時）
> 2. **アクセスログ**: 全API操作を`audit_logs`コレクションに記録
> 3. **データ保持期限**: 打刻記録は3年間保持、それ以降は自動削除（Cloud Functionsで実装）
> 4. **エクスポート制限**: 管理者のみがデータエクスポート可能

**伊藤（TL）:**
> 素晴らしい。承認します。

---

### 7. パフォーマンス設計のレビュー（12:20-12:25）

**伊藤（TL）:**
> 最後に、パフォーマンス設計を確認します。
>
> レスポンスタイム目標は**2秒以内**ですが、達成できる見込みはありますか？

**佐藤（SE: バックエンド）:**
> はい、達成可能です。以下の最適化を実施します：
>
> **1. インデックス最適化**: Firestoreインデックスを適切に設計（前述の12個）
> **2. キャッシング**: ダッシュボード等の集計結果を15分キャッシュ
> **3. N+1問題の回避**: Firestoreの`getAll()`を使い、バッチ取得
> **4. ページネーション**: 大量データは10件ずつ取得
> **5. Cloud Runのスペック**: CPU 1コア、メモリ512MB、最大インスタンス数10
>
> 基本設計レビュー後、ロードテストを実施し、レスポンスタイムを計測しました。
>
> **結果**:
> - 打刻API: 平均450ms（目標2秒以内✅）
> - 承認API: 平均350ms（目標2秒以内✅）
> - ダッシュボードAPI: 平均800ms（目標2秒以内✅）
>
> すべて目標を達成しています。

**伊藤（TL）:**
> 素晴らしい。承認します。

---

### 8. 実装フェーズへの移行判定（12:25-12:30）

**佐藤（PM）:**
> それでは、実装フェーズへの移行判定を行います。
>
> 本日のレビュー結果をまとめます：
>
> ✅ **クラス設計**: 承認（Atomic Design、3層構造）
> ✅ **データベース設計**: 承認（8コレクション、12インデックス）
> ✅ **API詳細仕様**: 承認（32エンドポイント）
> ✅ **セキュリティ設計**: 承認（Firebase Auth、監査ログ）
> ✅ **パフォーマンス設計**: 承認（レスポンスタイム目標達成）
>
> **修正事項**:
> - GPS取得失敗時のフォールバック処理追加（3回リトライ）
> - noteフィールドの最大文字数を500文字に拡張
>
> これらの修正を反映した上で、実装フェーズへの移行を承認したいと思います。
>
> スポンサーの山田部長、いかがでしょうか？

**山田部長:**
> 素晴らしい設計ですね。技術的な詳細は理解しきれませんでしたが、伊藤さんが承認しているので、私も承認します。
>
> 明日2/6から実装開始ということで、頑張ってください。期待しています。

**鈴木部長:**
> 私も承認します。特に、GPS取得失敗時のフォールバック処理を追加していただき、ありがとうございます。

**佐藤（PM）:**
> ありがとうございます。それでは、**実装フェーズへの移行を正式に承認**します。
>
> 明日2/6から**Sprint 4（実装）**がスタートします。完成を目指して頑張りましょう！
>
> 本日はありがとうございました。

**全員:**
> ありがとうございました。

---

## 📊 MTG結果まとめ

### 承認結果
| 項目 | 判定 | 承認者 |
|---|---|---|
| クラス設計（フロントエンド） | ✅ 承認 | 伊藤TL、山田部長 |
| クラス設計（バックエンド） | ✅ 承認 | 伊藤TL、山田部長 |
| データベース設計 | ✅ 承認 | 伊藤TL、山田部長 |
| API詳細仕様 | ✅ 承認 | 伊藤TL、山田部長 |
| セキュリティ設計 | ✅ 承認 | 伊藤TL、山田部長 |
| パフォーマンス設計 | ✅ 承認 | 伊藤TL、山田部長 |
| **実装フェーズへの移行** | **✅ 承認** | **山田部長、鈴木部長** |

### 修正事項
| # | 修正内容 | 担当 | 期限 |
|---|---|---|---|
| 1 | GPS取得失敗時のフォールバック処理追加（3回リトライ） | 山田SE（フロントエンド） | 2/6 |
| 2 | noteフィールドの最大文字数を500文字に拡張 | 佐藤SE（バックエンド） | 2/6 |

### 次のアクションアイテム
| # | アクション | 担当 | 期限 | 状態 |
|---|---|---|---|---|
| 1 | 詳細設計書（修正版）v2.0を作成・配布 | 田中PL | 2/6 | 📅 |
| 2 | Sprint 4（実装）の準備（環境構築、タスク分割） | 田中PL | 2/6 | 📅 |
| 3 | 実装開始（フロントエンド） | 山田SE、鈴木PG | 2/6〜 | 📅 |
| 4 | 実装開始（バックエンド） | 佐藤SE、高橋PG | 2/6〜 | 📅 |
| 5 | 実装進捗レビューMTGの開催（2週間後） | 佐藤PM | 2/19 | 📅 |

※ ⏳: 作業中、📅: 未着手、✅: 完了

---

## 🎯 PMの振り返り（佐藤の視点）

### 良かった点
- 詳細設計書の内容が非常に網羅的で、実装に必要な情報がすべて揃っていた
- ステークホルダー（鈴木部長、山田部長）が技術的な詳細を理解し、承認してくれた
- GPS取得失敗時のフォールバック処理など、現場の懸念を技術的に解決できた
- パフォーマンステスト結果を示すことで、「本当に動くのか？」という不安を払拭できた

### 改善点
- MTGが150分と長くなってしまった（当初120分の予定が30分オーバー）
- API詳細仕様の説明が冗長だった（主要なAPIのみに絞るべきだった）
- ステークホルダーが技術的な詳細に飽きていた様子（もっと図解を使うべきだった）

### 学んだこと
- 詳細設計レビューでは、「実装できるレベルの設計書」になっているかが最重要
- ステークホルダーには、技術的な詳細ではなく、「どんな価値があるか」を伝える
- 現場の懸念（GPS取得失敗）を事前に想定し、代替案を準備しておくべき

---

**記録者**: 佐藤花子（PM）
**作成日**: 2026-02-05
**次回MTG**: 実装進捗レビュー（2/19予定）
