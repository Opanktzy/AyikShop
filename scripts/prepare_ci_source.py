from pathlib import Path

ROOT = Path("build-source/ayik_shop_app")


def replace_exact(relative: str, old: str, new: str) -> None:
    path = ROOT / relative
    source = path.read_text(encoding="utf-8")
    if old not in source:
        raise SystemExit(f"Expected patch anchor not found: {relative}: {old!r}")
    path.write_text(source.replace(old, new, 1), encoding="utf-8")


# cryptography's Argon2id constructor is not const.
replace_exact(
    "lib/core/security/pin_hasher.dart",
    "final Argon2id _algorithm = const Argon2id(",
    "final Argon2id _algorithm = Argon2id(",
)

# Remove analyzer findings from unused declarations/imports.
replace_exact(
    "lib/app/ayik_shop_app.dart",
    "    final titles = ['Beranda', 'Kasir', 'Produk', 'Shift', 'Lainnya'];\n",
    "",
)
replace_exact(
    "lib/features/more/more_screen.dart",
    "import '../auth/auth_service.dart';\n",
    "",
)

# Use the current Flutter FormField API.
for relative in (
    "lib/features/auth/auth_screens.dart",
    "lib/features/products/products_screen.dart",
):
    path = ROOT / relative
    source = path.read_text(encoding="utf-8")
    source = source.replace("DropdownButtonFormField<String>(\n              value:", "DropdownButtonFormField<String>(\n              initialValue:")
    source = source.replace("DropdownButtonFormField<String>(\n                        value:", "DropdownButtonFormField<String>(\n                        initialValue:")
    path.write_text(source, encoding="utf-8")

# flutter create generates a sample test referencing MyApp; this project has
# its own root widget and dedicated unit tests, so discard that unrelated sample.
sample_test = ROOT / "test/widget_test.dart"
if sample_test.exists():
    sample_test.unlink()


# A BuildContext passed into the async expense dialog must be guarded with
# that context's own mounted state, not the enclosing widget's mounted flag.
reports_screen = ROOT / "lib/features/reports/reports_screen.dart"
reports_text = reports_screen.read_text(encoding="utf-8")
old_context_guard = "if (mounted) ScaffoldMessenger.of(context).showSnackBar("
new_context_guard = "if (context.mounted) ScaffoldMessenger.of(context).showSnackBar("
if old_context_guard in reports_text:
    reports_text = reports_text.replace(old_context_guard, new_context_guard, 1)
    reports_screen.write_text(reports_text, encoding="utf-8")

# The project uses compact guard clauses; disable this style-only lint rather
# than letting informational diagnostics block the Android release build.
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




# Barcode catalogue scan receives a BuildContext parameter. State.mounted does
# not guard that parameter; use context.mounted after every async navigation,
# lookup, and dialog boundary before reading inherited widgets from it.
products_screen = ROOT / "lib/features/products/products_screen.dart"
products_text = products_screen.read_text(encoding="utf-8")

scanner_anchor = """    final code = await Navigator.of(context).push<String>(
      MaterialPageRoute(builder: (_) => const BarcodeScanScreen(title: 'Scan katalog barang')),
    );
    if (!mounted || code == null || code.isEmpty) return;"""
scanner_replacement = """    final code = await Navigator.of(context).push<String>(
      MaterialPageRoute(builder: (_) => const BarcodeScanScreen(title: 'Scan katalog barang')),
    );
    if (!context.mounted || code == null || code.isEmpty) return;"""
if scanner_anchor not in products_text:
    raise SystemExit("Barcode scan navigation context anchor missing")
products_text = products_text.replace(scanner_anchor, scanner_replacement, 1)

lookup_anchor = """      final product = await ref.read(productServiceProvider).findByBarcode(code);
      if (!mounted) return;"""
lookup_replacement = """      final product = await ref.read(productServiceProvider).findByBarcode(code);
      if (!context.mounted) return;"""
if lookup_anchor not in products_text:
    raise SystemExit("Barcode lookup context anchor missing")
products_text = products_text.replace(lookup_anchor, lookup_replacement, 1)

dialog_anchor = """          );
          if (add == true && mounted) await _showAddProductDialog(initialBarcode: code);"""
dialog_replacement = """          );
          if (!context.mounted) return;
          if (add == true && mounted) await _showAddProductDialog(initialBarcode: code);"""
if dialog_anchor not in products_text:
    raise SystemExit("Unknown barcode dialog context anchor missing")
products_text = products_text.replace(dialog_anchor, dialog_replacement, 1)

catch_scan_anchor = """    } catch (error) {
      if (mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('Pencarian barcode gagal: $error')));
    }"""
catch_scan_replacement = """    } catch (error) {
      if (context.mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('Pencarian barcode gagal: $error')));
    }"""
if catch_scan_anchor not in products_text:
    raise SystemExit("Barcode catch context anchor missing")
products_text = products_text.replace(catch_scan_anchor, catch_scan_replacement, 1)

products_screen.write_text(products_text, encoding="utf-8")

# Product add dialog crosses an await while capturing both the page State
# context and the dialog builder context. Guard each context independently
# before any post-await work, and never update a dismissed dialog.
products_text = products_screen.read_text(encoding="utf-8")

save_anchor = """                    ownerUserId: ref.read(sessionProvider)!.userId,
                  );
                  ref.invalidate(productsProvider);"""
save_replacement = """                    ownerUserId: ref.read(sessionProvider)!.userId,
                  );
                  if (!mounted || !dialogContext.mounted) return;
                  ref.invalidate(productsProvider);"""
if save_anchor not in products_text:
    raise SystemExit("Product save lifecycle anchor missing; refusing unsafe patch")
products_text = products_text.replace(save_anchor, save_replacement, 1)

success_anchor = """                  if (dialogContext.mounted) Navigator.pop(dialogContext);
                  if (mounted) ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Produk berhasil disimpan.')));"""
success_replacement = """                  if (!mounted) return;
                  ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Produk berhasil disimpan.')));
                  if (dialogContext.mounted) Navigator.pop(dialogContext);"""
if success_anchor not in products_text:
    raise SystemExit("Product success context anchor missing; refusing unsafe patch")
products_text = products_text.replace(success_anchor, success_replacement, 1)

catch_anchor = """                } catch (error) {
                  setDialogState(() => saving = false);
                  if (dialogContext.mounted) ScaffoldMessenger.of(dialogContext).showSnackBar(SnackBar(content: Text(_friendlyError(error))));"""
catch_replacement = """                } catch (error) {
                  if (!dialogContext.mounted) return;
                  setDialogState(() => saving = false);
                  ScaffoldMessenger.of(dialogContext).showSnackBar(SnackBar(content: Text(_friendlyError(error))));"""
if catch_anchor not in products_text:
    raise SystemExit("Product error context anchor missing; refusing unsafe patch")
products_text = products_text.replace(catch_anchor, catch_replacement, 1)
products_screen.write_text(products_text, encoding="utf-8")

print("CI source compatibility patches applied.")
