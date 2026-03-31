from tkinter import *
import ttkbootstrap as tb
from ttkbootstrap.dialogs import Messagebox, Querybox
# from PIL import Image, ImageTk #Add images if i have time :/
from database import get_products_by_type, get_product_by_id, get_part_details, save_build_to_db, update_build_in_db
from formatters import format_value

class DashboardPage(tb.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app

        tb.Label(self, text="Select Your Components", font=("Helvetica", 30, "bold")).grid(row=0, column=0, sticky="nw")
        tb.Separator(self).grid(row=1, column=0, pady=10, sticky='ew')

        # ================================================================== COMPAT CHECK ====================================================================
        comp = tb.Labelframe(self, text="Compatibility Check", padding=20)
        comp.grid(row=3, column=0, pady=20, sticky="nwse")


        self.compat_labels = {}
        self.checks = [
            "CPU and Motherboard socket match",
            "RAM is compatible with motherboard",
            "PSU wattage sufficient",
            "GPU fits in case",
            "CPU cooler fits in case",
        ]

        for c in self.checks:
            lbl = tb.Label(comp, text=f"✔ {c}", font=("Helvetica", 13), foreground="lightgreen")
            lbl.pack(pady=2, anchor="w")
            self.compat_labels[c] = lbl

        # =================================================================== SAVE BTN ======================================================================
        tb.Button(self, text="Save Build", width=40, style="My.warning.Outline.TButton", command=self.save_build_btn).grid(row=4, column=0)

        # =================================================== PARTS LIST TO DA RIGHT AND TREEVIEW ======================================================
        parts_frame = tb.Frame(self)
        parts_frame.grid(row=0, column=1, rowspan=5, sticky="N")

        self.parts_title = tb.Label(parts_frame, text="Parts List", font=("Helvetica", 28, "bold"))
        self.parts_title.pack(anchor="center", pady=(0, 15))

        parts_container = tb.Frame(parts_frame)
        parts_container.pack(fill="both")

        items_frame = tb.Frame(parts_container)
        items_frame.pack(side="left", fill="both", padx=(20, 0))

        self.items_list = tb.Treeview(items_frame, columns=("brand", "model", "price"), show="headings", height=44,)
        self.items_list.pack(fill="both")

        style = tb.Style()

        # ==============================================================TREEVIEW STYLINGG==============================================================
        style.configure("Treeview", font=("Helvetica", 8))
        style.configure("Treeview.Heading", font=("Helvetica", 14, "bold"))

        self.items_list.heading("brand", text="Brand")
        self.items_list.heading("model", text="Model")
        self.items_list.heading("price", text="Price")

        self.items_list.column("brand", width=70, anchor="center")
        self.items_list.column("model", width=160, anchor="center")
        self.items_list.column("price", width=70, anchor="center")

        # ==============================================================SELECT DELETE DETAILS BUTTONS==============================================================
        btn_frame = tb.Frame(parts_frame)
        btn_frame.pack(pady=(20, 0))

        tb.Button(btn_frame, text="Select", style="My.warning.Outline.TButton", width=13, command=self.select_part_btn).grid(row=0, column=0, padx=(20, 20))
        tb.Button(btn_frame, text="Details", style="My.warning.Outline.TButton", width=13, command=self.view_details_btn).grid(row=0, column=1)
    # =================================================================== cards frame===================================================================
        self.cards_frame = tb.Frame(self)
        self.cards_frame.grid(row=2, column=0, pady=20, sticky="n")

        self.card_labels = {}
        self.card_buttons = {}

        self.create_cards()
        self.update_cards() 
    # =================================================================== load cards ===================================================================
    def create_cards(self):
        col = 1
        row = 1

        for part_type in self.app.selected_parts.keys():

            if col > 3:
                col = 1
                row += 1

            card = tb.Frame(self.cards_frame, padding=(30,20), bootstyle="dark")
            card.grid(row=row, column=col, sticky="nsew", padx=12, pady=12)

            tb.Label(card, text=part_type, font=("Helvetica",16,"bold")).pack(pady=(0,10))

            lbl = tb.Label(card, text="Not Selected", font=("Helvetica",9,"bold"), foreground="#a0ffcc", wraplength=150, justify="center")
            lbl.pack(pady=(0,10))

            btn = tb.Button(card, text="Choose", bootstyle="primary-outline", width=20, command=lambda c=part_type: self.load_parts(c))
            btn.pack()

            self.card_labels[part_type] = lbl
            self.card_buttons[part_type] = btn

            col += 1

    def update_cards(self):
        for part_type, pid in self.app.selected_parts.items():

            lbl = self.card_labels[part_type]
            btn = self.card_buttons[part_type]

            if pid is None:
                lbl.config(text="Not Selected")
                btn.config(text="Choose", bootstyle="primary-outline", command=lambda c=part_type: self.load_parts(c))
            else:
                product = get_product_by_id(pid)
                lbl.config(text=f"{product['brand']} {product['model']}: {int(product['price'])}$")
                btn.config(text="Remove", bootstyle="warning-outline", command=lambda c=part_type: self.remove_part_btn(c))


    # =================================================================== Details popup ===================================================================
    def show_details_popup(self, product):
        # print(dict(get_part_details(product["type"], product["id"])))
        win = tb.Toplevel(self)
        win.title(f"{product['brand']} {product['model']}")
        win.geometry("400x400")

        tb.Label(win, text=f"Brand: {product['brand']}", font=("Helvetica", 14)).pack(pady=5)
        tb.Label(win, text=f"Model: {product['model']}", font=("Helvetica", 14)).pack(pady=5)
        tb.Label(win, text=f"Price: {product['price']:.2f} $", font=("Helvetica", 14)).pack(pady=5)

        details = get_part_details(product["type"], product["id"])

        for name, value in dict(details).items():
            # print(name, value)
            
            if name == "product_id":
                continue

            formatted = format_value(name, value)

            tb.Label(win, text=f"{name}: {formatted}").pack()

        tb.Button(win, text="Close", command=win.destroy).pack(pady=10)

    # ==============================================================Load and delete parts in treeview==============================================================
    def load_parts(self, category):
        self.items_list.delete(*self.items_list.get_children()) 

        items = get_products_by_type(category)
        for item in items:
            self.items_list.insert("", END, iid=item['id'], values=(item['brand'], item['model'], f"{item['price']:.2f} $"))
            # print(dict(item))

        self.parts_title.config(text=f"{category}s")

    # ===============================================================Get items from treeview selected=================================================================
    def get_selected_product_id(self):
        selected = self.items_list.focus()
        if selected:
            return int(selected) 
        return None
    
    # ================================================================== MSG BOXES =================================================================
    def no_selected_part_msg(self):
        Messagebox.show_info("No selected part!\nPlease select a part first.")
    
    # ==================================================================BTNS LOGIC =================================================================
    def save_build_btn(self):
        if not any(self.app.selected_parts.values()):
            Messagebox.show_info("Your build is empty! Select at least one part.")
            return

        parts = self.app.selected_parts.values()

        if self.app.current_build_id:
            update_build_in_db(self.app.current_build_id, parts)
        else:
            name = Querybox.get_string("Enter a name for your build:")
            if not name:
                return
            
            save_build_to_db(name, parts)

        self.app.current_build_id = None

        Messagebox.ok("Build saved successfully!")

        self.app.selected_parts = {part: None for part in self.app.selected_parts}

        self.update_cards()
        self.app.calc_completion_meter()
        self.app.calc_total_price()
        self.app.calc_power_usage()
        self.load_default_compatability()


    def view_details_btn(self):
        pid = self.get_selected_product_id()

        if pid:
            product = get_product_by_id(pid)
            # print(pid)
            # print(dict(product))
            self.show_details_popup(product)
            return
        
        self.no_selected_part_msg()
        return

    def select_part_btn(self):
        pid = self.get_selected_product_id()

        if pid:
            product = get_product_by_id(pid)
            # print(pid)
            # print(dict(product))
            self.app.selected_parts[product["type"]] = product["id"]

            self.update_cards()
            self.update_compatibility_ui()
            self.app.calc_completion_meter()
            self.app.calc_total_price()
            self.app.calc_power_usage()
            return
        
        self.no_selected_part_msg()
        return

    def remove_part_btn(self, part_type):
        self.app.selected_parts[part_type] = None

        self.update_cards()
        self.update_compatibility_ui()
        self.app.calc_completion_meter()
        self.app.calc_total_price()
        self.app.calc_power_usage()

    # ================================================================== COMPAT CHECK UI update =================================================================
    def update_compatibility_ui(self):
        results = self.app.check_compatibility()

        for text, value, info in results:

            label = self.compat_labels[text]

            if value:
                label.config(text=f"✔ {text}", foreground="lightgreen")
            else:
                label.config(text=f"✘ {text} -> {info}", foreground="red")


    def load_default_compatability(self):
        for text in self.checks:
            label = self.compat_labels[text]
            label.config(text=f"✔ {text}", foreground="lightgreen")