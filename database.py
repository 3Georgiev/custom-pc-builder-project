import sqlite3
from sample_db_data import load_data

PATH = "pc_builder.db"

CREATE_TABLES = """
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    type TEXT NOT NULL,
    brand TEXT,
    model TEXT,
    price REAL,
    image_url TEXT
);

CREATE TABLE IF NOT EXISTS cpu (
    product_id INTEGER PRIMARY KEY,
    socket TEXT,
    cores INTEGER,
    threads INTEGER,
    base_clock REAL,
    boost_clock REAL,
    tdp INTEGER,
    integrated_gpu INTEGER,
    FOREIGN KEY(product_id) REFERENCES products(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS gpu (
    product_id INTEGER PRIMARY KEY,
    chipset TEXT,
    vram INTEGER,
    length_mm INTEGER,
    tdp INTEGER,
    recommended_psu INTEGER,
    slots_required REAL,
    FOREIGN KEY(product_id) REFERENCES products(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS motherboard (
    product_id INTEGER PRIMARY KEY,
    socket TEXT,
    form_factor TEXT,
    chipset TEXT,
    ram_type TEXT,
    ram_slots INTEGER,
    max_ram INTEGER,
    pcie_version TEXT,
    pcie_slots INTEGER,
    m2_slots INTEGER,
    sata_ports INTEGER,
    FOREIGN KEY(product_id) REFERENCES products(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS ram (
    product_id INTEGER PRIMARY KEY,
    ram_type TEXT,
    capacity_gb INTEGER,
    speed_mhz INTEGER,
    modules INTEGER,
    cas_latency INTEGER,
    FOREIGN KEY(product_id) REFERENCES products(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS psu (
    product_id INTEGER PRIMARY KEY,
    wattage INTEGER,
    rating TEXT,
    modular INTEGER,
    FOREIGN KEY(product_id) REFERENCES products(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS storage (
    product_id INTEGER PRIMARY KEY,
    storage_type TEXT,
    capacity_gb INTEGER,
    interface TEXT,
    reading_speed INTEGER,
    writing_speed INTEGER,
    FOREIGN KEY(product_id) REFERENCES products(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS pc_case (
    product_id INTEGER PRIMARY KEY,
    form_factor_support TEXT,
    max_gpu_length_mm INTEGER,
    max_cooler_height_mm INTEGER,
    drive_bays INTEGER,
    FOREIGN KEY(product_id) REFERENCES products(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS cooling (
    product_id INTEGER PRIMARY KEY,
    cooler_type TEXT, 
    fan_count INTEGER,
    radiator_size_mm INTEGER,    
    max_tdp INTEGER,
    height_mm INTEGER,     
    FOREIGN KEY(product_id) REFERENCES products(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS builds (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS build_parts (
    build_id INTEGER,
    product_id INTEGER,
    PRIMARY KEY(build_id, product_id),
    FOREIGN KEY(build_id) REFERENCES builds(id) ON DELETE CASCADE,
    FOREIGN KEY(product_id) REFERENCES products(id) ON DELETE CASCADE
);
"""

def db_connect():
    conn = sqlite3.connect(PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def db_innit():
    conn = db_connect()
    conn.executescript(CREATE_TABLES)
    # load_data(conn)  #load if no data
    conn.close()

def get_products_by_type(type_):
    conn = db_connect()
    rows = conn.execute("SELECT * FROM products WHERE type = ? ORDER BY price ASC", (type_,)).fetchall()
    conn.close()
    return rows

def get_product_by_id(pid):
    conn = db_connect()
    row = conn.execute("SELECT * FROM products WHERE id = ?", (pid,)).fetchone()
    conn.close()
    return row

def get_part_details(part_type, product_id):
    conn = db_connect()

    table_for_db = {
        "CPU": "cpu",
        "GPU": "gpu",
        "Motherboard": "motherboard",
        "RAM": "ram",
        "PSU": "psu",
        "Storage": "storage",
        "Case": "pc_case",
        "Cooling": "cooling",
    }

    table = table_for_db.get(part_type)
    row = conn.execute(f"SELECT * FROM {table} WHERE product_id = ?",(product_id,)).fetchone()

    conn.close()
    return row

def save_build_to_db(name, selected_parts_ids):
    conn = db_connect()
    cur = conn.cursor()
    cur.execute("INSERT INTO builds (name) VALUES (?)", (name,))
    build_id = cur.lastrowid

    for pid in selected_parts_ids:
        if pid is not None:
            cur.execute(
                "INSERT INTO build_parts (build_id, product_id) VALUES (?, ?)",
                (build_id, pid),
            )

    conn.commit()
    conn.close()


def update_build_in_db(build_id, selected_parts_ids):
    conn = db_connect()
    cur = conn.cursor()

    cur.execute("DELETE FROM build_parts WHERE build_id = ?", (build_id,))

    for pid in selected_parts_ids:
        if pid is not None:
            cur.execute(
                "INSERT INTO build_parts (build_id, product_id) VALUES (?, ?)",
                (build_id, pid),
            )

    conn.commit()
    conn.close()


def get_all_builds():
    conn = db_connect()
    rows = conn.execute("SELECT * FROM builds ORDER BY created_at DESC").fetchall()
    conn.close()
    return rows


def get_parts_for_build(build_id):
    conn = db_connect()
    rows = conn.execute("""
        SELECT products.id AS product_id,
               products.type,
               products.brand,
               products.model
        FROM products
        JOIN build_parts ON products.id = build_parts.product_id
        WHERE build_parts.build_id = ?
    """, (build_id,)).fetchall()
    conn.close()
    return rows

def delete_build(build_id):
    conn = db_connect()
    conn.execute("DELETE FROM builds WHERE id = ?", (build_id,))
    conn.commit()
    conn.close()


def delete_all_builds():
    conn = db_connect()
    cur = conn.cursor()

    cur.execute("DELETE FROM build_parts")
    cur.execute("DELETE FROM builds")

    conn.commit()
    conn.close()


