# Ayik Shop

Offline-first Flutter POS foundation for Android. Latest development target: **0.3.0**.

## Build Ayik Shop 0.3.0 APK

The GitHub Actions workflow builds an Android release APK when a versioned overlay archive is uploaded to the repository root.

1. Keep `ayik_shop_app_v0.1.0_source.zip` at the repository root.
2. Keep `ayik_shop_v0.2.0_overlay.zip` at the repository root.
3. Upload `ayik_shop_v0.3.0_overlay.zip` to the repository root using **Add file → Upload files**.
4. Commit the upload to `main`.
5. Open the Actions tab and open the newest **Build Ayik Shop Android APK** run.
6. After a successful run, download artifact `ayik-shop-android-v0.3.0-apk`.
7. Extract the artifact ZIP to obtain `app-release.apk`.

The workflow generates Android platform files, applies the 0.2.0 and 0.3.0 overlays, adds camera and internet permissions, resolves dependencies, runs Dart formatting, static analysis, Flutter unit tests, SQLite schema validation, then builds and uploads the APK.

## v0.3.0 highlights

- Fixed/rebuilt owner dashboard with a visible loading/error fallback and inventory overview.
- Searchable product catalogue with category chips, barcode/SKU search and low-stock filter.
- Dashboard low-stock panel links directly to the filtered catalogue.
- Supabase email authentication, owner workspace, one-use invitation codes, RLS, Realtime catalogue/sales/expense monitor.
- Cloud catalogue search and low-stock view.
- Tests for catalogue filtering and low-stock sorting.

## Supabase setup

See `docs/CLOUD_SETUP_0.3.0.md` in the overlay archive. Run `supabase/ayik_shop_cloud.sql` in Supabase SQL Editor, then enter the Project URL and publishable/anon key in the app. Never place a service_role or secret key in the Android client.

## Important operational limitation

Version 0.3.0 is **single-primary-device POS with multi-owner cloud monitoring**. The device used for sales pushes local product, completed-sale and expense snapshots to cloud. Other owner accounts can monitor the shared cloud catalogue, sales and expenses in Realtime.

It does not yet pull remote edits into each device's SQLite catalogue and does not merge concurrent offline stock changes. Use one designated device for operational POS transactions; use other owner devices for monitoring only. Returns, receivables, purchases, PPOB, consignment, OCR, printers, and encrypted backup are not fully implemented. Do not use unfinished modules for real store operations.

A green CI run confirms included static checks, unit tests, SQLite validation and APK compilation. It does not prove all accounting workflows, Supabase configuration, scanner hardware, or every Android device have passed physical acceptance tests.
