# Seating Planner

Wedding dinner seating planner: round, rectangle, square, oval and head tables in real sizes, drag-and-drop guest seating, guest import, saved layouts and printable summaries.

Live: https://micahjdavis12-netizen.github.io/seating-planner/

## Run locally

```bash
cp config.example.json config.json
python3 -m http.server 5174
```

Open http://localhost:5174

Edit `config.json` and set `apiKey` to the Firebase web API key (Firebase console → Project settings → Your apps → SDK setup and configuration). `config.json` is gitignored. Do not commit it.

Without `config.json`, or while `apiKey` is still `YOUR_FIREBASE_API_KEY`, the planner runs and saves only in this browser.

## Shared save

With a real key in `config.json`, the plan is saved to Firebase Firestore (project `seating-planner-45663`, document `plans/<name>`, default `plans/main`) so every device that opens the link sees the same plan. Add `?plan=name` to the link to work on a separate shared plan. Anyone with the link can view and edit.

The page loads `firebase-app` and `firebase-firestore` in the browser and calls Cloud Firestore with that key. It does not use Maps, Places, or Firebase Authentication.

The key has to be in the published site because this is a static page. It is not in git. Restrict it in Google Cloud (below). Firestore Security Rules, not secrecy of the key, decide who can read and write plans. The deployed `config.json` is visible to anyone who opens the site.

### GitHub Pages

`.github/workflows/pages.yml` writes `config.json` at deploy time from a repository secret, then publishes the site.

1. In Google Cloud, create a new browser API key (or regenerate the leaked one) and apply the restrictions below. Use the new key, not the one that was committed.
2. On GitHub: Settings → Secrets and variables → Actions → New repository secret. Name it `FIREBASE_API_KEY` and paste the new key.
3. Merge this change to `main`.
4. Settings → Pages → Build and deployment → Source: **GitHub Actions**. The site currently publishes from the `main` branch; branch deploys cannot see Actions secrets, so shared save stays off until the source is GitHub Actions.
5. Run **Deploy to GitHub Pages** from the Actions tab if it did not succeed on the merge. If `FIREBASE_API_KEY` is missing, the workflow still publishes the site and shared save stays off.

The other Firebase fields (`authDomain`, `projectId`, `storageBucket`, `messagingSenderId`, `appId`) stay in `config.example.json`. Change those in the example file only if you create a different Firebase web app.

### Restrict the key

Google Cloud console → APIs & Services → Credentials → the key.

Application restriction: **Websites**, HTTP referrers:

- `https://micahjdavis12-netizen.github.io/*`
- `http://localhost/*`
- `http://127.0.0.1/*`

Omitting the port matches every port, including `5174`.

API restriction: **Restrict key**, and allow only:

- Google Cloud Firestore API (`firestore.googleapis.com`)
- Cloud Datastore API (`datastore.googleapis.com`)
- Firebase Management API (`firebase.googleapis.com`)
- Cloud Logging API (`logging.googleapis.com`)

Those are the Firebase APIs this Firestore web client needs on the key allowlist. If a request fails with `API_KEY_SERVICE_BLOCKED`, add only the API named in the error.

After the Actions deploy is live on the new key, delete or disable the key that was committed in `96fd692a`. That string remains in git history.
