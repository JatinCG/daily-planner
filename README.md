# Daily Planner (Android app + laptop web version)

Offline-first planner: calendar, tasks over a date range, tick-off, notes/feedback for the next day,
real morning & night notifications (they name your pending tasks), and automatic sync between phone and laptop.

## Part 1: Build the Android app (about 10 minutes, free)

1. Create a free account at github.com, then **New repository**. Name it `daily-planner`, set it to **Public** (needed for free hosting of the laptop version), leave the other options unticked, and click **Create repository**.
2. On the new empty repository page click **uploading an existing file**. Unzip this folder on your computer and drag **everything inside it** into the page, including the hidden `.github` folder.
   (If your file picker hides `.github`, create the two files `.github/workflows/build-apk.yml` and `.github/workflows/pages.yml` with **Add file → Create new file** and paste their contents.)
   Click **Commit changes**.
3. Open the **Actions** tab. A run called "Build Android APK" starts by itself. Wait about 5 to 8 minutes for the green tick.
   (If nothing starts: Actions → Build Android APK → **Run workflow**.)
4. Click the finished run, scroll to **Artifacts**, download `daily-planner-apk`, unzip it, and send `app-debug.apk` to your phone.
5. On the phone open the APK and allow "install from this source" when asked. Open **Daily Planner**.
6. When the app opens, tap **Allow reminders** and accept the notification prompt. If it shows **Allow exact alarms**, tap it and switch it on so reminders arrive on time.

## Part 2: Turn on sync (about 10 minutes, free, optional but recommended)

1. Create a free account at supabase.com → **New project** (any name, pick a region near you, save the database password anywhere).
2. Left menu → **SQL Editor** → **New query**. Paste the contents of `supabase-setup.sql`, click **Run**.
3. Left menu → **Project Settings → API**. Copy the **Project URL** and the **anon public** key.
4. In the app: open **🔄 Sync → Enter details by hand**. Paste the URL and key, tap **Make new sync code**, tap **Save**.
5. Tap **Create setup code**. It is copied. Send it to yourself (WhatsApp, notes).
6. On your laptop open the web version (Part 3), go to **🔄 Sync**, paste the code into "Setup code", tap **Use this code**.

From then on both devices sync by themselves whenever they have internet, and both keep working offline.
Anyone who has your setup code can read your planner data, so don't share it.
Supabase free projects pause after about a week of no use at all; opening the app once resumes it.

## Part 3: Laptop version

In your repository: **Settings → Pages → Build and deployment → Source: GitHub Actions**. Then Actions → **Publish web version** → Run workflow.
Your laptop link will be `https://YOUR-USERNAME.github.io/daily-planner/`. Open it in Chrome and use the install icon in the address bar if you want it as a window.
The web version has no notifications (those are on the phone); it is for viewing and editing.

## Notes

- Reminders: the app schedules the next 30 days of morning/night notifications and refreshes them every time you open the app or change a task. Open it at least once a month.
- Some phones (Xiaomi, Oppo, Vivo, Samsung power saving) stop apps in the background. If reminders don't arrive, set the app's battery usage to **Unrestricted**.
- The APK is a "debug" build, which is fine for personal use. Updating: push changes, re-download the new APK, install over the old one (your data stays).
- Backup: Backup → Copy backup text.
