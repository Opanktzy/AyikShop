# Ayik Shop

Offline-first Flutter POS foundation for Android.

## Build APK v0.2.0

The GitHub Actions workflow builds the Android APK when the versioned source archive or feature overlay is uploaded to the `main` branch.

1. Keep `ayik_shop_app_v0.1.0_source.zip` at the repository root.
2. Download `ayik_shop_v0.2.0_overlay.zip` from the project handoff and upload it to the repository root using that exact filename.
3. Commit the file to `main`.
4. Open **Actions** and select the newest **Build Ayik Shop Android APK** run.
5. After a successful run, download the artifact `ayik-shop-android-v0.2.0-apk`.
6. Extract the artifact ZIP to obtain `app-release.apk`.

The workflow generates the Android platform, applies camera permission and the v0.2.0 overlay, resolves dependencies, runs Dart formatting, static analysis, Flutter tests, validates the SQLite schema, builds the release APK, and uploads the artifact. A failed check prevents the artifact from being published.

## v0.2.0 additions

- QR/barcode camera scan and exact lookup against the existing product-unit barcode.
- Scan-to-cart for products that already exist in the catalogue.
- Unknown scan code prefilled in the owner product form.
- Redesigned light dashboard with emerald/teal palette, quick actions, stock indicators and role-limited financial details.
- Daily/monthly/yearly profit-and-loss with date navigation.
- Operating expense entry saved atomically with payment, balanced journal entry and audit event.

See `docs/FEATURE_STATUS_0.2.0.md` inside the overlay archive for implemented and unfinished features.

## Important

This remains a developer preview, not a fully completed retail POS. Debt collection, supplier purchases, multi-unit/wholesale pricing, return/void processing, shrinkage/prive, stock opname, PPOB, consignment, OCR invoices, printing, full cash-flow reports and encrypted/cloud backup are not all implemented. Do not use unfinished modules for real store operations.

A green CI run confirms compilation and the included automated checks, not physical-device acceptance, camera behavior on every phone, accounting acceptance, peripheral compatibility or production readiness.

The first Android build uses Flutter's default release signing configuration. It is suitable for installation/testing, not yet a Play Store production release. Back up local app data before uninstalling or replacing builds.
