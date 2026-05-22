from flask import Flask, render_template, request, redirect
from db import get_connection

app = Flask(__name__)

# =============================
# DOCKET ROUTE
# =============================

@app.route("/docket", methods=["GET", "POST"])
def docket():
    db = get_connection()
    cur = db.cursor()

    if request.method == "POST":
        cur.execute("""
            INSERT INTO dockets (
                docket_no,
                fault_date,
                tracked_route,
                tracked_rid,
                prajwal_track,
                fault_distance,
                cable_type,
                cable_util,
                plb_util,
                sjc_util,
                fault_latitude,
                fault_longitude,
                affected_systems,
                system_id,
                reason_note
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            request.form["docket_no"],
            request.form["fault_date"],
            request.form["tracked_route"],
            request.form["tracked_rid"],
            request.form["prajwal_track"],
            request.form["fault_distance"],
            request.form["cable_type"],
            request.form["cable_util"],
            request.form["plb_util"],
            request.form["sjc_util"],
            request.form["fault_latitude"],
            request.form["fault_longitude"],
            request.form["affected_systems"],
            request.form["system_id"],
            request.form["reason_note"]
        ))

        db.commit()
        return redirect("/docket")

    records = cur.execute("""
        SELECT id, docket_no, fault_date, tracked_route, cable_type, cable_util, plb_util, sjc_util
        FROM dockets
        ORDER BY fault_date DESC
    """).fetchall()

    return render_template("docket.html", records=records)


# =============================
# DELETE DOCKET
# =============================

@app.route("/delete_docket/<int:docket_id>")
def delete_docket(docket_id):
    db = get_connection()
    cur = db.cursor()

    cur.execute("DELETE FROM dockets WHERE id=?", (docket_id,))
    db.commit()

    return redirect("/docket")


# =============================
# EDIT DOCKET
# =============================

@app.route("/edit_docket/<int:docket_id>", methods=["GET", "POST"])
def edit_docket(docket_id):
    db = get_connection()
    cur = db.cursor()

    if request.method == "POST":
        cur.execute("""
            UPDATE dockets SET
                docket_no=?,
                fault_date=?,
                tracked_route=?,
                tracked_rid=?,
                prajwal_track=?,
                fault_distance=?,
                cable_type=?,
                cable_util=?,
                plb_util=?,
                sjc_util=?,
                fault_latitude=?,
                fault_longitude=?,
                affected_systems=?,
                system_id=?,
                reason_note=?
            WHERE id=?
        """, (
            request.form["docket_no"],
            request.form["fault_date"],
            request.form["tracked_route"],
            request.form["tracked_rid"],
            request.form["prajwal_track"],
            request.form["fault_distance"],
            request.form["cable_type"],
            request.form["cable_util"],
            request.form["plb_util"],
            request.form["sjc_util"],
            request.form["fault_latitude"],
            request.form["fault_longitude"],
            request.form["affected_systems"],
            request.form["system_id"],
            request.form["reason_note"],
            docket_id
        ))

        db.commit()
        return redirect("/docket")

    record = cur.execute(
        "SELECT * FROM dockets WHERE id=?",
        (docket_id,)
    ).fetchone()

    return render_template("edit_docket.html", record=record)

# =============================
#          STORE ROUTE
# =============================
# =============================
# STORE ROUTE
# =============================

@app.route("/store", methods=["GET", "POST"])
def store():
    db = get_connection()
    cur = db.cursor()

    if request.method == "POST":
        cur.execute("""
            INSERT INTO store_transactions (
                transaction_date,
                maintenance_order,
                docket_id,
                notification_no,
                cable_type,
                cable_util,
                plb_issue,
                sjc_issue
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            request.form["transaction_date"],
            request.form["maintenance_order"],
            request.form.get("docket_id"),
            request.form["notification_no"],
            request.form["cable_type"],
            request.form["cable_util"],
            request.form["plb_issue"],
            request.form["sjc_issue"]
        ))

        db.commit()
        return redirect("/store")

    records = cur.execute("""
        SELECT * FROM store_transactions
        ORDER BY transaction_date DESC
    """).fetchall()

    return render_template("store.html", records=records)


@app.route("/delete_store/<int:store_id>")
def delete_store(store_id):
    db = get_connection()
    cur = db.cursor()

    cur.execute("DELETE FROM store_transactions WHERE id=?", (store_id,))
    db.commit()

    return redirect("/store")


@app.route("/edit_store/<int:store_id>", methods=["GET", "POST"])
def edit_store(store_id):
    db = get_connection()
    cur = db.cursor()

    if request.method == "POST":
        cur.execute("""
            UPDATE store_transactions SET
                transaction_date=?,
                maintenance_order=?,
                docket_id=?,
                notification_no=?,
                cable_type=?,
                cable_util=?,
                plb_issue=?,
                sjc_issue=?
            WHERE id=?
        """, (
            request.form["transaction_date"],
            request.form["maintenance_order"],
            request.form.get("docket_id"),
            request.form["notification_no"],
            request.form["cable_type"],
            request.form["cable_util"],
            request.form["plb_issue"],
            request.form["sjc_issue"],
            store_id
        ))

        db.commit()
        return redirect("/store")

    record = cur.execute(
        "SELECT * FROM store_transactions WHERE id=?",
        (store_id,)
    ).fetchone()

    return render_template("edit_store.html", record=record)



# =============================
#          DASHBOARD ROUTE
# =============================
@app.route("/dashboard")
def dashboard():
    db = get_connection()
    cur = db.cursor()

    total_faults = cur.execute("SELECT COUNT(*) FROM dockets").fetchone()[0]

    tracked = cur.execute(
        "SELECT COUNT(*) FROM dockets WHERE tracked='Yes'"
    ).fetchone()[0]

    return render_template(
        "dashboard.html",
        total_faults=total_faults,
        tracked=tracked
    )


# =============================
#          HOME ROUTE
# =============================
@app.route("/")
def home():
    return render_template("home.html")

# =============================
#          MAIN ROUTE
# =============================
if __name__ == "__main__":
    app.run(port=5010, debug=True)

