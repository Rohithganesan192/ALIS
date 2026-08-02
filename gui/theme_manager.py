"""
=========================================================
ALIS Theme Manager
=========================================================
Centralized Theme & Color Manager
"""

import customtkinter as ctk


class ThemeManager:
    
    THEMES = [
        "Light",
        "Dark",
        "System",
        "High Contrast"
    ]

    PRESETS = [
            "Default",
            "Ocean Blue",
            "Emerald",
            "Dracula",
            "Midnight"
    ]

    PRESET_COLORS = {

        "Default": {},

        "Ocean Blue": {

            "accent": "#2196F3",
            "button": "#1976D2",
            "button_hover": "#1565C0"

        },

        "Emerald": {

             "accent": "#2E7D32",
            "button": "#388E3C",
            "button_hover": "#1B5E20"

        },

        "Dracula": {

             "background": "#282A36",
            "surface": "#44475A",
            "text": "#F8F8F2",

            "user_bubble": "#BD93F9",
            "assistant_bubble": "#3B3D4A",

            "button": "#BD93F9",
            "button_hover": "#A06CD5",

            "accent": "#BD93F9"

        },

        "Midnight": {

            "background": "#0F172A",
            "surface": "#1E293B",
            "text": "#F8FAFC",

            "user_bubble": "#2563EB",
            "assistant_bubble": "#334155",

            "button": "#0284C7",
            "button_hover": "#0369A1",

            "accent": "#38BDF8"

        }

    }

    COLORS = {

        "Light": {

            "background": "#EBEBEB",
            "surface": "#FFFFFF",
            "text": "#000000",

            "user_bubble": "#2F80ED",
            "assistant_bubble": "#F7F7F7",

            "button": "#1F6AA5",
            "button_hover": "#144870",

            "accent": "#2F80ED"

        },

        "Dark": {

            "background": "#202020",
            "surface": "#2B2B2B",
            "text": "#FFFFFF",

            "user_bubble": "#2563EB",
            "assistant_bubble": "#363636",

            "button": "#2563EB",
            "button_hover": "#1D4ED8",

            "accent": "#2563EB"

        },

        "High Contrast": {

            "background": "#000000",
            "surface": "#000000",
            "text": "#FFFFFF",

            "user_bubble": "#FFFF00",
            "assistant_bubble": "#000000",

            "button": "#FFFF00",
            "button_hover": "#FFD400",

            "accent": "#00FFFF"

        }

    }
    

    def __init__(self, settings):

        self.settings = settings

        self.colors = {}

        self.apply()

    # =====================================================

    def apply(self):

        appearance = self.settings.get("theme")

        if appearance == "System":

            ctk.set_appearance_mode("System")

            current = ctk.get_appearance_mode()

        elif appearance == "High Contrast":

            ctk.set_appearance_mode("Dark")

            current = "High Contrast"

        else:

            ctk.set_appearance_mode(appearance)

            current = appearance

        if current == "System":

            current = ctk.get_appearance_mode()

        if current == "Light":

            self.colors = self.COLORS["Light"].copy()

        elif current == "Dark":

            self.colors = self.COLORS["Dark"].copy()

        else:

            self.colors = self.COLORS["High Contrast"].copy()

        # --------------------------------------------
        # Apply Theme Preset
        # --------------------------------------------

        preset = self.settings.get("theme_preset")

        if preset in self.PRESET_COLORS:

            for key, value in self.PRESET_COLORS[preset].items():

                self.colors[key] = value

        # --------------------------------------------
        # Apply User Custom Colours
        # (Highest Priority)
        # --------------------------------------------

        custom = self.settings.get("custom_colors")

        if isinstance(custom, dict):

            for key, value in custom.items():

                if value not in (None, ""):

                    self.colors[key] = value


    # =====================================================

    def get_color(self, key):

        return self.colors.get(key, "#FFFFFF")

    # =====================================================

    def set_theme(self, theme):

        if theme not in self.THEMES:
            return

        self.settings.set(
            "theme",
            theme
        )

        self.apply()

    # =====================================================

    def set_custom_color(self, key, value):

        self.settings.set_color(
            key,
            value
        )

        self.apply()

    # =====================================================

    def reset_custom_colors(self):

        self.settings.reset_colors()

        self.apply()

    # =====================================================

    def get_themes(self):

        return self.THEMES

    # =====================================================

    def get_presets(self):

        return self.PRESETS
    
    # =====================================================

    def get_current_theme(self):

        return self.settings.get("theme")

    # =====================================================

    def get_current_preset(self):

        return self.settings.get("theme_preset")

    # =====================================================

    def set_preset(self, preset):

        if preset not in self.PRESETS:
            return

        self.settings.set(
            "theme_preset",
            preset
        )

        self.apply()

    # =====================================================

    def get_all_colors(self):

        return self.colors.copy()

    # =====================================================

    def refresh(self):

        self.apply()