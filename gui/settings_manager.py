"""
=========================================================
ALIS Settings Manager
=========================================================
Stores and loads user preferences.
"""

import copy
import json
from pathlib import Path
import os


class SettingsManager:

    DEFAULT_SETTINGS = {

        "theme": "System",

        "theme_preset": "Default",

        "font_family": "Segoe UI",

        "font_size": 14,


        "custom_colors": {

            "text": None,

            "background": None,

            "surface": None,

            "user_bubble": None,

            "assistant_bubble": None,

            "button": None,

            "button_hover": None,

            "accent": None
        }
    }

    def __init__(self):

        appdata = Path(
            os.getenv("LOCALAPPDATA")
        )

        self.config_folder = (
            appdata
            / "ALIS"
        )

        self.config_folder.mkdir(
            parents=True,
            exist_ok=True
        )

        self.settings_file = (
            self.config_folder
            / "settings.json"
        )

        self.settings = {}

        self.load()

    # =====================================================
    # Load
    # =====================================================

    def load(self):

        if self.settings_file.exists():

            try:

                with open(
                    self.settings_file,
                    "r",
                    encoding="utf-8"
                ) as file:

                    self.settings = json.load(file)

            except Exception:

                self.settings = copy.deepcopy(self.DEFAULT_SETTINGS)

                self.save()

        else:

            self.settings = copy.deepcopy(self.DEFAULT_SETTINGS)

            self.save()

        self.merge_defaults()

    # =====================================================
    # Save
    # =====================================================

    def save(self):

        with open(
            self.settings_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                self.settings,
                file,
                indent=4
            )

    # =====================================================
    # Merge Missing Keys
    # =====================================================

    def merge_defaults(self):

        for key, value in self.DEFAULT_SETTINGS.items():

            if key not in self.settings:

                if isinstance(value, dict):

                    self.settings[key] = copy.deepcopy(value)

                else:

                    self.settings[key] = value

        colors = self.settings.get("custom_colors", {})

        for key, value in self.DEFAULT_SETTINGS["custom_colors"].items():

            colors.setdefault(key, value)

        self.settings["custom_colors"] = colors

        self.save()

    # =====================================================
    # Generic Settings
    # =====================================================

    def get(self, key):

        return self.settings.get(
            key,
            self.DEFAULT_SETTINGS.get(key)
        )

    def set(self, key, value):

        self.settings[key] = value

        self.save()

    # =====================================================
    # Theme Colors
    # =====================================================

    def get_color(self, key):

        return self.settings.get(
            "custom_colors",
            {}
        ).get(key)

    def set_color(self, key, value):

        self.settings[
            "custom_colors"
        ][key] = value

        self.save()

    def reset_colors(self):

        self.settings["custom_colors"] = (
            self.DEFAULT_SETTINGS[
                "custom_colors"
            ].copy()
        )

        self.save()

    # =====================================================
    # Reset Everything
    # =====================================================

    def reset(self):

        self.settings = copy.deepcopy(self.DEFAULT_SETTINGS)

        self.save()