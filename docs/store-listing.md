# 上架文案草稿（草稿，上架前需人工確認）
# Store Listing Draft (DRAFT — requires human review before submission)

> 以下內容依 2026-10-18 的實際遊戲內容（7 款遊戲，`GAMES` 表）撰寫。正式送審前請：
> 1. 用真實裝置截圖取代「截圖待補」。
> 2. 確認分級問卷答案與當時 App Store／Google Play 的實際問卷選項一致（問卷內容會隨時間調整）。
> 3. 標 `[待填]` 的地方填入正式資訊（公司／開發者名稱、支援網址、信箱）。
> 4. 此時 Plus 尚未開放購買（見 `brain-isle/brain-isle.html` 第 511 行附近：「Plus 目前還沒有開放購買」），上架時若 Plus 仍未開放，說明文字與分級問卷都不要提到「App 內購買」，等真的開放購買時再更新本文件與問卷答案。

---

## App 名稱
- 繁體中文：腦力小島
- English: Brain Isle

## 副標題 / Subtitle（App Store 限 30 字）
- 繁中：陪孩子玩出 6 種思考力
- English: Brain games for kids, with parents in mind

## 簡短說明（Google Play「簡短說明」，限 80 字）
- 繁中：給 5～10 歲孩子的 3D 腦力遊戲小島，陪玩一句話、家長可控時間與內容。
- English: A 3D brain-game island for kids 5–10, with parent-guided play and time controls.

## 完整說明（草稿）

### 繁體中文
腦力小島是一座 3D 小島，每個地點是一款專門為 5～10 歲孩子設計的腦力遊戲：

- 🐾 記憶小島：工作記憶、聽覺記憶（免費）
- 🏭 規律工廠：找規律、認知彈性（免費）
- 🚦 紅綠燈小貓：專注力（看清楚再按，免費）
- 🔦 影子偵探：換角度思考、空間推理（免費）
- ⚓ 程式船長：運算思維，排指令讓小船開到燈塔（第 1 階段免費）
- 🧊 方塊建築師：照圖堆方塊，練空間推理（第 1 階段免費）
- ⚖️ 天平小島：練數感與比較（第 1 階段免費）

專為家長設計：
- 家長導覽一次把 6 種能力、怎麼陪玩、時間設定說清楚
- 家長自設 4 位數 PIN，購買、設定、外部連結都在 PIN 之後
- 每日時間上限、睡覺時間鎖、15 分鐘休息提醒
- 每個遊戲都有家長卡：孩子在練什麼、怎麼陪玩的一句話、證據程度標示
- 可切換多位孩子，各自獨立進度
- 不收集孩子個資（只有暱稱與年齡層，存在裝置本機）、無廣告、無第三方數據追蹤、對孩子不顯示任何價格

### English
Brain Isle is a 3D island where every location is a brain-training game designed for children aged 5–10:

- 🐾 Memory Isle — working memory & auditory memory (Free)
- 🏭 Pattern Factory — pattern-finding & cognitive flexibility (Free)
- 🚦 Traffic-Light Kitten — inhibitory control / focus (Free)
- 🔦 Shadow Detective — perspective-taking & spatial reasoning (Free)
- ⚓ Code Captain — computational thinking, sequence commands to sail a boat (Stage 1 free)
- 🧊 Block Builder — build 3D shapes from reference views, spatial reasoning (Stage 1 free)
- ⚖️ Balance Isle — number sense & comparison (Stage 1 free)

Built with parents in mind:
- A one-time onboarding walks through the 6 skills, how to play alongside your child, and time settings
- A parent-set 4-digit PIN gates purchases, settings, and any external link
- Daily time limit, bedtime lock, and a gentle 15-minute break reminder
- A parent card for every game: what skill it builds, one line on how to play together, and an evidence label
- Supports multiple children with independent progress
- No collection of children's personal data (only a nickname and age band, stored locally on-device), no ads, no third-party tracking, and no prices ever shown to children

