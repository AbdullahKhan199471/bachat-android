# Bachat — Android app

Your Bachat money tracker packaged as an Android app. It runs fully offline and keeps all data on the phone.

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

## Moving your data into the app
Your browser data doesn't carry over automatically. Either:
- In the web version open Settings → **Copy backup**, then in the app open Settings → paste it → **Restore from pasted backup**, or
- In the app open Settings → **Import from Hysab Kytab** and pick your Hysab Kytab export file.

## Updating the app later
Replace `www/index.html` with the new version and rebuild. Installing the new APK over the old one keeps your data.
