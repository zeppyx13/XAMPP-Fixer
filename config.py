"""Simpan/baca config sederhana (path mysql terakhir)."""

import json
import os

CONFIG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json")
DEFAULT_PATH = r"F:\xampp75\mysql"


def load():
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        data = {}
    return {
        "mysql_path": data.get("mysql_path", DEFAULT_PATH),
        "appearance": data.get("appearance", "dark"),
    }


def save(mysql_path=None, appearance=None):
    data = load()
    if mysql_path is not None:
        data["mysql_path"] = mysql_path
    if appearance is not None:
        data["appearance"] = appearance
    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
