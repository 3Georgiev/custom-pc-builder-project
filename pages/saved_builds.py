from tkinter import *
import ttkbootstrap as tb
from database import get_all_builds, get_parts_for_build, delete_build

class SavedBuildsPage(tb.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app

        tb.Label(self, text="Saved Builds", font=("Helvetica", 30, "bold")).pack(anchor="w", pady=(0, 10))
        tb.Separator(self).pack(fill="x", pady=(0, 20)) 

        # ================================================= MAIN CONTAINER =================================================
        container = tb.Frame(self)
        container.pack(fill="both")

        # ================================================= LEFT SIDE PANEL =================================================
        left_frame = tb.Frame(container)
        left_frame.grid(row=0, column=0, sticky="nsew", padx=10)

        self.list = tb.Treeview(left_frame, columns=("name", "date"), show="headings", height=24)
        self.list.heading("name", text="Build Name")
        self.list.heading("date", text="Created At")

        self.list.column("name", width=250, anchor="center")
        self.list.column("date", width=200, anchor="center")

        self.list.pack(fill="both")

        self.list.bind("<<TreeviewSelect>>", lambda e: self.show_build_details())

        #================================ Buttons under list================================================================
        btn_frame = tb.Frame(left_frame)
        btn_frame.pack(pady=15)

        tb.Button(btn_frame, text="Load Into Dashboard", width=20,
                  style="My.solar.Outline.TButton",
                  command=self.load_into_dashboard).grid(row=0, column=0, padx=10)

        tb.Button(btn_frame, text="Delete Build", width=20,
                  style="My.warning.Outline.TButton",
                  command=self.delete_build).grid(row=0, column=1, padx=10)

        # ================= RIGHT SIDE (DETAILS PANEL) =================
        right_container = tb.Frame(container)
        right_container.grid(row=0, column=1, sticky="nsew", padx=10)

        tb.Label(right_container, text="Build Details",
                 font=("Helvetica", 20, "bold")).pack(anchor="w", pady=(0, 10))

        self.details_frame = tb.Frame(right_container)
        self.details_frame.pack(fill="both")

    # ==================================================== LOAD DATA =====================================================================================================
    def load_builds(self):
        self.list.delete(*self.list.get_children())
        builds = get_all_builds()
        for b in builds:
            self.list.insert("", END, iid=b["id"], values=(b["name"], b["created_at"]))


    def get_selected_build_id(self):
        selected = self.list.focus()
        return int(selected) if selected else None


    # ================================================= DETAILS PANEL =================================================
    def show_build_details(self):
        build_id = self.get_selected_build_id()
        if not build_id:
            return

        parts = get_parts_for_build(build_id)

        for w in self.details_frame.winfo_children():
            w.destroy()

        for p in parts:
            tb.Label(self.details_frame,
                     text=f"{p['type']}: {p['brand']} {p['model']}",
                     font=("Helvetica", 12)).pack(anchor="w", pady=3)


    # ================================================= DELETE =================================================
    def delete_build(self):
        build_id = self.get_selected_build_id()
        if not build_id:
            return
        
        delete_build(build_id)
        self.load_builds()

        for w in self.details_frame.winfo_children():
            w.destroy()


    # ================================================= LOAD INTO DASHBOARD =================================================
    def load_into_dashboard(self):
        build_id = self.get_selected_build_id()
        if not build_id:
            return
        
        self.app.current_build_id = build_id
        parts = get_parts_for_build(build_id)

        for k in self.app.selected_parts.keys():
            self.app.selected_parts[k] = None

        for p in parts:
            self.app.selected_parts[p["type"]] = p["product_id"]

        dashboard = self.app.pages["Dashboard"]
        dashboard.update_cards()
        dashboard.update_compatibility_ui()
        self.app.calc_completion_meter()
        self.app.calc_total_price()
        self.app.calc_power_usage()

        self.app.show_page("Dashboard")
