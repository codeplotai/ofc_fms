import sqlite3

conn = sqlite3.connect("database.db")
cur = conn.cursor()

# =============================
# DOCKET TABLE
# =============================
cur.execute("""
CREATE TABLE IF NOT EXISTS dockets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    docket_no INTEGER UNIQUE,
    fault_date TEXT,
    tracked_route TEXT,        
    tracked_rid TEXT,
    prajwal_track TEXT, -- YES/NO
    fault_distance REAL,
    cable_type TEXT, -- 4F /24F/48F/96F
    cable_util REAL,
    plb_util REAL,
    sjc_util  REAL,  
    fault_latitude REAL,
    fault_longitude REAL,
    affected_systems TEXT,
    system_id TEXT,    
    reason_note TEXT
)            
""")

# =============================
# AFFECTED SYSTEMS TABLE
# =============================
cur.execute("""
CREATE TABLE IF NOT EXISTS affected_systems (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    system_name TEXT,
    system_ip TEXT,
    equipment_location TEXT,
    system_latitude REAL,
    system_longitude REAL
)
""")

# =============================
# STORE ISSUE TABLE
# =============================
cur.execute("""
CREATE TABLE IF NOT EXISTS store_transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    transaction_date TEXT,
    maintenance_order TEXT,
    docket_id INTEGER NULL,
    notification_no TEXT,
    cable_type REAL, -- 4F /24F/48F/96F
    cable_util REAL,
    plb_issue REAL,
    sjc_issue  REAL
)

""")

conn.commit()
conn.close()

print("Database created successfully")
