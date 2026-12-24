from pathlib import Path

ROOT = Path("build-source/ayik_shop_app")


def replace_once(relative: str, old: str, new: str, already: str, label: str) -> None:
    path = ROOT / relative
    source = path.read_text(encoding="utf-8")
    if old in source:
        source = source.replace(old, new, 1)
        path.write_text(source, encoding="utf-8")
    elif already not in source:
        raise SystemExit(f"{label}: expected source anchor not found in {relative}")


# Argon2id constructor is not const in the pinned cryptography package.
replace_once(
    "lib/core/security/pin_hasher.dart",
    "final Argon2id _algorithm = const Argon2id(",
    "final Argon2id _algorithm = Argon2id(",
    "final Argon2id _algorithm = Argon2id(",
    "Argon2id constructor",
)

# Remove stale declarations from the base template.
app_file = ROOT / "lib/app/ayik_shop_app.dart"
app_source = app_file.read_text(encoding="utf-8")
app_source = app_source.replace("    final titles = ['Beranda', 'Kasir', 'Produk', 'Shift', 'Lainnya'];\n", "", 1)
app_file.write_text(app_source, encoding="utf-8")

more_file = ROOT / "lib/features/more/more_screen.dart"
more_source = more_file.read_text(encoding="utf-8")
more_source = more_source.replace("import '../auth/auth_service.dart';\n", "", 1)
more_file.write_text(more_source, encoding="utf-8")

# Use the current Flutter FormField API.
for relative in ("lib/features/auth/auth_screens.dart", "lib/features/products/products_screen.dart"):
    path = ROOT / relative
    source = path.read_text(encoding="utf-8")
    source = source.replace("DropdownButtonFormField<String>(\n              value:", "DropdownButtonFormField<String>(\n              initialValue:")
    source = source.replace("DropdownButtonFormField<String>(\n                        value:", "DropdownButtonFormField<String>(\n                        initialValue:")
    path.write_text(source, encoding="utf-8")

# Remove only Flutter's generated test template that refers to MyApp.
sample_test = ROOT / "test/widget_test.dart"
if sample_test.exists():
    sample_test.unlink()

reports = ROOT / "lib/features/reports/reports_screen.dart"
reports_source = reports.read_text(encoding="utf-8")
reports_source = reports_source.replace(
    "if (mounted) ScaffoldMessenger.of(context).showSnackBar(",
    "if (context.mounted) ScaffoldMessenger.of(context).showSnackBar(",
    1,
)
reports.write_text(reports_source, encoding="utf-8")

# Keep compact guard clauses without disabling analyzer errors or warnings.
analysis_options = ROOT / "analysis_options.yaml"
analysis_text = analysis_options.read_text(encoding="utf-8")
if "curly_braces_in_flow_control_structures:" not in analysis_text:
    if "\nlinter:\n  rules:\n" in analysis_text:
        analysis_text = analysis_text.replace(
            "\nlinter:\n  rules:\n",
            "\nlinter:\n  rules:\n    curly_braces_in_flow_control_structures: false\n",
            1,
        )
    else:
        analysis_text += "\nlinter:\n  rules:\n    curly_braces_in_flow_control_structures: false\n"
    analysis_options.write_text(analysis_text, encoding="utf-8")

# Repair a missing closing parenthesis in the v0.5.0 active-shift card.
replace_once(
    "lib/features/shifts/shifts_screen.dart",
    "label: const Text('Kas keluar')),\n",
    "label: const Text('Kas keluar'))),\n",
    "label: const Text('Kas keluar'))),\n",
    "Active shift cash-out button widget closure",
)

# Shift screen reads the local database for cloud snapshot publication.
replace_once(
    "lib/features/shifts/shifts_screen.dart",
    "import '../../app/providers.dart';\n",
    "import '../../app/providers.dart';\nimport '../../core/database/app_database.dart';\n",
    "import '../../core/database/app_database.dart';",
    "Shift screen database provider import",
)

products_relative = "lib/features/products/products_screen.dart"

replace_once(
    products_relative,
    """    final code = await Navigator.of(context).push<String>(
      MaterialPageRoute(builder: (_) => const BarcodeScanScreen(title: 'Scan katalog barang')),
    );
    if (!mounted || code == null || code.isEmpty) return;""",
    """    final code = await Navigator.of(context).push<String>(
      MaterialPageRoute(builder: (_) => const BarcodeScanScreen(title: 'Scan katalog barang')),
    );
    if (!context.mounted || code == null || code.isEmpty) return;""",
    "if (!context.mounted || code == null || code.isEmpty) return;",
    "Barcode navigation mounted guard",
)

replace_once(
    products_relative,
    """      final product = await ref.read(productServiceProvider).findByBarcode(code);
      if (!mounted) return;""",
    """      final product = await ref.read(productServiceProvider).findByBarcode(code, includeCost: isOwner);
      if (!context.mounted) return;""",
    "findByBarcode(code, includeCost: isOwner)",
    "Barcode lookup role-aware cost query",
)

replace_once(
    products_relative,
    """          );
          if (add == true && mounted) await _showAddProductDialog(initialBarcode: code);""",
    """          );
          if (!context.mounted) return;
          if (add == true && mounted) await _showAddProductDialog(initialBarcode: code);""",
    "if (!context.mounted) return;\n          if (add == true && mounted)",
    "Unknown barcode dialog mounted guard",
)

replace_once(
    products_relative,
    """    } catch (error) {
      if (mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('Pencarian barcode gagal: $error')));
    }""",
    """    } catch (error) {
      if (context.mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('Pencarian barcode gagal: $error')));
    }""",
    "if (context.mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('Pencarian barcode gagal:",
    "Barcode error mounted guard",
)

replace_once(
    products_relative,
    """                    ownerUserId: ref.read(sessionProvider)!.userId,
                  );
                  ref.invalidate(productsProvider);""",
    """                    ownerUserId: ref.read(sessionProvider)!.userId,
                  );
                  if (!mounted || !dialogContext.mounted) return;
                  ref.invalidate(productsProvider);""",
    "if (!dialogContext.mounted || !mounted) return;",
    "Product dialog lifecycle guard",
)

print("CI source compatibility patches applied (idempotent).")
