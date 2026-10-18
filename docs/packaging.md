# 原生 App 打包步驟（草稿，上架前需人工確認）

> 本文件只描述「怎麼把 `app/www/` 包成可以安裝的 Android／iOS App」的步驟。
> 排程工作階段**沒有**安裝 Android Studio、Xcode、也沒有實際跑過 `npx cap add android` 之後的編譯，
> 因為那需要額外安裝好幾 GB 的開發工具、且 iOS 一定要 Mac（這台是 Windows），超出「只準備好可包裝的網頁檔案」的範圍。
> 這裡先確保 `app/www/` 本身是乾淨、可離線執行的靜態網頁，之後誰要包 App，直接照下面步驟做就好。

## 1. 先產生離線版網頁（`app/www/`）

```bash
python tools/build_app.py
```

這支腳本會：
- 把 `brain-isle/brain-isle.html` 原本從 cdnjs／jsdelivr／Google Fonts 載入的 three.js r128、
  OrbitControls.js、Fredoka／Noto Sans TC 字型全部下載到 `app/www/vendor/`。
- 產生 `app/www/index.html`：把原本的外部網址換成本機相對路徑，並補上原本沒有的
  `<!DOCTYPE html>`／`<meta charset="utf-8">`／`<meta name="viewport">`（`brain-isle.html`
  本身是給 Artifact 平台發布時自動包裝用的「無頭片段」，原生 App 沒有那層平台幫忙包，
  所以這裡要自己補成完整文件，不然外部瀏覽器或 App 的 WebView 會用錯編碼，中文變亂碼）。
- 寫出 `app/www/vendor/LICENSES.json`：每個被下載檔案的來源網址、版本、授權、sha256。

**每次 `brain-isle.html` 有改動，上架前都要重新跑一次這支腳本**，確保 App 版本跟最新網頁版一致。

## 2. 驗證沒有任何外部網路請求（已完成，見下方紀錄）

1. 在 `app/www` 目錄開一個本機伺服器，例如：
   ```bash
   cd app/www
   python -m http.server 8765
   ```
2. 用瀏覽器打開 `http://localhost:8765/index.html`，打開「開發者工具 → Network」分頁。
3. 確認清單裡**只有** `localhost` 開頭的請求（HTML、`vendor/fonts/fonts.css`、
   `vendor/three/three.min.js`、`vendor/three/OrbitControls.js`、`vendor/fonts/files/*.woff2`），
   沒有任何 `fonts.googleapis.com`、`fonts.gstatic.com`、`cdnjs.cloudflare.com`、
   `cdn.jsdelivr.net` 的請求。
4. 確認主控台（Console）沒有紅字錯誤，中文字顯示正常（不是亂碼），375px 手機寬度版面正常。

> 2026-10-18 排程已經照這個流程測過一次：`app/www` 總大小約 5.5MB（three.js 約 600KB、
> OrbitControls 約 26KB、111 個字型 woff2 檔約 4.7MB），本機伺服器的 Network 分頁裡只看得到
> `localhost` 開頭的請求，主控台沒有錯誤，中文正常顯示，375px 版面正常。

## 3. 用 Capacitor 包裝成 Android／iOS App（之後要包 App 時再做）

