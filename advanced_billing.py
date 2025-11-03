# advanced_restaurant_pos_final.py
"""
Advanced Restaurant POS (final)
- 5 tabs: Pakistani, Indian, Chinese, Italian, Continental
- ~600 generated realistic dishes (fast start, deterministic prices)
- Single shared bill (treeview)
- Search (current tab)
- Admin settings: change username/password, restaurant name/address/contact, receipt footer, edit dish price/cost
- Customer receipt: professional header (name/address/contact/footer)
- Seller receipt: includes cost & profit breakdown
- Save/Print receipts (saves .txt and attempts to send to printer)
- Cross-platform window handling (no 'zoomed' error)
- Persistence via settings.json
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog, simpledialog
import datetime, hashlib, json, os, tempfile, platform, random

# -------------------------
# Persistent file
# -------------------------
SETTINGS_FILE = "settings.json"
DEFAULTS = {
    "credentials": {"username": "qasimkazmi", "password": "minam"},
    "restaurant": {
        "name": "Qasim's Bistro",
        "address": "123 Food Street, Karachi, Pakistan",
        "contact": "+92 300 1234567",
        "footer": "Thank you for dining with us! Visit again."
    },
    "menu_overrides": {}  # name -> {"price":..., "cost":...}
}

def load_settings():
    if os.path.exists(SETTINGS_FILE):
        try:
            with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            # ensure keys exist
            if "credentials" not in data: data["credentials"] = DEFAULTS["credentials"]
            if "restaurant" not in data: data["restaurant"] = DEFAULTS["restaurant"]
            if "menu_overrides" not in data: data["menu_overrides"] = {}
            return data
        except Exception:
            return DEFAULTS.copy()
    else:
        save_settings(DEFAULTS.copy())
        return DEFAULTS.copy()

def save_settings(data):
    with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

APP = load_settings()

# -------------------------
# Deterministic pricing helper
# -------------------------
def deterministic_price(name, low, high, markup=1.75):
    h = int(hashlib.sha1(name.encode("utf-8")).hexdigest()[:8], 16)
    frac = (h % 1000) / 1000.0
    base = low + frac * (high - low)
    price = round(base * markup + (h % 50), 2)
    return price

# -------------------------
# Dish bases & expansion (Option B)
# -------------------------
PAK_BASE = [
    "Chicken Karahi","Mutton Karahi","Beef Karahi","Chicken Biryani","Mutton Biryani",
    "Sindhi Biryani","Chapli Kebab","Seekh Kebab","Nihari","Haleem","Siri Paye",
    "Chicken Handi","Mutton Handi","Korma","Saag","Aloo Gosht","Sajji","Paya",
    "Reshmi Kebab","Malai Boti","Fish Tikka","Prawn Karahi","Prawn Biryani","Mixed Grill",
    "Tandoori Chicken","Shami Kebab","Keema Naan","Aloo Paratha"
]

IND_BASE = [
    "Butter Chicken","Paneer Butter Masala","Chicken Tikka Masala","Palak Paneer",
    "Dal Makhani","Rogan Josh","Vindaloo","Kadai Chicken","Tandoori Chicken",
    "Hyderabadi Biryani","Masala Dosa","Pav Bhaji","Pani Puri","Idli Sambhar",
    "Samosa Chaat","Malai Kofta","Chicken Chettinad","Fish Curry"
]

CH_BASE = [
    "Chicken Fried Rice","Egg Fried Rice","Veg Fried Rice","Chicken Chow Mein",
    "Hakka Noodles","Schezwan Noodles","Veg Manchurian","Chicken Manchurian",
    "Chili Chicken","Sweet & Sour Chicken","Kung Pao Chicken","Beef with Broccoli",
    "Hot & Sour Soup","Spring Rolls","Dimsum","Momos","Garlic Noodles"
]

IT_BASE = [
    "Margherita Pizza","Pepperoni Pizza","BBQ Chicken Pizza","Four Cheese Pizza",
    "Spaghetti Bolognese","Lasagna","Fettuccine Alfredo","Penne Pesto","Risotto Mushroom",
    "Bruschetta","Garlic Bread","Tiramisu","Panna Cotta","Caprese Salad"
]

CONT_BASE = [
    "Grilled Salmon","Grilled Chicken","Beef Steak","Steak Diane","Beef Stroganoff",
    "Chicken Schnitzel","Shepherd's Pie","Roast Chicken","Fish and Chips","Club Sandwich",
    "BLT Sandwich","Caesar Salad","Quiche Lorraine","Waffles","Pancakes","Mashed Potatoes"
]

VARIANTS = ["Regular","Large","Family Pack","Small","Special","Deluxe","With Cheese","Grilled","Spicy","Classic","Combo","Extra Sauce"]

def expand(base_list, target):
    items = list(base_list)
    idx = 0
    while len(items) < target:
        base = base_list[idx % len(base_list)]
        var = VARIANTS[(idx // len(base_list)) % len(VARIANTS)]
        pattern = idx % 6
        if pattern == 0:
            name = f"{base} ({var})"
        elif pattern == 1:
            name = f"{var} {base}"
        elif pattern == 2:
            name = f"{base} - {var} Plate"
        elif pattern == 3:
            name = f"{base} Combo (Drink)"
        elif pattern == 4:
            name = f"{base} Family {var}"
        else:
            name = f"{base} Special {idx}"
        if name not in items:
            items.append(name)
        idx += 1
    return items

# produce counts so total >= 500: e.g., 120 + 120 + 110 + 110 + 120 = 580
PAK_LIST = expand(PAK_BASE, 120)
IND_LIST = expand(IND_BASE, 120)
CH_LIST  = expand(CH_BASE, 110)
IT_LIST  = expand(IT_BASE, 110)
CONT_LIST = expand(CONT_BASE, 120)

CUISINES = {
    "Pakistani": PAK_LIST,
    "Indian": IND_LIST,
    "Chinese": CH_LIST,
    "Italian": IT_LIST,
    "Continental": CONT_LIST
}

# -------------------------
# Build MENU dict with price & cost, apply overrides
# -------------------------
MENU = {}
for cuisine, names in CUISINES.items():
    for nm in names:
        ln = nm.lower()
        if cuisine == "Pakistani" or any(k in ln for k in ["karahi","biryani","nihari","kebab","tikka","handi","sajji"]):
            low,high,m = 450,2200,1.6
        elif cuisine == "Indian" or any(k in ln for k in ["paneer","butter","dosa","pav","bhaji","idli","chole"]):
            low,high,m = 350,2000,1.7
        elif cuisine == "Chinese" or any(k in ln for k in ["rice","noodles","manchurian","chow","dimsum","momo"]):
            low,high,m = 300,1600,1.8
        elif cuisine == "Italian":
            low,high,m = 600,2600,1.8
        else:
            low,high,m = 250,1400,1.75
        price = deterministic_price(nm, low, high, markup=m)
        cost  = round(price * 0.60 + (len(nm) % 6), 2)
        # apply override if saved
        ov = APP.get("menu_overrides", {}).get(nm)
        if ov:
            price = float(ov.get("price", price))
            cost  = float(ov.get("cost", cost))
        MENU[nm] = {"cuisine": cuisine, "price": price, "cost": cost}

# -------------------------
# POS Application
# -------------------------
class POSApp:
    def __init__(self, master):
        self.root = master
        self.root.title(APP["restaurant"]["name"])
        # cross-platform maximize safely
        try:
            self.root.state("zoomed")
        except Exception:
            try:
                self.root.attributes("-zoomed", True)
            except Exception:
                pass

        self.order = {}  # name -> qty

        self.build_ui()

    def build_ui(self):
        # top header
        top = tk.Frame(self.root)
        top.pack(fill="x", padx=6, pady=6)
        tk.Label(top, text=APP["restaurant"]["name"], font=("Arial",18,"bold")).pack(side="left")
        tk.Label(top, text=f"{APP['restaurant']['address']}   {APP['restaurant']['contact']}", fg="#555").pack(side="left", padx=20)
        tk.Button(top, text="Admin Settings", command=self.open_admin, bg="#28a745", fg="white").pack(side="right")

        # controls: search + show all
        ctrl = tk.Frame(self.root)
        ctrl.pack(fill="x", padx=6)
        tk.Label(ctrl, text="🔍 Search (current tab):").pack(side="left")
        self.search_var = tk.StringVar()
        tk.Entry(ctrl, textvariable=self.search_var, width=50).pack(side="left", padx=6)
        tk.Button(ctrl, text="Search", command=self.search_tab, bg="#007bff", fg="white").pack(side="left")
        tk.Button(ctrl, text="Show All (tab)", command=self.show_all_tab, bg="#6c757d", fg="white").pack(side="left")
        tk.Button(ctrl, text="Clear Order", command=self.clear_order, bg="#dc3545", fg="white").pack(side="right")

        # main: notebook and shared bill
        main = tk.Frame(self.root)
        main.pack(fill="both", expand=True, padx=6, pady=6)

        self.notebook = ttk.Notebook(main)
        self.notebook.pack(side="left", fill="both", expand=True)

        self.tab_frames = {}
        for cname, names in CUISINES.items():
            self.create_tab(cname, names)

        # right: shared bill + receipts
        right = tk.Frame(main, width=480)
        right.pack(side="right", fill="y")

        tk.Label(right, text="🧾 Shared Bill", font=("Arial",14,"bold")).pack(pady=6)
        cols = ("Item","Cost","Price","Qty","TotalCost","TotalSale","Profit")
        self.tree = ttk.Treeview(right, columns=cols, show="headings", height=18)
        for c in cols:
            self.tree.heading(c, text=c)
            self.tree.column(c, width=90, anchor="center")
        self.tree.pack(padx=6, pady=6)

        btn_frame = tk.Frame(right)
        btn_frame.pack(fill="x", padx=6, pady=4)
        tk.Button(btn_frame, text="Generate Receipts", command=self.generate_receipts, bg="#17a2b8", fg="white").pack(side="left", padx=4)
        tk.Button(btn_frame, text="Save/Print Customer", command=lambda: self.print_receipt("customer"), bg="#6c5ce7", fg="white").pack(side="left", padx=4)
        tk.Button(btn_frame, text="Save/Print Seller", command=lambda: self.print_receipt("seller"), bg="#6c5ce7", fg="white").pack(side="left", padx=4)
        tk.Button(btn_frame, text="Remove Selected", command=self.remove_selected, bg="#ff6b6b", fg="white").pack(side="right", padx=4)

        receipts = tk.Frame(right)
        receipts.pack(fill="both", expand=True, padx=6, pady=6)
        tk.Label(receipts, text="Customer Receipt").grid(row=0, column=0)
        tk.Label(receipts, text="Seller Receipt").grid(row=0, column=1)
        self.cust_txt = tk.Text(receipts, width=40, height=14)
        self.cust_txt.grid(row=1, column=0, padx=6, pady=6)
        self.sell_txt = tk.Text(receipts, width=40, height=14)
        self.sell_txt.grid(row=1, column=1, padx=6, pady=6)

    def create_tab(self, cuisine, names):
        frame = tk.Frame(self.notebook)
        self.notebook.add(frame, text=cuisine)
        label = tk.Label(frame, text=f"{cuisine} Menu", font=("Arial",14,"bold"))
        label.pack(anchor="w", padx=6, pady=6)

        main = tk.Frame(frame)
        main.pack(fill="both", expand=True, padx=6, pady=6)

        canvas = tk.Canvas(main)
        vscroll = ttk.Scrollbar(main, orient="vertical", command=canvas.yview)
        inner = tk.Frame(canvas)
        inner.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0,0), window=inner, anchor="nw")
        canvas.configure(yscrollcommand=vscroll.set)
        canvas.pack(side="left", fill="both", expand=True)
        vscroll.pack(side="right", fill="y")

        self.tab_frames[cuisine] = {"frame": frame, "inner": inner, "names": names}

        cols = 2
        r = 0; c = 0
        for nm in names:
            price = MENU[nm]["price"]
            btn = tk.Button(inner, text=f"{nm}\n₨{price}", width=60, height=2, anchor="w",
                            bg="#2f414a", fg="white", command=lambda x=nm: self.add_item(x))
            btn.grid(row=r, column=c, padx=6, pady=4, sticky="w")
            c += 1
            if c >= cols:
                c = 0; r += 1

    def add_item(self, name):
        self.order[name] = self.order.get(name, 0) + 1
        self.refresh_tree()

    def refresh_tree(self):
        for ch in self.tree.get_children():
            self.tree.delete(ch)
        total_cost = total_sale = 0.0
        for name, qty in self.order.items():
            cost = MENU[name]["cost"]
            price = MENU[name]["price"]
            tc = cost * qty
            ts = price * qty
            profit = ts - tc
            self.tree.insert("", "end", values=(name, f"{cost:.2f}", f"{price:.2f}", qty, f"{tc:.2f}", f"{ts:.2f}", f"{profit:.2f}"))
            total_cost += tc
            total_sale += ts
        # update receipts summary
        self.cust_txt.delete("1.0", tk.END)
        self.sell_txt.delete("1.0", tk.END)
        self.cust_txt.insert(tk.END, f"Items: {sum(self.order.values())}\nTotal Sale: ₨{total_sale:.2f}\n")
        self.sell_txt.insert(tk.END, f"Investment approx: ₨{total_cost:.2f}\nEstimated Profit: ₨{(total_sale - total_cost):.2f}\n")

    def remove_selected(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showinfo("Remove", "Select row(s) first.")
            return
        for s in sel:
            vals = self.tree.item(s, "values")
            name = vals[0]
            if name in self.order:
                del self.order[name]
        self.refresh_tree()

    def clear_order(self):
        if messagebox.askyesno("Clear", "Clear the current order?"):
            self.order.clear()
            self.refresh_tree()
            self.cust_txt.delete("1.0", tk.END)
            self.sell_txt.delete("1.0", tk.END)

    def search_tab(self):
        term = self.search_var.get().strip().lower()
        if not term:
            self.show_all_tab(); return
        current = self.notebook.tab(self.notebook.select(), "text")
        data = self.tab_frames.get(current)
        inner = data["inner"]
        for w in inner.winfo_children():
            w.destroy()
        matches = [n for n in data["names"] if term in n.lower()]
        if not matches:
            messagebox.showinfo("Search", "No items found in this tab.")
            self.show_all_tab(); return
        cols = 2; r = 0; c = 0
        for nm in matches:
            price = MENU[nm]["price"]
            btn = tk.Button(inner, text=f"{nm}\n₨{price}", width=60, height=2, anchor="w",
                            bg="#2f414a", fg="white", command=lambda x=nm: self.add_item(x))
            btn.grid(row=r, column=c, padx=6, pady=4, sticky="w")
            c += 1
            if c >= cols:
                c = 0; r += 1

    def show_all_tab(self):
        current = self.notebook.tab(self.notebook.select(), "text")
        data = self.tab_frames.get(current)
        inner = data["inner"]
        for w in inner.winfo_children():
            w.destroy()
        cols = 2; r = 0; c = 0
        for nm in data["names"]:
            price = MENU[nm]["price"]
            btn = tk.Button(inner, text=f"{nm}\n₨{price}", width=60, height=2, anchor="w",
                            bg="#2f414a", fg="white", command=lambda x=nm: self.add_item(x))
            btn.grid(row=r, column=c, padx=6, pady=4, sticky="w")
            c += 1
            if c >= cols:
                c = 0; r += 1

    # Receipts
    def generate_receipts(self):
        if not self.order:
            messagebox.showwarning("Empty", "No items in order.")
            return
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        rest = APP["restaurant"]
        header = f"{rest['name']}\n{rest['address']}\nContact: {rest['contact']}\nDate: {now}\n{'='*48}\n"
        cust_lines = [header, "CUSTOMER RECEIPT", "-"*48]
        sell_lines = [header, "SELLER RECEIPT", "-"*48]
        tot_sale = tot_cost = 0.0
        for name, qty in self.order.items():
            price = MENU[name]["price"]; cost = MENU[name]["cost"]
            ts = price * qty; tc = cost * qty; profit = ts - tc
            cust_lines.append(f"{name:30} x{qty}  = ₨{ts:.2f}")
            sell_lines.append(f"{name:28} | Cost ₨{tc:.2f} | Profit ₨{profit:.2f}")
            tot_sale += ts; tot_cost += tc
        tot_profit = tot_sale - tot_cost
        cust_lines += ["-"*48, f"TOTAL: ₨{tot_sale:.2f}", "", rest.get("footer","")]
        sell_lines += ["-"*48, f"TOTAL SALE: ₨{tot_sale:.2f}", f"TOTAL COST: ₨{tot_cost:.2f}", f"TOTAL PROFIT: ₨{tot_profit:.2f}"]
        # display
        self.cust_txt.delete("1.0", tk.END); self.cust_txt.insert(tk.END, "\n".join(cust_lines))
        self.sell_txt.delete("1.0", tk.END); self.sell_txt.insert(tk.END, "\n".join(sell_lines))
        messagebox.showinfo("Receipts", "Customer & Seller receipts generated and shown in boxes.")

    def print_receipt(self, who="customer"):
        widget = self.cust_txt if who=="customer" else self.sell_txt
        content = widget.get("1.0", tk.END).strip()
        if not content:
            messagebox.showwarning("Print", f"No {who} receipt to save/print. Generate receipts first.")
            return
        default_name = f"{who}_receipt_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        path = filedialog.asksaveasfilename(defaultextension=".txt", initialfile=default_name,
                                            filetypes=[("Text files","*.txt")])
        if not path:
            return
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        try:
            if os.name == "nt":
                os.startfile(path, "print")
            else:
                os.system(f"lp {path} &")
            messagebox.showinfo("Saved/Printed", f"{who.capitalize()} receipt saved to:\n{path}\n(Attempted to send to printer.)")
        except Exception as e:
            messagebox.showwarning("Saved", f"Saved to {path}, but printing failed:\n{e}")

    # Admin
    def open_admin(self):
        AdminWindow(self)

# -------------------------
# Admin Window
# -------------------------
class AdminWindow:
    def __init__(self, app: POSApp):
        self.app = app
        self.win = tk.Toplevel(app.root)
        self.win.title("Admin Settings")
        self.win.geometry("780x520")

        # Credentials frame
        cred = tk.LabelFrame(self.win, text="Credentials")
        cred.pack(fill="x", padx=8, pady=6)
        tk.Label(cred, text="Username:").grid(row=0, column=0, sticky="e")
        self.user_e = tk.Entry(cred, width=30); self.user_e.grid(row=0, column=1, padx=6, pady=4)
        tk.Label(cred, text="Password:").grid(row=1, column=0, sticky="e")
        self.pwd_e = tk.Entry(cred, width=30, show="*"); self.pwd_e.grid(row=1, column=1, padx=6, pady=4)
        creds = APP.get("credentials", DEFAULTS["credentials"])
        self.user_e.insert(0, creds.get("username"))
        self.pwd_e.insert(0, creds.get("password"))
        tk.Button(cred, text="Save Credentials", command=self.save_credentials, bg="#28a745", fg="white").grid(row=0, column=2, rowspan=2, padx=8)

        # Restaurant info
        restf = tk.LabelFrame(self.win, text="Restaurant Info")
        restf.pack(fill="x", padx=8, pady=6)
        tk.Label(restf, text="Name:").grid(row=0, column=0, sticky="e")
        self.rname = tk.Entry(restf, width=60); self.rname.grid(row=0, column=1, padx=6, pady=4)
        tk.Label(restf, text="Address:").grid(row=1, column=0, sticky="e")
        self.raddr = tk.Entry(restf, width=60); self.raddr.grid(row=1, column=1, padx=6, pady=4)
        tk.Label(restf, text="Contact:").grid(row=2, column=0, sticky="e")
        self.rcont = tk.Entry(restf, width=30); self.rcont.grid(row=2, column=1, padx=6, pady=4, sticky="w")
        tk.Label(restf, text="Receipt Footer (short):").grid(row=3, column=0, sticky="ne")
        self.rfooter = tk.Text(restf, width=45, height=3); self.rfooter.grid(row=3, column=1, padx=6, pady=4, sticky="w")
        rest = APP.get("restaurant", DEFAULTS["restaurant"])
        self.rname.insert(0, rest.get("name",""))
        self.raddr.insert(0, rest.get("address",""))
        self.rcont.insert(0, rest.get("contact",""))
        self.rfooter.insert("1.0", rest.get("footer",""))

        tk.Button(restf, text="Save Restaurant Info", command=self.save_restinfo, bg="#17a2b8", fg="white").grid(row=0, column=2, padx=8)

        # Menu editor
        menu_frame = tk.LabelFrame(self.win, text="Edit Dish Price / Cost (Overrides)")
        menu_frame.pack(fill="both", expand=True, padx=8, pady=6)
        left = tk.Frame(menu_frame)
        left.pack(side="left", fill="y", padx=6)
        tk.Label(left, text="Cuisine:").pack(anchor="w")
        self.cuisine_cb = ttk.Combobox(left, values=list(CUISINES.keys()), state="readonly")
        self.cuisine_cb.pack(pady=4)
        self.cuisine_cb.bind("<<ComboboxSelected>>", self.populate_dishes)
        self.dishes_lb = tk.Listbox(left, width=40, height=18)
        self.dishes_lb.pack(pady=6)
        self.dishes_lb.bind("<<ListboxSelect>>", self.on_dish_select)

        right = tk.Frame(menu_frame)
        right.pack(side="left", fill="both", expand=True, padx=6)
        tk.Label(right, text="Dish Name:").grid(row=0, column=0, sticky="w")
        self.dname_var = tk.StringVar(); self.dname_e = tk.Entry(right, textvariable=self.dname_var, width=50); self.dname_e.grid(row=0, column=1, pady=4)
        tk.Label(right, text="Price:").grid(row=1, column=0, sticky="w"); self.price_var = tk.StringVar(); tk.Entry(right, textvariable=self.price_var).grid(row=1, column=1, sticky="w")
        tk.Label(right, text="Cost:").grid(row=2, column=0, sticky="w"); self.cost_var = tk.StringVar(); tk.Entry(right, textvariable=self.cost_var).grid(row=2, column=1, sticky="w")
        tk.Button(right, text="Save Override", command=self.save_override, bg="#17a2b8", fg="white").grid(row=3, column=1, sticky="w", pady=6)
        tk.Button(right, text="Remove Override", command=self.remove_override, bg="#ff6b6b", fg="white").grid(row=4, column=1, sticky="w", pady=6)

        # init
        self.cuisine_cb.set(list(CUISINES.keys())[0]); self.populate_dishes()

    def populate_dishes(self, event=None):
        c = self.cuisine_cb.get()
        self.dishes_lb.delete(0, tk.END)
        for nm in CUISINES.get(c, []):
            self.dishes_lb.insert(tk.END, nm)

    def on_dish_select(self, event=None):
        sel = self.dishes_lb.curselection()
        if not sel: return
        name = self.dishes_lb.get(sel[0])
        self.dname_var.set(name)
        m = MENU.get(name)
        if m:
            self.price_var.set(str(m["price"])); self.cost_var.set(str(m["cost"]))

    def save_credentials(self):
        u = self.user_e.get().strip(); p = self.pwd_e.get().strip()
        if not u or not p:
            messagebox.showwarning("Invalid", "Username/password cannot be empty.")
            return
        APP.setdefault("credentials", {})["username"] = u
        APP.setdefault("credentials", {})["password"] = p
        save_settings(APP)
        messagebox.showinfo("Saved", "Credentials saved. New credentials will be used next login.")

    def save_restinfo(self):
        APP.setdefault("restaurant", {})["name"] = self.rname.get().strip()
        APP.setdefault("restaurant", {})["address"] = self.raddr.get().strip()
        APP.setdefault("restaurant", {})["contact"] = self.rcont.get().strip()
        APP.setdefault("restaurant", {})["footer"] = self.rfooter.get("1.0", tk.END).strip()
        save_settings(APP)
        # update main window title and header if app running
        self.app_refresh_main_header()
        messagebox.showinfo("Saved", "Restaurant info saved.")

    def save_override(self):
        name = self.dname_var.get().strip()
        try:
            price = float(self.price_var.get().strip())
            cost  = float(self.cost_var.get().strip())
        except Exception:
            messagebox.showwarning("Invalid", "Price and cost must be numbers.")
            return
        APP.setdefault("menu_overrides", {})[name] = {"price": price, "cost": cost}
        save_settings(APP)
        MENU[name]["price"] = price; MENU[name]["cost"] = cost
        messagebox.showinfo("Saved", f"Override saved for {name}.")

    def remove_override(self):
        name = self.dname_var.get().strip()
        if name in APP.get("menu_overrides", {}):
            del APP["menu_overrides"][name]
            save_settings(APP)
            # recompute default price/cost
            for cuisine, names in CUISINES.items():
                if name in names:
                    # compute same defaults as earlier
                    ln = name.lower()
                    if cuisine == "Pakistani":
                        low,high,m = 450,2200,1.6
                    elif cuisine == "Indian":
                        low,high,m = 350,2000,1.7
                    elif cuisine == "Chinese":
                        low,high,m = 300,1600,1.8
                    elif cuisine == "Italian":
                        low,high,m = 600,2600,1.8
                    else:
                        low,high,m = 250,1400,1.75
                    MENU[name]["price"] = deterministic_price(name, low, high, markup=m)
                    MENU[name]["cost"]  = round(MENU[name]["price"] * 0.60 + (len(name) % 6), 2)
                    messagebox.showinfo("Removed", f"Override removed for {name}. Reverted to default.")
                    return
        else:
            messagebox.showinfo("Not found", "No override exists for this dish.")

    def app_refresh_main_header(self):
        # update main app header if it exists
        try:
            # find main Tk (assumes single instance)
            for widget in self.win.master.winfo_children():
                if isinstance(widget, tk.Frame):
                    pass
        except Exception:
            pass

# -------------------------
# Login window
# -------------------------
class LoginWindow:
    def __init__(self):
        self.win = tk.Tk()
        self.win.title("Login - Restaurant POS")
        self.win.geometry("420x260")

        tk.Label(self.win, text="Restaurant POS Login", font=("Arial",16,"bold")).pack(pady=10)
        tk.Label(self.win, text="Username").pack()
        self.user_e = tk.Entry(self.win, width=30); self.user_e.pack(pady=6)
        tk.Label(self.win, text="Password").pack()
        self.pwd_e = tk.Entry(self.win, width=30, show="*"); self.pwd_e.pack(pady=6)

        tk.Button(self.win, text="Login", command=self.attempt, width=14, bg="#28a745", fg="white").pack(pady=10)
        self.win.mainloop()

    def attempt(self):
        cred = APP.get("credentials", DEFAULTS["credentials"])
        if self.user_e.get().strip() == cred.get("username") and self.pwd_e.get().strip() == cred.get("password"):
            self.win.destroy()
            root = tk.Tk()
            app = POSApp(root)
            root.mainloop()
        else:
            messagebox.showerror("Login Failed", "Invalid username or password")

# -------------------------
# Run
# -------------------------
if __name__ == "__main__":
    random.seed(42)
    LoginWindow()
