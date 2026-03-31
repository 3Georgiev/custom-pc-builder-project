from tkinter import *
import ttkbootstrap as tb


class ComparePartsPage(tb.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app

        tb.Label(self, text="Compare Parts", font=("Helvetica", 30, "bold")).pack(anchor="w")

        tb.Separator(self).pack(fill="x", pady=10)

        self.category_label = tb.Label(self, text="Soon... :(", font=("Helvetica", 20))
        self.category_label.pack(anchor="w", pady=(10, 20))

    def load_category(self, category):
        self.category_label.config(text=f"Browsing: {category}")