[Capacitor](https://capacitorjs.com/) 是把一個純網頁（HTML/CSS/JS）包成原生 App 外殼的免費開源工具，
不需要改寫程式邏輯，`app/www` 這個資料夾可以直接當作它的網頁內容。以下指令是之後要實際打包時的步驟，
**排程沒有執行過**，需要人工在自己的電腦上跑：

### 3.1 準備工具（一次性）
- 安裝 [Node.js](https://nodejs.org/)（LTS 版本即可，跟開發 `tools/build_app.py` 不衝突，npm 只是用來跑 Capacitor CLI）
- Android：要包 Android App 需要 [Android Studio](https://developer.android.com/studio)（免費，但安裝檔案較大，含 Android SDK）
- iOS：要包 iOS App **必須在 Mac 上**安裝 [Xcode](https://developer.apple.com/xcode/)（免費，但只能裝在 Mac，這台 Windows 電腦無法安裝）
  - 沒有 Mac 的話，可以考慮之後用雲端 Mac 建置服務（例如 Codemagic、Bitrise 的免費方案）、或找有 Mac 的人協助，這部分列在 PROGRESS.md「需要使用者決定，排程不做」

### 3.2 初始化 Capacitor 專案
在專案資料夾（`C:\慶隆\claude 益智遊戲開發`）下執行：

```bash
npm init -y
npm install @capacitor/core @capacitor/cli
npx cap init "腦力小島" "com.brainisle.app" --web-dir=app/www
```

- `com.brainisle.app` 是 App 的識別碼（bundle id／package name），之後要上架前**必須**改成正式決定的識別碼，且 Android／iOS 兩邊要一致。
- `--web-dir=app/www` 指到第 1 步產生的離線網頁資料夾。

### 3.3 加入平台
```bash
npx cap add android   # 需要先裝好 Android Studio / Android SDK
npx cap add ios       # 需要在 Mac 上執行，需要先裝好 Xcode
```
這兩個指令會各自產生 `android/`、`ios/` 資料夾（原生專案），**第一次執行需要網路下載 Gradle／CocoaPods 相關套件**，之後離線也能重複編譯。

### 3.4 之後 `brain-isle.html` 有更新時
```bash
python tools/build_app.py   # 重新產生 app/www
npx cap sync                # 把最新的 app/www 同步進 android/、ios/ 專案
```

### 3.5 編譯安裝檔
- Android：用 Android Studio 開啟 `android/` 資料夾，點「Run」直接裝到接 USB 的手機，或用「Build → Generate Signed Bundle / APK」產生要上架的 `.aab`／`.apk`（簽章金鑰要自己保管好，遺失會無法更新已上架的 App）。
- iOS：用 Xcode 開啟 `ios/App/App.xcworkspace`，需要 Apple Developer 帳號（付費，見 PROGRESS.md）才能裝到真機或送審 App Store。

### 3.6 權限與原生設定檢查（上架前）
- Android `AndroidManifest.xml`、iOS `Info.plist` 預設不會額外要求相機、麥克風、定位等權限（這個 App 不需要用到），打包後應該檢查一次確認沒有被 Capacitor 預設範本多加不需要的權限宣告。
- App 名稱、圖示（icon）、啟動畫面（splash screen）需要另外準備圖檔，不在本文件範圍（見 `store-listing.md` 的「App Icon：待補」）。

## 4. 授權與第三方檔案清單
`app/www/vendor/LICENSES.json` 記錄了每個被下載的檔案：
- 來源網址（下載當下的版本）
- 版本（three.js r128／OrbitControls 0.128.0／Google Fonts CSS2 API 當天快照）
- 授權（three.js 與 OrbitControls 為 MIT；Fredoka、Noto Sans TC 為 SIL Open Font License 1.1）
- sha256 雜湊值（方便之後確認檔案沒有被竄改、或比對是否需要更新版本）

上架文件（例如 App Store／Google Play 要求的「第三方授權」頁面，如果有的話）可以直接引用這份清單。

## 5. 已知限制／之後可以優化的地方
- 字型目前是把 Google Fonts CSS2 API 回傳的**全部** 111 個 woff2 檔案都下載下來（含完整 CJK 拆分子集），確保涵蓋所有可能用到的繁體中文字，但也讓 `app/www` 體積變大（約 4.7MB 是字型）。之後如果要縮小 App 體積，可以做「字型子集化」（只保留程式裡實際用到的中文字），但那是之後的優化項目，不影響現在「不外連第三方伺服器」這個合規目標。
- 本文件與 `tools/build_app.py` 都只處理「網頁本身離線化」，不含 Android/iOS 原生打包的實際編譯（如上所述，需要額外工具與 Mac 裝置）。
