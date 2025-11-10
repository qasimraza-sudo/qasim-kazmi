# restaurant_pos_ultimate.py
"""
Professional Restaurant POS — single-file final build.

Features:
- Advanced SQLite login system (users.db) with default Admin qasimkazmi/minam
- Menu persisted in menu.db (auto-populated first run: 10 cuisines x 200+ items + beverages)
- Restaurant info persisted in restaurant_info.db (Admin editable)
- Admin-only User Management popup (add/edit/remove/unlock/reset pw)
- Admin/Manager Menu Management popup (add/edit/delete dish, update price/cost/cuisine)
- Shared bill with cost, price, qty, total cost, total sale, profit
- + / - quantity buttons for selected order line
- Generate and open receipts for Customer & Seller
- All functionality in one professional Tkinter window
- Compatible with Python 3.17.2
"""
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog, filedialog
import sqlite3, hashlib, os, tempfile, sys, datetime, random

# ---------- Configuration ----------
USERS_DB = "users.db"
MENU_DB = "menu.db"
RESTAURANT_DB = "restaurant_info.db"
RECEIPT_FOLDER = os.path.abspath(".")
DEFAULT_ADMIN_USER = "qasimkazmi"
DEFAULT_ADMIN_PW = "minam"
PASSWORD_SALT = "pos_system_salt_v1"
LOCK_THRESHOLD = 3
# -----------------------------------

# ---------- Utility: hashing ----------
def hash_password(plain: str) -> str:
    return hashlib.sha256((plain + PASSWORD_SALT).encode("utf-8")).hexdigest()

# ---------- Utility: open file ----------
def open_file_with_os(path):
    try:
        if sys.platform.startswith("win"):
            os.startfile(path)
        elif sys.platform == "darwin":
            os.system(f"open {path!s}")
        else:
            os.system(f"xdg-open {path!s}")
    except Exception as e:
        messagebox.showerror("Open Error", f"Could not open file: {e}")

# ---------- Ensure DBs ----------
def ensure_users_db():
    create = not os.path.exists(USERS_DB)
    con = sqlite3.connect(USERS_DB)
    cur = con.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        role TEXT NOT NULL,
        locked INTEGER DEFAULT 0,
        failed_attempts INTEGER DEFAULT 0
    )""")
    cur.execute("""
    CREATE TABLE IF NOT EXISTS login_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        timestamp TEXT,
        success INTEGER,
        info TEXT
    )""")
    con.commit()
    if create:
        add_user_db(con, DEFAULT_ADMIN_USER, DEFAULT_ADMIN_PW, "Admin")
    con.close()

def add_user_db(conn_or_path, username, password_plain, role="Cashier"):
    created_conn = False
    if isinstance(conn_or_path, str):
        conn = sqlite3.connect(conn_or_path)
        created_conn = True
    else:
        conn = conn_or_path
    cur = conn.cursor()
    hashed = hash_password(password_plain)
    try:
        cur.execute("INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)", (username, hashed, role))
        conn.commit()
    except sqlite3.IntegrityError:
        pass
    if created_conn:
        conn.close()

def ensure_menu_db():
    create = not os.path.exists(MENU_DB)
    conn = sqlite3.connect(MENU_DB)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS menu (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL,
        price REAL NOT NULL,
        cost REAL NOT NULL,
        cuisine TEXT NOT NULL
    )""")
    conn.commit()
    if create:
        populate_initial_menu(conn)
    conn.close()

