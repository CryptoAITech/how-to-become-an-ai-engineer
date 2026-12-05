"""Creates data/northwind.db: a tiny orders table for the Module 6 demos (made-up data)."""
import sqlite3, pathlib
DB = pathlib.Path(__file__).with_name("northwind.db")
DB.unlink(missing_ok=True)
db = sqlite3.connect(DB)
db.execute("CREATE TABLE orders (id TEXT PRIMARY KEY, customer TEXT, email TEXT, item TEXT, total REAL, status TEXT, eta TEXT)")
db.executemany("INSERT INTO orders VALUES (?,?,?,?,?,?,?)", [
    ("A-1042", "Maya Chen",   "maya@example.com",  "Aero 14 laptop",  1199.00, "shipped",    "2026-12-07"),
    ("A-1077", "Leo Park",    "leo@example.com",   "Pulse earbuds",     89.00, "delivered",  "2026-12-02"),
    ("B-2210", "Sara Diaz",   "sara@example.com",  "USB-C dock",        64.50, "processing", "2026-12-09"),
    ("B-2291", "Tom Reyes",   "tom@example.com",   "Aero 14 laptop",  1199.00, "delayed",    "2026-12-12"),
    ("C-3005", "Ana Silva",   "ana@example.com",   "CarePlus 3 years", 149.00, "active",     None),
])
db.commit(); print("orders:", db.execute("SELECT COUNT(*) FROM orders").fetchone()[0])
