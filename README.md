# CourtStats 🏀

Basketball game stats tracker — live scoring, shot chart, heat maps, per-player analytics, and AI scout reports.

## Files in this repo

```
index.html        ← The entire app (HTML + CSS + JS, single file)
manifest.json     ← PWA manifest (app name, icons, colors)
sw.js             ← Service worker (offline caching)
icons/            ← App icons in all required sizes
```

---

## Step 1 — Put this on GitHub Pages

### 1a. Create a GitHub account
Go to **github.com** → Sign up (free). Skip this if you already have one.

### 1b. Create a new repository
1. Click the **+** icon (top right) → **New repository**
2. Name it exactly: `courtstats`  
   *(or any name you want — just remember it)*
3. Set to **Public**
4. Click **Create repository**

### 1c. Upload the files
You have two options:

**Option A — drag and drop (easiest):**
1. On the new repo page, click **uploading an existing file**
2. Drag ALL files and the entire `icons/` folder into the upload area
3. Scroll down → click **Commit changes**

**Option B — GitHub Desktop app:**
1. Download GitHub Desktop from **desktop.github.com**
2. Clone your new repo
3. Copy all these files into the cloned folder
4. Commit and push

### 1d. Enable GitHub Pages
1. Go to your repo → **Settings** tab
2. Scroll to **Pages** (left sidebar)
3. Under "Branch" → select **main** → folder **/ (root)**
4. Click **Save**
5. Wait 1-2 minutes → your app is live at:
   `https://YOUR-USERNAME.github.io/courtstats/`

---

## Step 2 — Make it installable with PWA Builder

### 2a. Open PWA Builder
Go to **pwabuilder.com**

### 2b. Enter your URL
Paste your GitHub Pages URL:
```
https://YOUR-USERNAME.github.io/courtstats/
```
Click **Start** → PWA Builder will scan your app and give it a score.

It should score 100/100 — the manifest, service worker, and HTTPS are all handled.

### 2c. Generate Android package
1. Click **Android** → **Generate Package**
2. PWA Builder creates a **TWA (Trusted Web Activity)** — a real Android APK
3. Download the `.apk` or `.aab` file
4. **To install directly on your Android phone:**
   - Enable "Install from unknown sources" in your phone's settings
   - Transfer the APK to your phone and tap to install
5. **To publish to Google Play Store:**
   - You need a Google Play Developer account ($25 one-time fee)
   - Upload the `.aab` file

### 2d. Generate iOS package
1. Click **iOS** → **Generate Package**
2. Download the Xcode project ZIP
3. Open it in Xcode on a Mac
4. Sign with your Apple ID (free for personal use)
5. Build and run on your iPhone/iPad

### 2e. Install directly on iPhone without Xcode (easiest iOS method)
1. Open Safari on your iPhone
2. Go to `https://YOUR-USERNAME.github.io/courtstats/`
3. Tap the **Share** button (box with arrow)
4. Tap **Add to Home Screen**
5. Tap **Add** — done! It installs like a native app.

> **Note:** This Safari method works perfectly for personal use. For App Store distribution you need Xcode + Apple Developer account ($99/year).

---

## AI Features

The AI summary and scout report buttons call the Anthropic API. These require an internet connection to work. All other features (live scoring, shot chart, heat maps, game log) work fully offline once the app is installed.

---

## Updating the app

Any time you push changes to GitHub, your GitHub Pages site updates automatically within a minute or two. Users on Android/iOS will get the update the next time they open the app with a connection.

---

## Tech stack

- Pure HTML + CSS + JavaScript (no frameworks, no build step)
- Canvas API for the shot chart and heat maps
- Web App Manifest + Service Worker = installable PWA
- Anthropic API for AI game summaries and scout reports
- localStorage for game and roster persistence