# ---------- Restaurant info DB ----------
def ensure_restaurant_db():
    create = not os.path.exists(RESTAURANT_DB)
    conn = sqlite3.connect(RESTAURANT_DB)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS restaurant_info (
        id INTEGER PRIMARY KEY CHECK (id = 1),
        name TEXT,
        contact TEXT,
        address TEXT
    )""")
    conn.commit()
    if create:
        cur.execute("INSERT OR REPLACE INTO restaurant_info (id, name, contact, address) VALUES (1, ?, ?, ?)",
                    ("Qasim's Professional POS", "+92 300 1234567", "Lahore, Pakistan"))
        conn.commit()
    conn.close()

def load_restaurant_info():
    conn = sqlite3.connect(RESTAURANT_DB)
    cur = conn.cursor()
    cur.execute("SELECT name, contact, address FROM restaurant_info WHERE id = 1")
    row = cur.fetchone()
    conn.close()
    if row:
        return {"name": row[0], "contact": row[1], "address": row[2]}
    else:
        return {"name": "Qasim's Professional POS", "contact": "+92 300 1234567", "address": "Lahore, Pakistan"}

def save_restaurant_info(name, contact, address):
    conn = sqlite3.connect(RESTAURANT_DB)
    cur = conn.cursor()
    cur.execute("INSERT OR REPLACE INTO restaurant_info (id, name, contact, address) VALUES (1, ?, ?, ?)",
                (name, contact, address))
    conn.commit()
    conn.close()

# ---------- Seed data ----------
CUISINES_BASE = {
    "Pakistani": [
        "Chicken Karahi","Mutton Karahi","Beef Karahi","Chicken Biryani","Mutton Biryani","Sindhi Biryani",
        "Chapli Kebab","Seekh Kebab","Nihari","Haleem","Chicken Handi","Mutton Handi","Korma","Saag","Paya"
    ],
    "Indian": [
        "Butter Chicken","Paneer Butter Masala","Chicken Tikka Masala","Palak Paneer","Dal Makhani",
        "Rogan Josh","Vindaloo","Kadai Chicken","Hyderabadi Biryani","Lucknowi Biryani","Masala Dosa"
    ],
    "Chinese": [
        "Chicken Fried Rice","Egg Fried Rice","Veg Fried Rice","Chicken Chow Mein","Veg Chow Mein",
        "Hakka Noodles","Schezwan Noodles","Chicken Manchurian","Veg Manchurian","Kung Pao Chicken"
    ],
    "Italian": [
        "Margherita Pizza","Pepperoni Pizza","BBQ Chicken Pizza","Four Cheese Pizza","Pasta Alfredo",
        "Spaghetti Bolognese","Lasagna","Fettuccine Alfredo","Penne Pesto","Risotto Mushroom"
    ],
    "Continental": [
        "Grilled Salmon","Grilled Chicken","Beef Steak","Steak Diane","Beef Stroganoff","Chicken Schnitzel",
        "Shepherd's Pie","Roast Chicken","Roast Beef","Meatball Sandwich"
    ],
    "Fast Food": [
        "Classic Burger","Cheese Burger","Double Burger","Chicken Burger","Veg Burger","Zinger Burger",
        "Chicken Nuggets","Fries","Loaded Fries","Zinger Roll"
    ],
    "Mexican": [
        "Taco","Quesadilla","Burrito","Nachos","Enchiladas","Chili Con Carne","Fajitas","Guacamole"
    ],
    "Middle Eastern": [
        "Shawarma","Falafel","Hummus Plate","Lamb Kebab","Chicken Kebab","Tabbouleh","Fattoush","Kibbeh"
    ],
    "Thai": [
        "Pad Thai","Green Curry","Red Curry","Massaman Curry","Tom Yum Soup","Thai Fried Rice","Panang Curry"
    ],
    "Japanese": [
        "Sushi Platter","California Roll","Tempura","Ramen","Udon","Teriyaki Chicken","Katsu Curry"
    ]
}
BEV_BASE = [
    "Tea","Masala Tea","Green Tea","Black Tea","Iced Tea","Latte","Cappuccino","Espresso","Americano",
    "Hot Chocolate","Milkshake","Vanilla Shake","Chocolate Shake","Strawberry Shake","Mango Shake",
    "Fresh Juice","Lemonade","Mocktail","Ice Cream Scoop","Sundae","Waffle with Ice Cream","Kulfi","Falooda"
]

def deterministic_price(name, low, high, markup=1.7):
    h = int(hashlib.sha1(name.encode("utf-8")).hexdigest()[:8], 16)
    frac = (h % 1000) / 1000.0
    base = low + frac * (high - low)
    price = round(base * markup + (h % 40), 2)
    return price

def expand_items(base_list, target_count, prefix_variant=None):
    items = list(base_list)
    variants = ["Regular","Large","Family Pack","Small","Special","Deluxe","With Cheese","Grilled","Spicy","Classic","Combo"]
    idx = 0
    while len(items) < target_count:
        base = base_list[idx % len(base_list)]
        var = variants[(idx // len(base_list)) % len(variants)]
        choice = idx % 6
        if choice == 0:
            name = f"{base} ({var})"
        elif choice == 1:
            name = f"{var} {base}"
        elif choice == 2:
            name = f"{base} - {var} Plate"
        elif choice == 3:
            name = f"{base} Combo (Drink)"
        elif choice == 4:
            name = f"{base} Family {var}"
        else:
            name = f"{base} Special {idx}"
        if prefix_variant and random.random() < 0.08:
            name = f"{prefix_variant} {name}"
        if name not in items:
            items.append(name)
        idx += 1
    return items

def populate_initial_menu(conn):
    cur = conn.cursor()
    random.seed(42)
    for cuisine, seed in CUISINES_BASE.items():
        names = expand_items(seed, 200, prefix_variant=cuisine[:3])
        for n in names:
            ln = n.lower()
            if any(k in ln for k in ["karahi","biryani","nihari","kebab","tikka","handi"]):
                low, high, m = 500, 2200, 1.6
            elif any(k in ln for k in ["butter","paneer","dosa","curry","masala"]):
                low, high, m = 400, 2000, 1.7
            elif any(k in ln for k in ["rice","noodle","manchurian","chow","dimsum","momo","soup"]):
                low, high, m = 300, 1600, 1.75
            elif any(k in ln for k in ["pizza","pasta","risotto","lasagna"]):
                low, high, m = 600, 2600, 1.85
            else:
                low, high, m = 200, 1200, 1.75
            price = deterministic_price(n, low, high, markup=m)
            cost = round(price * 0.58 + (len(n) % 7), 2)
            cur.execute("INSERT OR IGNORE INTO menu (name, price, cost, cuisine) VALUES (?, ?, ?, ?)", (n, price, cost, cuisine))
    bev_names = expand_items(BEV_BASE, 120, prefix_variant="Bev")
    for n in bev_names:
        price = deterministic_price(n, 60, 600, markup=1.8)
        cost = round(price * 0.5 + (len(n) % 5), 2)
        cur.execute("INSERT OR IGNORE INTO menu (name, price, cost, cuisine) VALUES (?, ?, ?, ?)", (n, price, cost, "Beverages & Desserts"))
    conn.commit()

# ---------- DB helpers ----------
def get_conn(dbfile):
    return sqlite3.connect(dbfile)

def fetch_menu_by_cuisine(cuisine):
    conn = get_conn(MENU_DB)
    cur = conn.cursor()
    cur.execute("SELECT name, price, cost FROM menu WHERE cuisine = ? ORDER BY name ASC", (cuisine,))
    rows = cur.fetchall()
    conn.close()
    return rows

def fetch_all_cuisines():
    conn = get_conn(MENU_DB)
    cur = conn.cursor()
    cur.execute("SELECT DISTINCT cuisine FROM menu ORDER BY cuisine")
    rows = [r[0] for r in cur.fetchall()]
    conn.close()
    return rows

def search_menu_global(term):
    conn = get_conn(MENU_DB)
    cur = conn.cursor()
    like = f"%{term}%"
    cur.execute("SELECT name, price, cost, cuisine FROM menu WHERE name LIKE ? ORDER BY cuisine, name", (like,))
    rows = cur.fetchall()
    conn.close()
    return rows

def update_menu_item(name, price, cost, cuisine):
    conn = get_conn(MENU_DB)
    cur = conn.cursor()
    cur.execute("UPDATE menu SET price = ?, cost = ?, cuisine = ? WHERE name = ?", (price, cost, cuisine, name))
    conn.commit()
    conn.close()

def add_menu_item(name, price, cost, cuisine):
    conn = get_conn(MENU_DB)
    cur = conn.cursor()
    cur.execute("INSERT OR REPLACE INTO menu (name, price, cost, cuisine) VALUES (?, ?, ?, ?)", (name, price, cost, cuisine))
    conn.commit()
    conn.close()

def delete_menu_item(name):
    conn = get_conn(MENU_DB)
    cur = conn.cursor()
    cur.execute("DELETE FROM menu WHERE name = ?", (name,))
    conn.commit()
    conn.close()

# ---------- Users DB helpers ----------
def log_login_attempt(username, success, info=""):
    conn = get_conn(USERS_DB)
    cur = conn.cursor()
    cur.execute("INSERT INTO login_logs (username, timestamp, success, info) VALUES (?, ?, ?, ?)",
                (username, datetime.datetime.now().isoformat(), 1 if success else 0, info))
    conn.commit()
    conn.close()

def verify_user(username, password_plain):
    conn = get_conn(USERS_DB)
    cur = conn.cursor()
    cur.execute("SELECT id, password_hash, role, locked, failed_attempts FROM users WHERE username = ?", (username,))
    row = cur.fetchone()
    if not row:
        conn.close()
        return False, "not_found", None
    uid, stored_hash, role, locked, failed = row
    if locked:
        conn.close()
        return False, "locked", role
    if stored_hash == hash_password(password_plain):
        cur.execute("UPDATE users SET failed_attempts = 0 WHERE id = ?", (uid,))
        conn.commit()
        conn.close()
        log_login_attempt(username, True, "success")
        return True, "success", role
    else:
        failed += 1
        if failed >= LOCK_THRESHOLD:
            cur.execute("UPDATE users SET locked = 1, failed_attempts = ? WHERE id = ?", (failed, uid))
            conn.commit()
            conn.close()
            log_login_attempt(username, False, "locked due to failed attempts")
            return False, "locked_now", role
        else:
            cur.execute("UPDATE users SET failed_attempts = ? WHERE id = ?", (failed, uid))
            conn.commit()
            conn.close()
            log_login_attempt(username, False, f"failed {failed}")
            return False, "invalid", role

def list_users():
    conn = get_conn(USERS_DB)
    cur = conn.cursor()
    cur.execute("SELECT id, username, role, locked FROM users ORDER BY id")
    rows = cur.fetchall()
    conn.close()
    return rows

def change_user_password(username, new_password):
    conn = get_conn(USERS_DB)
    cur = conn.cursor()
    cur.execute("UPDATE users SET password_hash = ?, failed_attempts = 0, locked = 0 WHERE username = ?",
                (hash_password(new_password), username))
    conn.commit()
    conn.close()

def change_username(old_username, new_username):
    conn = get_conn(USERS_DB)
    cur = conn.cursor()
    try:
        cur.execute("UPDATE users SET username = ? WHERE username = ?", (new_username, old_username))
        conn.commit()
    except sqlite3.IntegrityError:
        raise
    finally:
        conn.close()

def add_user(username, password, role):
    conn = get_conn(USERS_DB)
    cur = conn.cursor()
    try:
        cur.execute("INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
                    (username, hash_password(password), role))
        conn.commit()
    except sqlite3.IntegrityError:
        conn.close()
        return False
    conn.close()
    return True

def unlock_user(username):
    conn = get_conn(USERS_DB)
    cur = conn.cursor()
    cur.execute("UPDATE users SET locked = 0, failed_attempts = 0 WHERE username = ?", (username,))
    conn.commit()
    conn.close()

def remove_user(username):
    conn = get_conn(USERS_DB)
    cur = conn.cursor()
    cur.execute("DELETE FROM users WHERE username = ?", (username,))
    conn.commit()
    conn.close()

# ---------- Ensure DBs exist ----------
ensure_users_db()
ensure_menu_db()
ensure_restaurant_db()

# ---------- Main GUI (Login and POS) ----------
class LoginWindow:
    def __init__(self, root):
        self.root = root
        root.title("POS — Login")
        root.geometry("440x320")
        root.configure(bg="#2b2f3a")
        self.root.resizable(False, False)

        tk.Label(root, text="Restaurant POS — Login", font=("Arial", 18, "bold"), fg="white", bg="#2b2f3a").pack(pady=18)
        frm = tk.Frame(root, bg="#2b2f3a"); frm.pack(pady=6)
        tk.Label(frm, text="Username:", fg="white", bg="#2b2f3a").grid(row=0, column=0, sticky="e", padx=6, pady=6)
        self.user_entry = tk.Entry(frm, width=28); self.user_entry.grid(row=0, column=1)
        tk.Label(frm, text="Password:", fg="white", bg="#2b2f3a").grid(row=1, column=0, sticky="e", padx=6, pady=6)
        self.pwd_entry = tk.Entry(frm, show="*", width=28); self.pwd_entry.grid(row=1, column=1)
        btn = tk.Button(root, text="Login", bg="#28a745", fg="white", width=14, command=self.check)
        btn.pack(pady=12)
        self.root.bind("<Return>", lambda e: self.check())
        tk.Label(root, text="(Contact Admin to create new users or use Admin account)", bg="#2b2f3a", fg="white").pack(pady=6)

    def check(self):
        u = self.user_entry.get().strip()
        p = self.pwd_entry.get().strip()
        if not u or not p:
            messagebox.showwarning("Login", "Enter username and password")
            return
        ok, info, role = verify_user(u, p)
        if ok:
            self.root.destroy()
            main = tk.Tk()
            app = RestaurantPOS(main, username=u, role=role)
            main.mainloop()
        else:
            if info == "not_found":
                messagebox.showerror("Login Failed", "User not found")
            elif info == "locked":
                messagebox.showerror("Login Failed", "Account locked. Contact admin.")
            elif info == "locked_now":
                messagebox.showerror("Login Failed", "Account locked due to repeated failures.")
            else:
                messagebox.showerror("Login Failed", "Invalid credentials")

class RestaurantPOS:
    def __init__(self, root, username, role):
        self.root = root
        self.username = username
        self.role = role
        self.root.title(f"Restaurant POS — {self.username} ({self.role})")
        self.root.geometry("1400x900")
        self.root.configure(bg="#2b2f3a")
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

        self.order = {}
        self.menu_cache = {}

        # Load restaurant info
        self.restaurant_info = load_restaurant_info()

        # header
        header = tk.Frame(root, bg="#23272b", pady=6)
        header.pack(fill="x")
        self.title_label = tk.Label(header, text=self.restaurant_info.get("name",""), font=("Arial",16,"bold"), bg="#23272b", fg="white")
        self.title_label.pack(side="left", padx=12)
        self.info_label = tk.Label(header, text=f"{self.restaurant_info.get('contact','')} | {self.restaurant_info.get('address','')}", bg="#23272b", fg="white")
        self.info_label.pack(side="left", padx=8)
        self.info_label_right = tk.Label(header, text=f"{datetime.datetime.now().strftime('%d-%m-%Y')}  Logged in as: {self.username} ({self.role})", bg="#23272b", fg="white")
        self.info_label_right.pack(side="right", padx=12)

        # admin tools
        top_tools = tk.Frame(header, bg="#23272b")
        top_tools.pack(side="right")
        if self.role in ("Admin","Manager"):
            tk.Button(top_tools, text="Manage Menu", bg="#17a2b8", fg="white", command=self.open_manage_menu).pack(side="left", padx=4)
        if self.role == "Admin":
            tk.Button(top_tools, text="User Management", bg="#6c757d", fg="white", command=self.open_user_mgmt).pack(side="left", padx=4)
            tk.Button(top_tools, text="Edit Restaurant Info", bg="#007bff", fg="white", command=self.edit_restaurant_info).pack(side="left", padx=6)

        # left (cuisines)
        left = tk.Frame(root, bg="#1f1f22", width=320)
        left.pack(side="left", fill="y", padx=8, pady=8)
        tk.Label(left, text="Cuisines", bg="#1f1f22", fg="white", font=("Arial",12,"bold")).pack(pady=6)
        self.cuisine_listbox = tk.Listbox(left, height=16, exportselection=False, bg="#2b2f3a", fg="white", selectbackground="#495057")
        self.cuisines = fetch_all_cuisines()
        for c in self.cuisines:
            self.cuisine_listbox.insert(tk.END, c)
        self.cuisine_listbox.pack(fill="x", padx=8)
        self.cuisine_listbox.bind("<<ListboxSelect>>", lambda e: self.show_cuisine_items())

        tk.Label(left, text="Search (current cuisine)", bg="#1f1f22", fg="white").pack(pady=6)
        self.search_var = tk.StringVar()
        tk.Entry(left, textvariable=self.search_var, bg="#2b2f3a", fg="white").pack(fill="x", padx=8)
        tk.Button(left, text="Search", bg="#007bff", fg="white", command=self.search_current).pack(fill="x", padx=8, pady=4)
        tk.Button(left, text="Global Search", bg="#17a2b8", fg="white", command=self.global_search).pack(fill="x", padx=8, pady=2)
        tk.Button(left, text="Refresh Cuisines", bg="#6c757d", fg="white", command=self.refresh_cuisines).pack(fill="x", padx=8, pady=6)

        # center (items)
        center = tk.Frame(root, bg="#1f1f1f")
        center.pack(side="left", fill="both", expand=True, padx=6, pady=6)
        self.current_cuisine_label = tk.Label(center, text="Select a Cuisine", font=("Arial",14,"bold"), bg="#1f1f1f", fg="white")
        self.current_cuisine_label.pack(anchor="w", padx=6, pady=6)
        canvas_frame = tk.Frame(center, bg="#1f1f1f")
        canvas_frame.pack(fill="both", expand=True)
        self.canvas = tk.Canvas(canvas_frame, bg="#1f1f1f", highlightthickness=0)
        self.canvas.pack(side="left", fill="both", expand=True)
        vscroll = ttk.Scrollbar(canvas_frame, orient="vertical", command=self.canvas.yview)
        vscroll.pack(side="right", fill="y")
        self.canvas.configure(yscrollcommand=vscroll.set)
        self.items_inner = tk.Frame(self.canvas, bg="#1f1f1f")
        self.items_inner.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.create_window((0,0), window=self.items_inner, anchor="nw")

        # right (shared bill & receipts)
        right = tk.Frame(root, bg="#1e2127", width=420)
        right.pack(side="right", fill="y", padx=8, pady=8)
        tk.Label(right, text="🧾 Shared Bill", bg="#1e2127", fg="white", font=("Arial",14,"bold")).pack(pady=6)
        cols = ("Item","Cost","Price","Qty","TotalCost","TotalSale","Profit")
        self.tree = ttk.Treeview(right, columns=cols, show="headings", height=12)
        for c in cols:
            self.tree.heading(c, text=c)
            self.tree.column(c, width=100, anchor="center")
        self.tree.pack(padx=8, pady=6)
        self.tree.bind("<<TreeviewSelect>>", lambda e: self.on_order_select())

        qbtn_frame = tk.Frame(right, bg="#1e2127")
        qbtn_frame.pack(fill="x", padx=6)
        tk.Button(qbtn_frame, text="+", width=3, bg="#28a745", fg="white", command=lambda: self.change_qty(1)).pack(side="left", padx=4)
        tk.Button(qbtn_frame, text="-", width=3, bg="#ff6b6b", fg="white", command=lambda: self.change_qty(-1)).pack(side="left", padx=4)
        tk.Button(qbtn_frame, text="Remove Selected", bg="#dc3545", fg="white", command=self.remove_selected_order).pack(side="right", padx=4)

        btn_frame = tk.Frame(right, bg="#1e2127")
        btn_frame.pack(fill="x", padx=6, pady=4)
        tk.Button(btn_frame, text="Generate Receipts", bg="#17a2b8", fg="white", command=self.generate_receipts).pack(side="left", padx=4)
        tk.Button(btn_frame, text="Print Customer", bg="#6c5ce7", fg="white", command=lambda: self.print_receipt("customer")).pack(side="left", padx=4)
        tk.Button(btn_frame, text="Print Seller", bg="#6c5ce7", fg="white", command=lambda: self.print_receipt("seller")).pack(side="left", padx=4)

        receipts = tk.Frame(right, bg="#2b2f36")
        receipts.pack(fill="both", expand=True, padx=6, pady=6)
        tk.Label(receipts, text="Customer Receipt", bg="#2b2f36", fg="white").grid(row=0, column=0)
        tk.Label(receipts, text="Seller Receipt", bg="#2b2f36", fg="white").grid(row=0, column=1)
        self.cust_txt = tk.Text(receipts, width=36, height=12, bg="#262626", fg="white")
        self.cust_txt.grid(row=1, column=0, padx=6, pady=6)
        self.sell_txt = tk.Text(receipts, width=36, height=12, bg="#262626", fg="white")
        self.sell_txt.grid(row=1, column=1, padx=6, pady=6)

        # initial selection
        if self.cuisines:
            self.cuisine_listbox.select_set(0)
        self.show_cuisine_items()
        self.refresh_menu_cache()

    # ---------- menu cache ----------
    def refresh_menu_cache(self):
        self.menu_cache.clear()
        conn = get_conn(MENU_DB)
        cur = conn.cursor()
        cur.execute("SELECT name, price, cost, cuisine FROM menu")
        for row in cur.fetchall():
            self.menu_cache[row[0]] = (row[1], row[2], row[3])
        conn.close()

    def refresh_cuisines(self):
        self.cuisines = fetch_all_cuisines()
        self.cuisine_listbox.delete(0, tk.END)
        for c in self.cuisines:
            self.cuisine_listbox.insert(tk.END, c)
        self.refresh_menu_cache()
        self.show_cuisine_items()

    def get_selected_cuisine(self):
        sel = self.cuisine_listbox.curselection()
        if not sel:
            return None
        return self.cuisine_listbox.get(sel[0])

    def show_cuisine_items(self, filter_list=None):
        cuisine = self.get_selected_cuisine()
        if not cuisine:
            cuisine = self.cuisines[0] if self.cuisines else None
        if cuisine:
            self.current_cuisine_label.config(text=f"{cuisine} Menu")
        for w in self.items_inner.winfo_children():
            w.destroy()
        names = []
        if filter_list is None:
            rows = fetch_menu_by_cuisine(cuisine)
            names = [r[0] for r in rows]
        else:
            names = filter_list
        names.sort()
        cols = 2
        r = 0; c = 0
        for nm in names:
            price = self.menu_cache.get(nm, (0,0,""))[0]
            btn = tk.Button(self.items_inner, text=f"{nm}\n₨{price:.2f}", width=72, height=2, anchor="w",
                            bg="#2f3236", fg="white", command=lambda x=nm: self.add_item(x))
            btn.grid(row=r, column=c, padx=6, pady=4, sticky="w")
            c += 1
            if c >= cols:
                c = 0; r += 1

    def search_current(self):
        term = self.search_var.get().strip().lower()
        if not term:
            self.show_cuisine_items()
            return
        cuisine = self.get_selected_cuisine()
        conn = get_conn(MENU_DB)
        cur = conn.cursor()
        like = f"%{term}%"
        cur.execute("SELECT name FROM menu WHERE cuisine = ? AND name LIKE ? ORDER BY name", (cuisine, like))
        rows = [r[0] for r in cur.fetchall()]
        conn.close()
        if not rows:
            messagebox.showinfo("Search", "No items found in this cuisine.")
            return
        self.show_cuisine_items(filter_list=rows)

    def global_search(self):
        term = simpledialog.askstring("Global Search", "Enter search term:")
        if not term:
            return
        term = term.strip()
        rows = search_menu_global(term)
        if not rows:
            messagebox.showinfo("Search", "No items found globally.")
            return
        names = [r[0] for r in rows]
        self.current_cuisine_label.config(text=f"Global Search: '{term}' ({len(names)} items)")
        for w in self.items_inner.winfo_children():
            w.destroy()
        cols = 2; r = 0; c = 0
        for nm in names:
            price = self.menu_cache.get(nm, (0,0,""))[0]
            btn = tk.Button(self.items_inner, text=f"{nm}\n₨{price:.2f}", width=72, height=2, anchor="w",
                            bg="#2f3236", fg="white", command=lambda x=nm: self.add_item(x))
            btn.grid(row=r, column=c, padx=6, pady=4, sticky="w")
            c += 1
            if c >= cols:
                c = 0; r += 1

    # ---------- Orders ----------
    def add_item(self, name):
        self.order[name] = self.order.get(name, 0) + 1
        self.refresh_tree()

    def refresh_tree(self):
        for ch in self.tree.get_children():
            self.tree.delete(ch)
        self.total_cost = 0.0
        self.total_sale = 0.0
        for name, qty in self.order.items():
            price, cost, cuisine = self.menu_cache.get(name, (0.0, 0.0, ""))
            tc = cost * qty
            ts = price * qty
            profit = ts - tc
            self.tree.insert("", "end", values=(name, f"{cost:.2f}", f"{price:.2f}", qty, f"{tc:.2f}", f"{ts:.2f}", f"{profit:.2f}"))
            self.total_cost += tc
            self.total_sale += ts

    def on_order_select(self):
        pass

    def change_qty(self, delta):
        sel = self.tree.selection()
        if not sel:
            messagebox.showinfo("Quantity", "Select an order line first.")
            return
        vals = self.tree.item(sel[0], "values")
        name = vals[0]
        current = self.order.get(name, 0)
        new = current + delta
        if new <= 0:
            if messagebox.askyesno("Remove", f"Quantity would be 0. Remove {name} from order?"):
                self.order.pop(name, None)
        else:
            self.order[name] = new
        self.refresh_tree()

    def remove_selected_order(self):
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

    # ---------- Receipts ----------
    def generate_receipts(self):
        if not self.order:
            messagebox.showwarning("Empty", "No items in the order.")
            return
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        header_cust = f"RECEIPT — Customer\n{self.restaurant_info.get('name','')}\n{self.restaurant_info.get('contact','')}\n{self.restaurant_info.get('address','')}\nDate: {now}\n{'-'*48}"
        header_sell = f"RECEIPT — Seller\n{self.restaurant_info.get('name','')}\nDate: {now}\n{'-'*48}"
        cust_lines = [header_cust]
        sell_lines = [header_sell]
        total_cost = total_sale = total_profit = 0.0
        for name, qty in self.order.items():
            price, cost, cuisine = self.menu_cache.get(name, (0.0,0.0,""))
            cust_lines.append(f"{name:30} x{qty} = ₨{price*qty:.2f}")
            sell_lines.append(f"{name:28} | Cost: ₨{cost*qty:.2f} | Profit: ₨{(price-cost)*qty:.2f}")
            total_cost += cost*qty; total_sale += price*qty; total_profit += (price-cost)*qty
        cust_lines.append("-"*48)
        cust_lines.append(f"TOTAL: ₨{total_sale:.2f}")
        cust_lines.append("Thank you!")
        sell_lines.append("-"*48)
        sell_lines.append(f"INVESTMENT: ₨{total_cost:.2f}")
        sell_lines.append(f"PROFIT: ₨{total_profit:.2f}")

        self.cust_txt.delete("1.0", tk.END); self.cust_txt.insert(tk.END, "\n".join(cust_lines))
        self.sell_txt.delete("1.0", tk.END); self.sell_txt.insert(tk.END, "\n".join(sell_lines))
        messagebox.showinfo("Receipts", "Customer and Seller receipts generated in the right panel.")

    def print_receipt(self, who="customer"):
        text_widget = self.cust_txt if who=="customer" else self.sell_txt
        content = text_widget.get("1.0", tk.END).strip()
        if not content:
            messagebox.showwarning("Print", f"No {who} receipt ready.")
            return
        fd, path = tempfile.mkstemp(prefix=f"{who}_receipt_", suffix=".txt", text=True, dir=RECEIPT_FOLDER)
        os.close(fd)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        open_file_with_os(path)
        messagebox.showinfo("Print", f"{who.capitalize()} receipt saved & opened for print/preview:\n{path}")

    # ---------- Menu Management (Admin / Manager) ----------
    def open_manage_menu(self):
        if self.role not in ("Admin","Manager"):
            messagebox.showerror("Access Denied", "You don't have permission to manage menu.")
            return
        dlg = tk.Toplevel(self.root)
        dlg.title("Manage Menu (Edit Prices & Dishes)")
        dlg.geometry("1000x620")
        dlg.configure(bg="#2b2f3a")

        # left: cuisines
        left = tk.Frame(dlg, bg="#1f1f22", width=220)
        left.pack(side="left", fill="y", padx=6, pady=6)
        tk.Label(left, text="Cuisines", bg="#1f1f22", fg="white").pack(pady=6)
        lb = tk.Listbox(left, bg="#2b2f3a", fg="white", selectbackground="#495057")
        cuisines = fetch_all_cuisines()
        for c in cuisines:
            lb.insert(tk.END, c)
        lb.pack(fill="y", expand=True, padx=6)

        # center: menu items
        center = tk.Frame(dlg, bg="#1f1f1f")
        center.pack(side="left", fill="both", expand=True, padx=6, pady=6)
        tree = ttk.Treeview(center, columns=("Name","Price","Cost","Cuisine"), show="headings")
        for col in ("Name","Price","Cost","Cuisine"):
            tree.heading(col, text=col)
            tree.column(col, width=220, anchor="w")
        tree.pack(fill="both", expand=True)

        # right: actions
        right = tk.Frame(dlg, bg="#1e2127", width=280)
        right.pack(side="right", fill="y", padx=6, pady=6)
        tk.Button(right, text="Add Dish", bg="#28a745", fg="white", command=lambda: add_dish()).pack(fill="x", pady=6)
        tk.Button(right, text="Edit Selected", bg="#17a2b8", fg="white", command=lambda: edit_selected()).pack(fill="x", pady=6)
        tk.Button(right, text="Delete Selected", bg="#dc3545", fg="white", command=lambda: delete_selected()).pack(fill="x", pady=6)
        tk.Button(right, text="Refresh", bg="#6c757d", fg="white", command=lambda: load_items()).pack(fill="x", pady=6)
        tk.Button(right, text="Export CSV", bg="#ffc107", fg="black", command=lambda: export_csv()).pack(fill="x", pady=6)

        def load_items():
            tree.delete(*tree.get_children())
            sel = lb.curselection()
            if not sel:
                return
            cuisine = lb.get(sel[0])
            rows = fetch_menu_by_cuisine(cuisine)
            for r in rows:
                tree.insert("", "end", values=(r[0], f"{r[1]:.2f}", f"{r[2]:.2f}", cuisine))

        def add_dish():
            ad = tk.Toplevel(dlg); ad.title("Add Dish"); ad.geometry("480x300"); ad.configure(bg="#2b2f3a")
            tk.Label(ad, text="Add New Dish", bg="#2b2f3a", fg="white", font=("Arial",12,"bold")).pack(pady=6)
            frm = tk.Frame(ad, bg="#2b2f3a"); frm.pack(padx=8, pady=4)
            tk.Label(frm, text="Name:", bg="#2b2f3a", fg="white").grid(row=0, column=0, sticky="e", pady=6)
            name_e = tk.Entry(frm, width=40); name_e.grid(row=0, column=1)
            tk.Label(frm, text="Cuisine:", bg="#2b2f3a", fg="white").grid(row=1, column=0, sticky="e", pady=6)
            cuisine_cb = ttk.Combobox(frm, values=fetch_all_cuisines(), state="readonly", width=38); cuisine_cb.grid(row=1, column=1)
            cuisine_cb.current(0)
            tk.Label(frm, text="Price:", bg="#2b2f3a", fg="white").grid(row=2, column=0, sticky="e", pady=6)
            price_e = tk.Entry(frm, width=40); price_e.grid(row=2, column=1)
            tk.Label(frm, text="Cost:", bg="#2b2f3a", fg="white").grid(row=3, column=0, sticky="e", pady=6)
            cost_e = tk.Entry(frm, width=40); cost_e.grid(row=3, column=1)
            def do_add():
                name = name_e.get().strip()
                if not name:
                    messagebox.showwarning("Add", "Name required"); return
                try:
                    price = float(price_e.get().strip()); cost = float(cost_e.get().strip())
                except:
                    messagebox.showwarning("Add", "Enter numeric price and cost"); return
                cuisine = cuisine_cb.get()
                add_menu_item(name, price, cost, cuisine)
                self.refresh_menu_cache(); load_items(); ad.destroy()
                messagebox.showinfo("Added", f"{name} added.")
            tk.Button(ad, text="Add", bg="#28a745", fg="white", command=do_add).pack(pady=8)

        def edit_selected():
            sel = tree.selection()
            if not sel:
                messagebox.showinfo("Edit", "Select an item first"); return
            vals = tree.item(sel[0], "values")
            name = vals[0]
            ed = tk.Toplevel(dlg); ed.title("Edit Dish"); ed.geometry("520x320"); ed.configure(bg="#2b2f3a")
            tk.Label(ed, text=f"Edit Dish — {name}", bg="#2b2f3a", fg="white", font=("Arial",12,"bold")).pack(pady=6)
            frm = tk.Frame(ed, bg="#2b2f3a"); frm.pack(padx=8, pady=4)
            tk.Label(frm, text="Name:", bg="#2b2f3a", fg="white").grid(row=0, column=0, sticky="e", pady=6)
            name_e = tk.Entry(frm, width=40); name_e.grid(row=0, column=1); name_e.insert(0, name)
            tk.Label(frm, text="Cuisine:", bg="#2b2f3a", fg="white").grid(row=1, column=0, sticky="e", pady=6)
            cuisine_cb = ttk.Combobox(frm, values=fetch_all_cuisines(), state="readonly", width=38); cuisine_cb.grid(row=1, column=1)
            cuisine_cb.set(vals[3])
            tk.Label(frm, text="Price:", bg="#2b2f3a", fg="white").grid(row=2, column=0, sticky="e", pady=6)
            price_e = tk.Entry(frm, width=40); price_e.grid(row=2, column=1); price_e.insert(0, vals[1])
            tk.Label(frm, text="Cost:", bg="#2b2f3a", fg="white").grid(row=3, column=0, sticky="e", pady=6)
            cost_e = tk.Entry(frm, width=40); cost_e.grid(row=3, column=1); cost_e.insert(0, vals[2])
            def do_save():
                new_name = name_e.get().strip()
                if not new_name:
                    messagebox.showwarning("Edit", "Name required"); return
                try:
                    price = float(price_e.get().strip()); cost = float(cost_e.get().strip())
                except:
                    messagebox.showwarning("Edit", "Numeric price & cost required"); return
                cuisine = cuisine_cb.get()
                if new_name != name:
                    delete_menu_item(name)
                add_menu_item(new_name, price, cost, cuisine)
                self.refresh_menu_cache(); load_items(); ed.destroy()
                messagebox.showinfo("Saved", f"{new_name} saved.")
            tk.Button(ed, text="Save", bg="#17a2b8", fg="white", command=do_save).pack(pady=8)

        def delete_selected():
            sel = tree.selection()
            if not sel:
                messagebox.showinfo("Delete", "Select an item first"); return
            vals = tree.item(sel[0], "values")
            name = vals[0]
            if messagebox.askyesno("Delete", f"Permanently delete '{name}'?"):
                delete_menu_item(name)
                self.refresh_menu_cache(); load_items()
                messagebox.showinfo("Deleted", f"{name} deleted.")

        def export_csv():
            sel = lb.curselection()
            if not sel:
                messagebox.showinfo("Export", "Select a cuisine first"); return
            cuisine = lb.get(sel[0])
            rows = fetch_menu_by_cuisine(cuisine)
            path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV Files","*.csv")], title="Export CSV")
            if not path:
                return
            with open(path, "w", encoding="utf-8") as f:
                f.write("Name,Price,Cost,Cuisine\n")
                for r in rows:
                    f.write(f"\"{r[0]}\",{r[1]},{r[2]},\"{cuisine}\"\n")
            messagebox.showinfo("Export", f"Exported {len(rows)} rows to {path}")

        lb.select_set(0)
        load_items()

    # ---------- User Management (Admin only) ----------
    def open_user_mgmt(self):
        if self.role != "Admin":
            messagebox.showerror("Access Denied", "Only Admin can manage users.")
            return
        dlg = tk.Toplevel(self.root)
        dlg.title("User Management")
        dlg.geometry("720x520")
        dlg.configure(bg="#2b2f3a")

        tree = ttk.Treeview(dlg, columns=("ID","Username","Role","Locked"), show="headings")
        for col in ("ID","Username","Role","Locked"):
            tree.heading(col, text=col); tree.column(col, width=160)
        tree.pack(fill="both", expand=True, padx=8, pady=8)

        def load_users():
            tree.delete(*tree.get_children())
            for r in list_users():
                tree.insert("", "end", values=(r[0], r[1], r[2], "Yes" if r[3] else "No"))

        def add_user_ui():
            ad = tk.Toplevel(dlg); ad.title("Add User"); ad.geometry("420x260"); ad.configure(bg="#2b2f3a")
            tk.Label(ad, text="Add User", bg="#2b2f3a", fg="white", font=("Arial",12,"bold")).pack(pady=6)
            frm = tk.Frame(ad, bg="#2b2f3a"); frm.pack(padx=8, pady=4)
            tk.Label(frm, text="Username:", bg="#2b2f3a", fg="white").grid(row=0, column=0, sticky="e", pady=6)
            user_e = tk.Entry(frm, width=34); user_e.grid(row=0, column=1)
            tk.Label(frm, text="Password:", bg="#2b2f3a", fg="white").grid(row=1, column=0, sticky="e", pady=6)
            pwd_e = tk.Entry(frm, width=34); pwd_e.grid(row=1, column=1)
            tk.Label(frm, text="Role:", bg="#2b2f3a", fg="white").grid(row=2, column=0, sticky="e", pady=6)
            role_cb = ttk.Combobox(frm, values=["Admin","Manager","Cashier"], state="readonly", width=32); role_cb.grid(row=2, column=1); role_cb.current(2)
            def do_add():
                user = user_e.get().strip(); pwd = pwd_e.get().strip(); role = role_cb.get()
                if not user or not pwd:
                    messagebox.showwarning("Add", "Username & password required"); return
                ok = add_user(user, pwd, role)
                if not ok:
                    messagebox.showerror("Add", "Username already exists")
                else:
                    messagebox.showinfo("Added", f"User {user} added.")
                    ad.destroy(); load_users()
            tk.Button(ad, text="Add", bg="#28a745", fg="white", command=do_add).pack(pady=8)

        def reset_password():
            sel = tree.selection()
            if not sel:
                messagebox.showinfo("Reset", "Select user first"); return
            vals = tree.item(sel[0], "values")
            username = vals[1]
            newpw = simpledialog.askstring("Reset Password", f"Enter new password for {username}:", show="*")
            if newpw:
                change_user_password(username, newpw)
                messagebox.showinfo("Reset", "Password changed and account unlocked.")
                load_users()

        def unlock():
            sel = tree.selection()
            if not sel:
                messagebox.showinfo("Unlock", "Select user first"); return
            username = tree.item(sel[0], "values")[1]
            unlock_user(username); messagebox.showinfo("Unlocked", f"{username} unlocked."); load_users()

        def del_user():
            sel = tree.selection()
            if not sel:
                messagebox.showinfo("Delete", "Select user first"); return
            username = tree.item(sel[0], "values")[1]
            if username == self.username:
                messagebox.showwarning("Delete", "You cannot remove yourself while logged in.")
                return
            if messagebox.askyesno("Delete", f"Remove user {username}?"):
                remove_user(username); load_users()

        btns = tk.Frame(dlg, bg="#2b2f3a"); btns.pack(fill="x", pady=6)
        tk.Button(btns, text="Add User", bg="#28a745", fg="white", command=add_user_ui).pack(side="left", padx=6)
        tk.Button(btns, text="Reset Password", bg="#17a2b8", fg="white", command=reset_password).pack(side="left", padx=6)
        tk.Button(btns, text="Unlock User", bg="#6c757d", fg="white", command=unlock).pack(side="left", padx=6)
        tk.Button(btns, text="Delete User", bg="#dc3545", fg="white", command=del_user).pack(side="left", padx=6)
        load_users()

    # ---------- Edit Restaurant Info (Admin only) ----------
    def edit_restaurant_info(self):
        if self.role != "Admin":
            messagebox.showerror("Access Denied", "Only Admin can edit restaurant information.")
            return
        dlg = tk.Toplevel(self.root)
        dlg.title("Edit Restaurant Info")
        dlg.geometry("520x260")
        dlg.configure(bg="#2b2f3a")
        tk.Label(dlg, text="Restaurant Info", font=("Arial",14,"bold"), bg="#2b2f3a", fg="white").pack(pady=8)
        frm = tk.Frame(dlg, bg="#2b2f3a"); frm.pack(padx=8, pady=4)
        tk.Label(frm, text="Name:", bg="#2b2f3a", fg="white").grid(row=0, column=0, sticky="e", pady=6)
        name_e = tk.Entry(frm, width=48); name_e.grid(row=0, column=1); name_e.insert(0, self.restaurant_info.get("name",""))
        tk.Label(frm, text="Contact:", bg="#2b2f3a", fg="white").grid(row=1, column=0, sticky="e", pady=6)
        contact_e = tk.Entry(frm, width=48); contact_e.grid(row=1, column=1); contact_e.insert(0, self.restaurant_info.get("contact",""))
        tk.Label(frm, text="Address:", bg="#2b2f3a", fg="white").grid(row=2, column=0, sticky="e", pady=6)
        address_e = tk.Entry(frm, width=48); address_e.grid(row=2, column=1); address_e.insert(0, self.restaurant_info.get("address",""))

        def do_update():
            name = name_e.get().strip() or self.restaurant_info.get("name","")
            contact = contact_e.get().strip() or self.restaurant_info.get("contact","")
            address = address_e.get().strip() or self.restaurant_info.get("address","")
            save_restaurant_info(name, contact, address)
            self.restaurant_info = {"name": name, "contact": contact, "address": address}
            self.title_label.config(text=self.restaurant_info["name"])
            self.info_label.config(text=f"{self.restaurant_info['contact']} | {self.restaurant_info['address']}")
            messagebox.showinfo("Updated", "Restaurant info updated and saved.")
            dlg.destroy()

        tk.Button(dlg, text="Save", bg="#17a2b8", fg="white", command=do_update).pack(pady=10)

    def on_close(self):
        if messagebox.askokcancel("Quit", "Exit POS?"):
            self.root.destroy()

# ---------- Run application ----------
if __name__ == "__main__":
    random.seed(42)
    ensure_users_db(); ensure_menu_db(); ensure_restaurant_db()
    root = tk.Tk()
    LoginWindow(root)
    root.mainloop()



