# Bachat (بچت)

Your Bachat money tracker as an Android app (APK) and as a web app for iPhone and Android. It works offline and keeps all data on the phone.

## What's new in 1.1
- **Importing your Hysab Kytab file now uses Android's own file picker**, so the .xls/.xlsx file loads properly inside the app.
- New layout: ☰ menu with everything (Accounts, Budgets, Lent & owed, Recurring payments, Categories, Import, Backup, Settings). Bottom bar has Home · Money · **+** · Goals · Insights.
- The ب logo, with the name written in Urdu (بچت).
- Light/dark theme setting, improved Goals and Insights screens.

## Updating from version 1.0 (one time only)
Version 1.0 was signed with a random key, so Android will refuse to install 1.1 on top of it ("App not installed").
1. In the old app, open Settings → **Backup** → copy the backup and save it somewhere (or keep your Hysab Kytab file handy).
2. Uninstall the old Bachat, then install the new APK.
3. Restore the backup, or use ☰ → **Import from Hysab Kytab**.
From 1.1 onwards every build uses the same key (`android/app/bachat-debug.keystore`), so future updates install straight over the top and keep your data.

## Option A: build in the cloud with GitHub (no Android Studio needed)
1. Create a free account at github.com and make a new **private** repository.
2. Upload everything in this folder (drag the files into "Add file → Upload files"). Include the hidden `.github` folder.
3. Open the **Actions** tab. The "Build Bachat APK" job starts on its own and takes about 5 minutes.
4. When it shows a green tick, open the run and download **bachat-apk** under Artifacts. Unzip it to get `app-debug.apk`.
5. Copy the APK to your phone and open it. Android will ask you to allow installs from that app (Files or Chrome) the first time.

## Option B: build on a computer with Android Studio
1. Install Node.js 20+ and Android Studio.
2. In this folder run `npm install` then `npx cap sync android`.
3. Run `npx cap open android`, wait for Gradle to finish, then choose **Build → Build Bundle(s) / APK(s) → Build APK(s)**.

## iPhone (and any phone) — web app
iPhones can't install APK files. Use the web version instead; it looks and works the same and runs offline once opened.
1. In your GitHub repository, open **Settings → Pages** and set **Source** to **GitHub Actions**. (Pages on a private repository needs a paid GitHub plan. If you're on the free plan, make the repository public. The app code contains none of your financial data, which stays only on your phone.)
2. The "Publish Bachat web app" job runs on each upload. When it's green, your link is shown in Settings → Pages (like `https://yourname.github.io/bachat/`).
3. **iPhone:** open the link in **Safari** → Share button → **Add to Home Screen**.
   **Android:** open it in Chrome → ⋮ menu → **Add to Home screen / Install app**.
4. Inside the app use ☰ → **Import from Hysab Kytab** to load your file (from Files / iCloud Drive on iPhone).

## Moving your data into the app
Your browser data doesn't carry over automatically. Either:
- In the web version open Settings → **Copy backup**, then in the app open Settings → paste it → **Restore from pasted backup**, or
- In the app open ☰ menu → **Import from Hysab Kytab** and pick your Hysab Kytab export file.

## Updating the app later
Replace `www/index.html` with the new version and rebuild. Installing the new APK over the old one keeps your data.
