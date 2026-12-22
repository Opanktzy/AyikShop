# Ayik Shop

Offline-first Flutter POS foundation for Android.

## Build APK

The repository includes a GitHub Actions workflow at `.github/workflows/android-apk.yml`.

1. Download the source archive from the ChatGPT conversation: `ayik_shop_app_v0.1.0_source.zip`.
2. In this repository, choose **Add file → Upload files**.
3. Upload the archive with this exact name at the repository root:
   `ayik_shop_app_v0.1.0_source.zip`
4. Commit the upload to the `main` branch.
5. Open the **Actions** tab and select **Build Ayik Shop Android APK**.
6. When the run completes successfully, open the run and download the artifact named `ayik-shop-android-apk`.
7. Extract the downloaded artifact ZIP. It contains `app-release.apk`.

The workflow checks the ZIP, resolves Flutter packages, runs Dart formatting, static analysis, Flutter tests, validates the SQLite schema, and then builds the release APK. A failed check prevents an APK artifact from being published.

## Important

This is a developer preview, not a fully completed retail POS. Check `docs/FEATURE_STATUS.md` in the source archive before using it for real transactions. Unimplemented modules must not be used for store operations.

The first Android build uses the default Flutter release signing configuration. It is suitable for installation/testing, not yet a Play Store production release. Back up local app data before uninstalling or replacing builds.
