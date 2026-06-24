"""Core logic perbaikan XAMPP MySQL (tanpa UI).

Dipakai oleh main.py (CLI) dan gui.py (GUI).
Semua progress/log dikirim lewat callback supaya bebas dari print/UI.
"""

import os
import shutil
from datetime import datetime

# folder yang dikecualikan saat copy database dari data_old
FOLDER_DIKECUALIKAN = ["test", "phpmyadmin", "mysql", "performance_schema"]


class RepairError(Exception):
    """Error logis saat perbaikan (validasi gagal, dll)."""


def paths_for(parent_folder):
    """Hasilkan dict path penting dari folder mysql."""
    return {
        "parent": parent_folder,
        "backup": os.path.join(parent_folder, "backup"),
        "data": os.path.join(parent_folder, "data"),
    }


def validate(parent_folder):
    """Cek kelengkapan folder/file.

    Return list of (label, ok: bool) supaya UI bisa tampilkan checklist.
    """
    p = paths_for(parent_folder)
    checks = [
        ("Folder mysql", os.path.isdir(p["parent"])),
        ("Folder data", os.path.isdir(p["data"])),
        ("Folder backup", os.path.isdir(p["backup"])),
        ("File ibdata1", os.path.isfile(os.path.join(p["data"], "ibdata1"))),
    ]
    return checks


def is_valid(parent_folder):
    return all(ok for _, ok in validate(parent_folder))


def _noop(*_args, **_kwargs):
    pass


def repair(parent_folder, log=_noop, progress=_noop):
    """Jalankan perbaikan MySQL.

    log(msg, level)  -> level: "info" | "ok" | "error"
    progress(value)  -> value 0.0..1.0

    Return path data_old (cadangan) bila sukses. Raise RepairError bila gagal.
    """
    p = paths_for(parent_folder)
    data_folder = p["data"]
    backup_folder = p["backup"]

    # ===== VALIDASI =====
    progress(0.0)
    for label, ok in validate(parent_folder):
        if not ok:
            raise RepairError(f"{label} tidak ditemukan. Proses dibatalkan.")
    log("Validasi awal lolos.", "ok")
    progress(0.1)

    # ===== STEP 1: rename data -> data_old =====
    data_old = os.path.join(parent_folder, "data_old")
    if os.path.exists(data_old):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        data_old = os.path.join(parent_folder, f"data_old_{timestamp}")
    os.rename(data_folder, data_old)
    log(f"Folder data dipindahkan ke: {data_old}", "ok")
    progress(0.3)

    # ===== STEP 2: copy backup -> data =====
    shutil.copytree(backup_folder, data_folder)
    log("Folder backup disalin menjadi folder data baru.", "ok")
    progress(0.5)

    # ===== STEP 3: copy database dari data_old (kecuali yang dikecualikan) =====
    items = [
        i for i in os.listdir(data_old)
        if os.path.isdir(os.path.join(data_old, i)) and i not in FOLDER_DIKECUALIKAN
    ]
    total = len(items) or 1
    for idx, item in enumerate(items, start=1):
        shutil.copytree(
            os.path.join(data_old, item),
            os.path.join(data_folder, item),
            dirs_exist_ok=True,
        )
        log(f"Database '{item}' disalin ke folder data.", "ok")
        progress(0.5 + 0.4 * (idx / total))

    # ===== STEP 4: timpa ibdata1 =====
    shutil.copy2(
        os.path.join(data_old, "ibdata1"),
        os.path.join(data_folder, "ibdata1"),
    )
    log("File ibdata1 dari data_old menimpa ibdata1 di folder data.", "ok")
    progress(1.0)

    log("Selesai! Silakan start MySQL di XAMPP Control Panel.", "ok")
    log(f"Catatan: {data_old} TIDAK dihapus (cadangan). Hapus manual bila MySQL normal.", "info")
    return data_old
