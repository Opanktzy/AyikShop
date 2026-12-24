# Ayik Shop

Offline-first Flutter POS and inventory foundation for Android. Current development target: **0.4.0**.

## Build Ayik Shop 0.4.0 APK

The GitHub Actions workflow builds an Android release APK when a versioned overlay archive is uploaded to the repository root.

1. Keep `ayik_shop_app_v0.1.0_source.zip` at the repository root.
2. Keep `ayik_shop_v0.2.0_overlay.zip` at the repository root.
3. Keep `ayik_shop_v0.3.0_overlay.zip` at the repository root.
4. Upload `ayik_shop_v0.4.0_overlay.zip` to the repository root using **Add file → Upload files**.
5. Commit the upload to `main`.
6. Open the Actions tab and open the newest **Build Ayik Shop Android APK** run.
7. After a successful run, download artifact `ayik-shop-android-v0.4.0-apk`.
8. Extract the artifact ZIP to obtain `app-release.apk`.

The workflow checks all versioned archives, generates Android platform files, applies the 0.2.0, 0.3.0 and 0.4.0 overlays, adds camera and internet permissions, resolves Flutter dependencies, applies Dart fixes, formats code, runs `flutter analyze`, runs Flutter tests, validates SQLite and Supabase role/RLS contracts, builds a release APK, and uploads the artifact. A failed check prevents the artifact from being published.

## v0.4.0 highlights

- Redesigned cashier screen with a light emerald canvas, searchable catalogue, category filter, scan shortcut, and a responsive cart panel.
- Product owner tools: add, edit and archive products with a required reason. Archiving is soft delete; history is preserved. Products with remaining stock cannot be archived until stock is reconciled.
- Role-aware local data access: cashiers do not query/display HPP or owner financial summaries.
- Supabase email accounts for multiple owners and invited cashiers, one-use email-bound invite codes, row-level security, and realtime catalogue/sales/expense/member monitoring.
- Cashier cloud accounts can read the catalogue only. They cannot read financial data or administer members.
- The primary POS device keeps SQLite as its operational source of truth; other owner devices monitor cloud snapshots in Realtime.

## Supabase setup

See `docs/CLOUD_SETUP_0.4.0.md` in the overlay archive. Run these scripts in Supabase SQL Editor in order:

1. `supabase/ayik_shop_cloud.sql`
2. `supabase/ayik_shop_cloud_v0.4.0.sql`

Then enter the Project URL and publishable/anon key in the app. Never place a `service_role` or secret key in the Android client.

## Important operational limitation

Version 0.4.0 remains **single-primary-device POS with multi-owner cloud monitoring**. The primary device handles checkout and stock changes. Owner accounts on other devices can monitor synchronized catalogue, completed sales, expenses and members in Realtime. Remote cloud employees can read catalogue only; staff checkout on the primary POS uses a local PIN-based CASHIER profile.

The app does not yet pull remote edits into every device's SQLite catalogue, resolve concurrent offline stock changes, or provide safe multi-device checkout. Do not use multiple phones for simultaneous sales until a server-authoritative transaction and conflict-safe sync protocol is implemented and tested.

Returns, receivables, supplier purchasing, OCR, complete multi-unit/wholesale workflows, stock opname, shrinkage/prive, PPOB, consignment, thermal printing and encrypted backup/restore are not fully implemented. Do not use unfinished modules for real store operations.

A green CI run confirms included static checks, unit tests, SQLite validation and APK compilation. It does not prove Supabase production setup, physical-device UI, camera compatibility, accounting acceptance, or every Android phone has passed acceptance tests.
