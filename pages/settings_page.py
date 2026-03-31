import ttkbootstrap as tb
from ttkbootstrap.constants import *
from ttkbootstrap.dialogs import Messagebox
from database import delete_all_builds

class SettingsPage(tb.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app

        tb.Label(self, text="Settings", font=("Helvetica", 30, "bold")).pack(anchor="w", pady=(0, 10))
        tb.Separator(self).pack(fill="x", pady=10)

        # ========================================= THEME SECTION ===========================================================
        theme_frame = tb.Labelframe(self, text="Theme", padding=15)
        theme_frame.pack(fill="x", pady=15)

        tb.Label(theme_frame, text="Dark Themes:", font=("Helvetica", 12, "bold")).pack(anchor="w", pady=(0, 4))

        dark_themes = ["solar", "cyborg", "superhero", "darkly", "vapor"]
        self.theme_var = tb.StringVar(value=app.style.theme.name)

        for th in dark_themes:
            tb.Radiobutton(theme_frame, text=th.capitalize(),
                           variable=self.theme_var, value=th,
                           command=self.change_theme).pack(anchor="w")

        tb.Label(theme_frame, text="Light Themes:", font=("Helvetica", 12, "bold")).pack(anchor="w", pady=(10, 4))

        light_themes = ["flatly", "litera", "lumen", "sandstone", "journal"]

        for th in light_themes:
            tb.Radiobutton(theme_frame, text=th.capitalize(),
                           variable=self.theme_var, value=th,
                           command=self.change_theme).pack(anchor="w")

        # =================================== DELETE BUILDS SECTION =====================================================
        delete_frame = tb.Labelframe(self, text="Build Data", padding=15)
        delete_frame.pack(fill="x", pady=15)

        tb.Button(delete_frame, text="Delete ALL Saved Builds",
                  style="My.warning.Outline.TButton",
                  command=self.confirm_delete_builds).pack(anchor="w")


    def change_theme(self):
        theme = self.theme_var.get()
        self.app.style.theme_use(theme)


    def confirm_delete_builds(self):
        answer = Messagebox.yesno(
            "Are you sure?\n\nThis will delete ALL saved builds.",
            "Confirm Deletion"
        )

        if answer == "Yes":
            delete_all_builds()
            Messagebox.ok("All saved builds have been deleted.")
