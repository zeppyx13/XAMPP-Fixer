"""GUI modern untuk perbaikan XAMPP MySQL (CustomTkinter)."""

import threading
from tkinter import filedialog

import customtkinter as ctk

import config
import core

# warna log per level
LOG_COLORS = {
    "info": "#9aa0a6",
    "ok": "#2ecc71",
    "error": "#e74c3c",
}


class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.cfg = config.load()
        ctk.set_appearance_mode(self.cfg["appearance"])
        ctk.set_default_color_theme("blue")

        self.title("FixXampp — MySQL Repair")
        self.geometry("760x620")
        self.minsize(680, 560)

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(4, weight=1)  # log box mengembang

        self._build_header()
        self._build_path_row()
        self._build_status_card()
        self._build_action_row()
        self._build_log_box()

        self.refresh_validation()

    # ---------- builders ----------
    def _build_header(self):
        bar = ctk.CTkFrame(self, fg_color="transparent")
        bar.grid(row=0, column=0, sticky="ew", padx=20, pady=(20, 10))
        bar.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            bar, text="🛠  FixXampp",
            font=ctk.CTkFont(size=26, weight="bold"),
        ).grid(row=0, column=0, sticky="w")
        ctk.CTkLabel(
            bar, text="Perbaiki MySQL XAMPP yang gagal start",
            font=ctk.CTkFont(size=13), text_color="#9aa0a6",
        ).grid(row=1, column=0, sticky="w")

        self.mode_switch = ctk.CTkSwitch(
            bar, text="Light", command=self.toggle_mode,
        )
        if self.cfg["appearance"] == "light":
            self.mode_switch.select()
        self.mode_switch.grid(row=0, column=1, rowspan=2, sticky="e")

    def _build_path_row(self):
        frame = ctk.CTkFrame(self)
        frame.grid(row=1, column=0, sticky="ew", padx=20, pady=10)
        frame.grid_columnconfigure(0, weight=1)

        self.path_var = ctk.StringVar(value=self.cfg["mysql_path"])
        self.path_entry = ctk.CTkEntry(
            frame, textvariable=self.path_var,
            placeholder_text=r"Path folder mysql (mis. F:\xampp75\mysql)",
            height=40,
        )
        self.path_entry.grid(row=0, column=0, sticky="ew", padx=(12, 8), pady=12)
        self.path_entry.bind("<KeyRelease>", lambda _e: self.refresh_validation())

        ctk.CTkButton(
            frame, text="Browse", width=110, height=40, command=self.browse,
        ).grid(row=0, column=1, padx=(0, 12), pady=12)

    def _build_status_card(self):
        self.status_card = ctk.CTkFrame(self)
        self.status_card.grid(row=2, column=0, sticky="ew", padx=20, pady=10)
        self.status_card.grid_columnconfigure((0, 1), weight=1)

        ctk.CTkLabel(
            self.status_card, text="Status Folder",
            font=ctk.CTkFont(size=14, weight="bold"),
        ).grid(row=0, column=0, columnspan=2, sticky="w", padx=14, pady=(12, 6))

        self.check_labels = {}
        labels = ["Folder mysql", "Folder data", "Folder backup", "File ibdata1"]
        for i, label in enumerate(labels):
            lbl = ctk.CTkLabel(self.status_card, text=f"•  {label}", anchor="w")
            lbl.grid(row=1 + i // 2, column=i % 2, sticky="ew", padx=14, pady=4)
            self.check_labels[label] = lbl

        # padding bawah
        ctk.CTkLabel(self.status_card, text="").grid(row=3, column=0, pady=2)

    def _build_action_row(self):
        frame = ctk.CTkFrame(self, fg_color="transparent")
        frame.grid(row=3, column=0, sticky="ew", padx=20, pady=(0, 6))
        frame.grid_columnconfigure(0, weight=1)

        self.run_btn = ctk.CTkButton(
            frame, text="Perbaiki MySQL", height=46,
            font=ctk.CTkFont(size=15, weight="bold"),
            command=self.on_run,
        )
        self.run_btn.grid(row=0, column=0, sticky="ew")

        self.progress = ctk.CTkProgressBar(frame, height=12)
        self.progress.set(0)
        self.progress.grid(row=1, column=0, sticky="ew", pady=(10, 0))

    def _build_log_box(self):
        self.log_box = ctk.CTkTextbox(
            self, font=ctk.CTkFont(family="Consolas", size=12),
        )
        self.log_box.grid(row=4, column=0, sticky="nsew", padx=20, pady=(6, 20))
        self.log_box.configure(state="disabled")
        for level, color in LOG_COLORS.items():
            self.log_box.tag_config(level, foreground=color)

    # ---------- actions ----------
    def toggle_mode(self):
        mode = "light" if self.mode_switch.get() else "dark"
        ctk.set_appearance_mode(mode)
        config.save(appearance=mode)

    def browse(self):
        folder = filedialog.askdirectory(title="Pilih folder mysql XAMPP")
        if folder:
            self.path_var.set(folder.replace("/", "\\"))
            self.refresh_validation()

    def refresh_validation(self):
        path = self.path_var.get().strip()
        all_ok = True
        for label, ok in core.validate(path):
            mark = "✅" if ok else "❌"
            color = LOG_COLORS["ok"] if ok else LOG_COLORS["error"]
            self.check_labels[label].configure(text=f"{mark}  {label}", text_color=color)
            all_ok = all_ok and ok
        self.run_btn.configure(state="normal" if all_ok else "disabled")
        return all_ok

    def log(self, msg, level="info"):
        self.log_box.configure(state="normal")
        self.log_box.insert("end", msg + "\n", level)
        self.log_box.see("end")
        self.log_box.configure(state="disabled")

    def set_progress(self, value):
        self.progress.set(value)

    def on_run(self):
        path = self.path_var.get().strip()
        config.save(mysql_path=path)

        dialog = ctk.CTkInputDialog(
            title="Konfirmasi",
            text="PASTIKAN MySQL di XAMPP sudah STOP!\nKetik 'ya' untuk lanjut:",
        )
        if (dialog.get_input() or "").strip().lower() != "ya":
            self.log("Dibatalkan oleh user.", "info")
            return

        self.run_btn.configure(state="disabled", text="Memproses...")
        self.progress.set(0)
        threading.Thread(target=self._worker, args=(path,), daemon=True).start()

    def _worker(self, path):
        try:
            core.repair(
                path,
                log=lambda m, lvl="info": self.after(0, self.log, m, lvl),
                progress=lambda v: self.after(0, self.set_progress, v),
            )
        except core.RepairError as e:
            self.after(0, self.log, f"[ERROR] {e}", "error")
        except Exception as e:  # noqa: BLE001 - tampilkan semua error ke user
            self.after(0, self.log, f"[ERROR] {e}", "error")
        finally:
            self.after(0, self._reset_button)

    def _reset_button(self):
        self.refresh_validation()
        self.run_btn.configure(text="Perbaiki MySQL")


def main():
    App().mainloop()


if __name__ == "__main__":
    main()
