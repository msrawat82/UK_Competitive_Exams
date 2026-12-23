# Online features: rankings and job alerts (Firebase, free Spark plan)

The app works fully offline without this. Once Firebase is connected, two
features switch on by themselves:

- **Rankings** – after a full mock test, the result screen asks whether to
  publish the score. Nothing is uploaded unless the learner taps "Publish my
  score"; the screen then shows "Rank X of N", "better than P %" and the top 10
  for that exact set. Only the first attempt of each set can be published. Learners sign in anonymously (no phone number, no e-mail).
- **Job alerts** – Home → Uttarakhand corner → Job alerts. Learners turn on
  notifications, follow exams, and read the latest notices with a link to the
  official page.

Everything below fits in the **free Spark plan** (no card). Phone OTP login is
*not* part of this; it needs the paid Blaze plan and will be added later.

## 1. Create the project (once, in the browser)

1. Open <https://console.firebase.google.com> and sign in with the Google
   account that will own the app.
2. **Add project** → name it, e.g. `uttarakhand-exam-prep` → you can turn
   Google Analytics off → **Create project**. Stay on the free Spark plan.
3. **Build → Authentication → Get started → Sign-in method → Anonymous →
   Enable → Save.**
4. **Build → Firestore Database → Create database** → location
   **asia-south1 (Mumbai)** → start in **production mode** → Create.
5. In Firestore, open the **Rules** tab, replace everything with the contents
   of `firestore.rules` from this project and **Publish**.
   (Or, after step 2 below: `firebase deploy --only firestore:rules`.)

## 2. Connect the app (once, in the terminal)

Run these in the project folder:

```bash
npm install -g firebase-tools
```
```bash
firebase login
```
```bash
dart pub global activate flutterfire_cli
```
```bash
~/.pub-cache/bin/flutterfire configure --project=<your-project-id> --platforms=android,web --android-package-name=in.ukexamprep.uk_learning_app
```

`flutterfire configure` replaces `lib/firebase_options.dart` with your
project's keys and adds `android/app/google-services.json`. Rebuild the app –
rankings and alerts now work. These keys only identify the project; access is
controlled by the security rules above.

## 3. Publishing a job alert

**a) Add the notice (shows inside the app)** – Firestore → `notices`
collection → **Add document** (auto-ID) with these fields:

| Field | Type | Example |
|---|---|---|
| `title` | map: `en` (string), `hi` (string) | en: `UKSSSC Forest Guard 2026 notified`, hi: `यूकेएसएसएससी वन आरक्षी 2026 विज्ञप्ति जारी` |
| `body` | map: `en`, `hi` | Last date, posts, fee – short summary |
| `url` | string | Official notice page (must start with `https://`) |
| `exams` | array of strings | `uksssc_forest_guard` (exam ids from `assets/content/exams.json`); empty = everyone |
| `date` | timestamp | Date of the notification |

**b) Send the notification (phone pop-up)** – **Engage → Messaging → New
campaign → Notifications** → title and text (Hindi first, then English) →
Target: **Topic** → `exam_<exam id>` (e.g. `exam_uksssc_forest_guard`), or
`all` for news for everyone → Send now. Sending is free and unlimited.

Topics the app uses: `all` plus `exam_<id>` for every followed exam.

## Free-plan limits (Spark)

- Firestore: 1 GiB stored, 50,000 reads and 20,000 writes per day.
- One full mock = 1 write + about 12 reads (2 counts + top 10).
  1,000 learners × 3 mocks a day ≈ 3,000 writes and 36,000 reads – inside the
  free limit. Opening Job alerts costs about 30 reads.
- Cloud Messaging (notifications): free.
- If the app grows beyond this, Firebase stops answering for the rest of the
  day (no surprise bill on Spark); the offline app keeps working.

## Good to know

- Scores are calculated on the phone, so a determined user could fake one. The
  rules limit damage (one entry per set, score ≤ maximum, no edits). Server-side
  checking needs Cloud Functions (Blaze plan) and can come later.
- Learners choose the name shown on leaderboards (first name or nickname).
