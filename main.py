from tkinter import *
from ttkbootstrap.constants import *
import ttkbootstrap as tb

from pages.dashboard import DashboardPage
from pages.saved_builds import SavedBuildsPage
from pages.settings_page import SettingsPage
from pages.compare_parts import ComparePartsPage
from database import db_innit, get_product_by_id, get_part_details


class PCBuilderApp(tb.Window):
    def __init__(self):
        super().__init__(themename="solar")
        self.title("Custom PC-Builder App")
        self.geometry("1440x950")
        db_innit()
        
        self.current_build_id = None
        self.selected_parts = {
            "CPU": None,
            "GPU": None,
            "Motherboard": None,
            "RAM": None,
            "Storage": None,
            "PSU": None,
            "Case": None,
            "Cooling": None,
        }

        self.pages = {}

        # styling for btns
        tb.Style().configure('My.solar.Outline.TButton', font=('Helvetica', 12, "bold"))
        tb.Style().configure('My.warning.Outline.TButton', font=('Helvetica', 12, "bold"))

        self.build_sidebar()
        self.build_page_container()
        self.create_pages()
        self.show_page("Dashboard")

    # ======================================================================SIDEBAR========================================================================================
    def build_sidebar(self):
        self.sidebar = tb.Frame(padding=20)
        self.sidebar.grid(row=0, column=0, sticky="ns")

        tb.Label(self.sidebar, text="⚙ PC Builder", font=("Helvetica", 30, "bold")).pack(pady=(0, 30))

        PAGE_NAMES = ["Dashboard", "Saved Builds", "Compare Parts", "Settings"]
        for name in PAGE_NAMES:
            tb.Button(self.sidebar, text=name, width=28, style="My.solar.Outline.TButton", command=lambda n=name: self.show_page(n)).pack(pady=10)

        tb.Label(self.sidebar, text="Build Completion", font=("Helvetica", 12, "bold")).pack(anchor="center", pady=(25, 7))

        self.meter = tb.Meter(self.sidebar,
                         amountused=0,
                         amounttotal=8,
                         metersize=180,
                         stripethickness=45,
                         padding=10,
                         bootstyle="default",
                         metertype="full",
                         textright="/ 8 parts")
        self.meter.pack()

        self.power_usage = tb.Label(self.sidebar, text="⚡ Estimated Power Usage: 0W ⚡", font=("Helvetica", 12, "bold"))
        self.power_usage.pack(pady=25)

        self.build_price = tb.Label(self.sidebar, text="Current Build Price: 0$", font=("Helvetica", 12, "bold"))
        self.build_price.pack()

    # ======================================================================= PAGE CONTAINER ====================================================================
    def build_page_container(self):
        self.page_frame = tb.Frame(self, padding=20)
        self.page_frame.grid(row=0, column=1, sticky="nsew")

    # ===================================================================== CREATE DA PAGES =======================================================================
    def create_pages(self):
        self.pages["Dashboard"] = DashboardPage(self.page_frame, self)
        self.pages["Compare Parts"] = ComparePartsPage(self.page_frame, self)
        self.pages["Saved Builds"] = SavedBuildsPage(self.page_frame, self)
        self.pages["Settings"] = SettingsPage(self.page_frame, self)

    # ===================================================================== SWITCH PAGES =======================================================================
    def show_page(self, name):
        for page in self.pages.values():
            page.grid_forget()

        if name == "Saved Builds":
            self.pages["Saved Builds"].load_builds()

        self.pages[name].grid(row=0, column=0, sticky="nsew")
    # ==================================================================METER CALCS================================================================
    def calc_completion_meter(self):
        sum_parts = sum([1 for value in self.selected_parts.values() if value is not None])
        self.meter.configure(amountused=sum_parts)

    # ==================================================================POWER USAGE CALCS================================================================
    def calc_power_usage(self):
        total_tdp = 0

        cpu_id = self.selected_parts["CPU"]
        if cpu_id:
            cpu = get_part_details("CPU", cpu_id)
            total_tdp += cpu["tdp"]

        gpu_id = self.selected_parts["GPU"]
        if gpu_id:
            gpu = get_part_details("GPU", gpu_id)
            total_tdp += gpu["tdp"]

        if cpu_id or gpu_id:
            extra = 150  
            total_tdp += extra

        self.power_usage.config(text=f"⚡ Estimated Power Usage: {total_tdp}W ⚡")

        return total_tdp


    # ===============================================================TOTAL PRICE CALCS===============================================================
    def calc_total_price(self):
        total = 0

        for pid in self.selected_parts.values():
            if pid:
                product = get_product_by_id(pid)
                total += product["price"]

        self.build_price.config(text=f"Current Build Price: {total:.2f} $")
        return total
        # =============================================================Check Compatabilityy logic============================================================
    def check_compatibility(self):
        results = []
        
        cpu_id = self.selected_parts["CPU"]
        mobo_id = self.selected_parts["Motherboard"]
        ram_id = self.selected_parts["RAM"]
        gpu_id = self.selected_parts["GPU"]
        psu_id = self.selected_parts["PSU"]
        case_id = self.selected_parts["Case"]
        cooling_id = self.selected_parts["Cooling"]

        if cpu_id and mobo_id:
            cpu = get_part_details("CPU", cpu_id)
            mobo = get_part_details("Motherboard", mobo_id)

            information =  f"{cpu['socket']} vs {mobo['socket']}"
            results.append(("CPU and Motherboard socket match", 
                            cpu["socket"] == mobo["socket"], information))

        if ram_id and mobo_id:
            ram = get_part_details("RAM", ram_id)
            mobo = get_part_details("Motherboard", mobo_id)

            information =  f"{ram["ram_type"]} vs {mobo["ram_type"]}"
            results.append(("RAM is compatible with motherboard", 
                            ram["ram_type"] == mobo["ram_type"], information))

        if psu_id and cpu_id and gpu_id:
            psu = get_part_details("PSU", psu_id)
            cpu = get_part_details("CPU", cpu_id)
            gpu = get_part_details("GPU", gpu_id)

            required = cpu["tdp"] + gpu["tdp"] + 150
            information =  f"{psu["wattage"]}W vs {required}W"

            results.append(("PSU wattage sufficient", 
                            psu["wattage"] >= required, information))

        if gpu_id and case_id:
            gpu = get_part_details("GPU", gpu_id)
            case = get_part_details("Case", case_id)

            information =   f"{gpu['length_mm']}mm GPU vs {case['max_gpu_length_mm']}mm case space"
            results.append(("GPU fits in case", 
                            gpu["length_mm"] <= case["max_gpu_length_mm"], information))

        if cooling_id and case_id:
            cooler = get_part_details("Cooling", cooling_id)
            case = get_part_details("Case", case_id)
            information =  f"{cooler['height_mm']}mm cooler vs {case['max_cooler_height_mm']}mm max for case"

            results.append(("CPU cooler fits in case", 
                            cooler["height_mm"] <= case["max_cooler_height_mm"], information))

        return results



if __name__ == "__main__":
    app = PCBuilderApp()
    app.mainloop()
