"""Entry point CLI perbaikan XAMPP MySQL.

Logika inti ada di core.py (dipakai juga oleh gui.py).
Jalankan GUI: python main.py   (default)
Jalankan CLI: python main.py --cli
"""

import sys

import config
import core


def _log(msg, level="info"):
    prefix = {"ok": "[OK] ", "error": "[ERROR] ", "info": ""}.get(level, "")
    print(prefix + msg)


def run_cli():
    parent_folder = config.load()["mysql_path"]

    if not core.is_valid(parent_folder):
        print(f"Validasi folder gagal untuk: {parent_folder}")
        for label, ok in core.validate(parent_folder):
            print(f"  {'OK ' if ok else 'X  '} {label}")
        sys.exit(1)

    print("PASTIKAN MySQL di XAMPP sudah dalam keadaan STOP sebelum lanjut!")
    if input("Ketik 'ya' untuk melanjutkan perbaikan: ").strip().lower() != "ya":
        sys.exit("Dibatalkan oleh user.")

    try:
        core.repair(parent_folder, log=_log)
    except core.RepairError as e:
        sys.exit(f"[ERROR] {e}")


def main():
    if "--cli" in sys.argv:
        run_cli()
    else:
        import gui
        gui.main()


if __name__ == "__main__":
    main()