## 關鍵字（Keywords，App Store 用逗號分隔，限 100 字元）
- 繁中：兒童遊戲,益智遊戲,腦力訓練,專注力,工作記憶,邏輯思考,親子遊戲,幼兒教育,STEM,空間推理
- English: kids games, brain training, educational games, memory game, logic puzzle, focus, STEM for kids, family game, spatial reasoning, parent control

## 分類（Category）
- App Store：教育（Education）／主分類；次分類可選「遊戲－教育」
- Google Play：教育 Education

## 分級問卷方向（草稿，實際填寫以當下官方問卷為準）
- 暴力內容：無
- 恐怖／驚悚內容：無
- 性內容：無
- 髒話：無
- 賭博模擬：無（貝殼為遊戲內非貨幣獎勵，不可用真錢購買，不可兌換、不可提現）
- 使用者產生內容／社交功能／聊天：無（App 內沒有任何孩子對外或對其他使用者的互動功能）
- 是否含 App 內購買：目前版本**否**（Plus 尚未開放購買；若上架時已開放，需改答「是」並補 `subscription-terms.md` 連結）
- 是否收集個人資料：僅裝置本機 localStorage 儲存暱稱與年齡層，**不上傳、不傳輸**；依問卷實際選項判斷是否需要揭露（傾向選「不收集」或「僅本機儲存，不傳輸」等最接近的選項）
- 第三方廣告／追蹤 SDK：無

## Apple「Kids Category」自評（草稿）
- 本 App 面向兒童，若送審時選擇 Kids Category：
  - 不得含第三方廣告或分析 SDK ✅ 符合（目前沒有任何第三方 SDK）
  - 不得含可讓孩子離開 App 的外部連結（除非在家長門檻後）✅ 符合（所有外部連結都在家長 PIN 之後；目前版本其實也沒有對外的外部連結）
  - App 內購買需要明確揭露，且不可對孩子顯示價格或誘導購買 ✅ 符合（Plus 目前未開放購買，之後開放時購買只出現在家長 PIN 之後，孩子畫面上不顯示價格）
  - 需要在 App Store Connect 填寫「兒童類別年齡分組」（5 歲以下／6–8 歲／9–11 歲）：本 App 對應 5–10 歲，建議勾選 6–8 與 9–11 兩組，並在描述中說明年齡層可依孩子調整難度
- `[待填]`：正式送審時需在 App Store Connect 後台實際勾選分類與年齡分組，此處僅為文字自評，不是官方送審表單。

## Google Play「Families」政策自評（草稿）
- 目標年齡群組：是否標示為「主要面向兒童」或「混合受眾」：建議選**混合受眾（Designed for Families 的家長共用模式）**，因為設計上家長也會操作家長專區，介面語言與法律文字也是給家長看的。
- 廣告：無第三方廣告 SDK ✅ 符合 Families 政策（不投放廣告）
- 資料安全表單（Data safety section）：
  - 收集的資料類型：僅「使用者自訂識別碼」等級的暱稱（不是真實姓名），且**不離開裝置**（purely local storage，不透過網路傳送）
  - 是否與第三方分享資料：否
  - 是否加密傳輸：不適用（資料不傳輸）
  - 使用者可否要求刪除資料：可直接在 App 內清除孩子資料，或清除瀏覽器資料／解除安裝 App
- `[待填]`：正式送審時需在 Google Play Console 的「資料安全」問卷逐題填寫，此處僅為文字自評，不是官方送審表單。

## 截圖與文宣素材
- 截圖待補（需要在裝置或模擬器上實際截圖：小島總覽、家長導覽、至少 2～3 款遊戲畫面、家長專區）
- App Icon：待補（需另外設計，不在本次程式開發範圍）
- 宣傳影片：非必填，暫不製作

## 支援資訊
- 支援網址（Support URL）：`[待填]`
- 行銷網址（Marketing URL，選填）：`[待填]`
- 聯絡信箱：a65041230@gmail.com
