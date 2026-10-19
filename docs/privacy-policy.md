# 隱私權政策（草稿，上架前需人工確認）
# Privacy Policy (DRAFT — requires human review before App Store / Google Play submission)

> 本檔案為上架文件草稿，依 2026-10-18 的 `brain-isle/brain-isle.html` 實際行為撰寫。
> 正式上架前，請家長／負責人逐條核對程式行為是否與下方描述一致，並填入最終的聯絡信箱與公司名稱（下方以 `[待填]` 標示）。
>
> This draft describes the current behavior of `brain-isle/brain-isle.html` as of 2026-10-18.
> Before submission, re-verify every line against the actual app, and fill in the final contact
> email and legal entity name where marked `[TBD]`.

---

## 繁體中文版

### 我們是誰
腦力小島（Brain Isle）是一個給 5～10 歲孩子玩的 3D 腦力遊戲網頁／App。開發者：研想科技（負責人：沈慶隆）。聯絡信箱：a65041230@gmail.com。

### 我們不收集孩子的個人資料
- 孩子在「孩子資料」裡只會輸入**暱稱**和**年齡層**（5–6 / 7–8 / 9–10 歲），不需要輸入真實姓名、生日、照片、就讀學校或任何可識別真實身分的資訊。
- 不會要求孩子輸入 Email、電話、地址。
- 不提供帳號登入、不做任何形式的孩子對孩子或孩子對外的聊天、留言、上傳照片功能。
- App 裡沒有給孩子使用的 AI 聊天功能（階段 1 完全不對孩子使用 AI）。

### 資料存在哪裡
- 所有遊戲資料（孩子暱稱、年齡層、星星、貝殼、每個遊戲的最佳紀錄、家長設定的 PIN、時間限制等）只存在**使用者自己裝置的瀏覽器儲存（localStorage）**裡。
- 這些資料**不會被上傳到任何伺機、雲端、資料庫或第三方服務**；開發者本身也看不到、拿不到這些資料。
- 清除瀏覽器資料、換裝置、換瀏覽器都會讓這些紀錄消失；App 不提供雲端備份或跨裝置同步（階段 1）。

### 我們不放第三方 SDK
- App 不嵌入任何第三方廣告 SDK、數據分析／追蹤工具（例如 Google Analytics、Facebook SDK）、Firebase 或其他後端服務。
- App 僅從下列公開 CDN 載入**靜態程式庫與字型**（不是資料收集服務）：three.js（3D 繪圖程式庫）、字型檔。原生 App 版本會把這些檔案改成內建在 App 裡，不再對外連線（見 `docs/packaging.md`）。
- 沒有 Cookie、沒有廣告追蹤像素、沒有第三方登入（不用 Google／Facebook／Apple 帳號登入）。

### 家長的角色
- 進入「家長專區」、修改設定、解鎖 Plus 預覽（測試用）都需要家長自設的 4 位數 PIN，孩子不會知道。
- 任何未來可能的購買行為、外部連結都只會出現在家長 PIN 之後；孩子畫面上完全看不到價格或購買按鈕。
- 家長可以在家長專區看到每位孩子的遊戲紀錄（星星、貝殼、各遊戲最佳表現），這些資料只存在自己的裝置上。

### 兒童線上隱私（COPPA／台灣兒少法規）自評
- 本 App 設計上**不主動收集**任何可識別孩子身分的個人資料（no PII），僅收集暱稱（孩子自訂、非真名）與年齡層區間。
- 不對孩子投放廣告、不做行為式追蹤、不做側寫（profiling）。
- 若未來加入雲端同步、帳號系統或真人客服，會在上架前重新檢視並更新本政策，並視需要加入家長同意（verifiable parental consent）流程。

### 政策更新
若本 App 的功能或資料處理方式有變動，會更新本頁並標註日期。目前版本日期：2026-10-18。

### 聯絡我們
若有任何隱私相關問題，請聯絡：a65041230@gmail.com

---

## English Version

### Who we are
Brain Isle is a 3D brain-training web/app game designed for children aged 5–10. Developer: 研想科技 (contact person: 沈慶隆; official English name TBD). Contact email: a65041230@gmail.com.

### We do not collect children's personal data
- The only information entered for a child profile is a **nickname** and an **age band** (5–6 / 7–8 / 9–10). No real name, birthdate, photo, school, or other identifying information is requested.
- We do not ask children for an email address, phone number, or home address.
- There is no account login, and no chat, messaging, or photo-upload feature of any kind, for children or between children and anyone else.
- There is no AI chat feature exposed to children (Phase 1 does not use AI for child-facing features at all).

### Where data is stored
- All gameplay data (child nickname, age band, stars, shells, per-game best scores, the parent-set PIN, time limits, etc.) is stored **only in the browser's local storage (localStorage) on the user's own device**.
- This data is **never uploaded** to any server, cloud, database, or third party; the developer cannot see or access it.
- Clearing browser data, or switching device or browser, will erase these records. There is no cloud backup or cross-device sync in Phase 1.

### No third-party SDKs
- The app does not embed any third-party advertising SDK, analytics/tracking tool (e.g. Google Analytics, Facebook SDK), Firebase, or other backend service.
- The app loads only **static libraries and fonts** from public CDNs (not data-collection services): three.js (a 3D rendering library) and web fonts. The native app build will bundle these files locally instead of loading them over the network (see `docs/packaging.md`).
- No cookies, no ad-tracking pixels, no third-party sign-in (no "Sign in with Google/Facebook/Apple").

### The parent's role
- Entering the "Parent Zone", changing settings, or unlocking the Plus preview (test-only, not a purchase) all require a 4-digit PIN the parent sets themselves; children are not told this PIN.
- Any future purchase flow or external link will only ever appear behind the parent PIN. Children never see prices or purchase buttons anywhere in the app.
- Parents can view each child's progress (stars, shells, per-game best scores) in the Parent Zone; this data stays on the parent's own device.

### Children's online privacy (COPPA / Taiwan youth-protection regulations) self-assessment
- The app is designed to **not actively collect** any personally identifiable information about children — only a self-chosen nickname and an age band.
- No ad targeting, no behavioral tracking, no profiling of children.
- If cloud sync, account systems, or live support are added later, this policy will be revisited before release, with verifiable parental consent flows added if required.

### Updates to this policy
Any change to the app's features or data handling will be reflected here with an updated date. Current version date: 2026-10-18.

### Contact us
For privacy questions, contact: a65041230@gmail.com
