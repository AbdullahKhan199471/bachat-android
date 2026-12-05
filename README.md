# Bachat (بچت)

A money tracker that works fully offline. Your data stays on your phone.

Every time this repository changes, GitHub builds the apps automatically (Actions tab, about 5–10 minutes).

## Android
1. Open **Actions** → latest **Build Bachat APK** run → download **bachat-android-apk** → unzip → `app-release.apk`.
2. Open the APK on your phone and allow the install.
3. In the app: ☰ menu → **Import from Hysab Kytab** → pick your export file.

Updates install over the top and keep your data. The one exception is moving from version 1.0: back up first, uninstall 1.0, then install.

## iPhone
**Option 1: home-screen app (free, offline, never expires)**
1. Repository **Settings → Pages → Source: GitHub Actions** (one time).
2. Open the Pages link in **Safari** → Share → **Add to Home Screen**.
3. Open Bachat from its icon once while online; after that it works with no internet.

**Option 2: install the real iPhone app with a computer (free Apple ID)**
1. Open **Actions** → latest **Build Bachat iPhone app** run → download **bachat-iphone-ipa** → unzip → `Bachat.ipa`.
2. Install **Sideloadly** (sideloadly.io) on a Windows PC or Mac, plug in the iPhone, drag in `Bachat.ipa`, and sign in with your Apple ID.
3. On the iPhone: Settings → General → VPN & Device Management → trust your Apple ID. Turn on Settings → Privacy & Security → **Developer Mode**.
4. With a free Apple ID, Apple makes you repeat step 2 every 7 days. A paid Apple Developer account ($99/year) removes that limit.

## Cloud backup (optional)
Backup → Cloud backup: create an account with email + password and confirm the emailed link. Data is encrypted on the phone before upload; signing in on any phone restores it. A recovery code (shown once) unlocks the backup if the password is forgotten.

Owner setup: Firebase project with Email/Password sign-in and Firestore. Rules:
```
match /backups/{uid} {
  allow read, delete: if request.auth != null && request.auth.uid == uid;
  allow create, update: if request.auth != null && request.auth.uid == uid
    && request.auth.token.email_verified == true
    && request.resource.data.blob.size() < 900000;
}
```

## Moving your data
In the old app: Settings → Backup → copy. In the new app: Backup → paste → Restore. Or simply import your Hysab Kytab file again.

## Copyright
Copyright © 2026 Abdullah Khan. All rights reserved. You may install Bachat for personal use; copying, modifying or redistributing it is not permitted without written permission. See [LICENSE](LICENSE).
