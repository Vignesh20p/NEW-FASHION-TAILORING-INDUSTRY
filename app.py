from flask import Flask, render_template, request, redirect, url_for
import mysql.connector


app = Flask(__name__)


# =========================
# DATABASE CONNECTION
# =========================

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="YOUR_MYSQL_PASSWORD",
        database="tailoring_db"
    )


# =========================
# HOME
# =========================

@app.route("/")
def home():
    return render_template("index.html")


# =========================
# CUSTOMER REGISTRATION
# =========================

@app.route("/customers", methods=["GET", "POST"])
def customers():

    if request.method == "POST":

        customer_name = request.form.get("customer_name")
        phone = request.form.get("phone")
        dress_type = request.form.get("dress_type")
        amount = request.form.get("amount")

        db = get_db_connection()
        cursor = db.cursor()

        sql = """
            INSERT INTO customers
            (customer_name, phone, dress_type, amount)
            VALUES (%s, %s, %s, %s)
        """

        values = (
            customer_name,
            phone,
            dress_type,
            amount
        )

        cursor.execute(sql, values)

        db.commit()

        cursor.close()
        db.close()

        return redirect(url_for("customers"))

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute("""
        SELECT id, customer_name, phone, dress_type, amount
        FROM customers
        ORDER BY id DESC
    """)

    customers_data = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template(
        "customers.html",
        customers=customers_data
    )


# =========================
# SEARCH CUSTOMER
# =========================

@app.route("/search", methods=["GET", "POST"])
def search():

    customers_data = []

    if request.method == "POST":

        phone = request.form.get("phone")

        db = get_db_connection()
        cursor = db.cursor()

        cursor.execute("""
            SELECT id, customer_name, phone, dress_type, amount
            FROM customers
            WHERE phone LIKE %s
        """, ("%" + phone + "%",))

        customers_data = cursor.fetchall()

        cursor.close()
        db.close()

    return render_template(
        "search.html",
        customers=customers_data
    )


# =========================
# EDIT CUSTOMER
# =========================

@app.route("/edit_customer/<int:id>", methods=["GET", "POST"])
def edit_customer(id):

    db = get_db_connection()
    cursor = db.cursor()

    if request.method == "POST":

        customer_name = request.form.get("customer_name")
        phone = request.form.get("phone")
        dress_type = request.form.get("dress_type")
        amount = request.form.get("amount")

        sql = """
            UPDATE customers
            SET customer_name = %s,
                phone = %s,
                dress_type = %s,
                amount = %s
            WHERE id = %s
        """

        values = (
            customer_name,
            phone,
            dress_type,
            amount,
            id
        )

        cursor.execute(sql, values)

        db.commit()

        cursor.close()
        db.close()

        return redirect(url_for("customers"))

    cursor.execute("""
        SELECT id, customer_name, phone, dress_type, amount
        FROM customers
        WHERE id = %s
    """, (id,))

    customer = cursor.fetchone()

    cursor.close()
    db.close()

    return render_template(
        "edit.html",
        customer=customer
    )


# =========================
# DELETE CUSTOMER
# =========================

@app.route("/delete_customer/<int:id>", methods=["POST"])
def delete_customer(id):

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute(
        "DELETE FROM customers WHERE id = %s",
        (id,)
    )

    db.commit()

    cursor.close()
    db.close()

    return redirect(url_for("customers"))


# =========================
# MEASUREMENTS
# =========================

@app.route("/measurements", methods=["GET", "POST"])
def measurements():

    if request.method == "POST":

        customer_id = request.form.get("customer_id")
        chest = request.form.get("chest")
        waist = request.form.get("waist")
        shoulder = request.form.get("shoulder")
        sleeve = request.form.get("sleeve")
        length = request.form.get("length")

        db = get_db_connection()
        cursor = db.cursor()

        sql = """
            INSERT INTO measurements
            (customer_id, chest, waist, shoulder, sleeve, length)
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (
            customer_id,
            chest,
            waist,
            shoulder,
            sleeve,
            length
        )

        cursor.execute(sql, values)

        db.commit()

        cursor.close()
        db.close()

        return redirect(url_for("measurement_list"))

    return render_template("measurements.html")


# =========================
# MEASUREMENT LIST
# =========================

@app.route("/measurement_list")
def measurement_list():

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute("""
        SELECT
            id,
            customer_id,
            chest,
            waist,
            shoulder,
            sleeve,
            length
        FROM measurements
        ORDER BY id DESC
    """)

    measurements_data = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template(
        "measurement_list.html",
        measurements=measurements_data
    )


# =========================
# ORDERS
# =========================

@app.route("/orders", methods=["GET", "POST"])
def orders():

    if request.method == "POST":

        customer_id = request.form.get("customer_id")
        dress_type = request.form.get("dress_type")
        status = request.form.get("status")
        delivery_date = request.form.get("delivery_date")

        db = get_db_connection()
        cursor = db.cursor()

        sql = """
            INSERT INTO orders
            (customer_id, dress_type, status, delivery_date)
            VALUES (%s, %s, %s, %s)
        """

        values = (
            customer_id,
            dress_type,
            status,
            delivery_date
        )

        cursor.execute(sql, values)

        db.commit()

        cursor.close()
        db.close()

        return redirect(url_for("order_list"))

    return render_template("orders.html")


# =========================
# ORDER LIST
# =========================

@app.route("/order_list")
def order_list():

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute("""
        SELECT
            o.id,
            c.customer_name,
            c.phone,
            o.dress_type,
            o.status,
            o.delivery_date
        FROM orders o
        JOIN customers c
        ON o.customer_id = c.id
        ORDER BY o.id DESC
    """)

    orders_data = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template(
        "order_list.html",
        orders=orders_data
    )


# =========================
# UPDATE ORDER STATUS
# =========================

@app.route(
    "/update_order_status/<int:id>",
    methods=["POST"]
)
def update_order_status(id):

    status = request.form.get("status")

    db = get_db_connection()
    cursor = db.cursor()

    sql = """
        UPDATE orders
        SET status = %s
        WHERE id = %s
    """

    values = (
        status,
        id
    )

    cursor.execute(sql, values)

    db.commit()

    cursor.close()
    db.close()

    return redirect(url_for("order_list"))


# =========================
# PAYMENTS
# =========================

@app.route("/payments", methods=["GET", "POST"])
def payments():

    if request.method == "POST":

        customer_id = request.form.get("customer_id")
        total_amount = request.form.get("total_amount")
        paid_amount = request.form.get("paid_amount")

        total = float(total_amount or 0)
        paid = float(paid_amount or 0)

        balance = total - paid

        if paid <= 0:
            payment_status = "Unpaid"

        elif paid < total:
            payment_status = "Partial"

        else:
            payment_status = "Paid"

        db = get_db_connection()
        cursor = db.cursor()

        sql = """
            INSERT INTO payments
            (
                customer_id,
                total_amount,
                paid_amount,
                balance_amount,
                payment_status
            )
            VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            customer_id,
            total,
            paid,
            balance,
            payment_status
        )

        cursor.execute(sql, values)

        db.commit()

        cursor.close()
        db.close()

        return redirect(url_for("payment_list"))

    return render_template("payments.html")


# =========================
# PAYMENT LIST
# =========================

@app.route("/payment_list")
def payment_list():

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute("""
        SELECT
            id,
            customer_id,
            total_amount,
            paid_amount,
            balance_amount,
            payment_status
        FROM payments
        ORDER BY id DESC
    """)

    payments_data = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template(
        "payment_list.html",
        payments=payments_data
    )


# =========================
# DASHBOARD
# =========================

@app.route("/dashboard")
def dashboard():

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM customers"
    )
    total_customers = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM orders"
    )
    total_orders = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM orders
        WHERE status = 'Pending'
    """)
    pending_orders = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM orders
        WHERE status = 'Ready'
    """)
    ready_orders = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COALESCE(SUM(paid_amount), 0)
        FROM payments
    """)
    total_paid = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COALESCE(SUM(balance_amount), 0)
        FROM payments
    """)
    total_balance = cursor.fetchone()[0]

    cursor.close()
    db.close()

    return render_template(
        "dashboard.html",
        total_customers=total_customers,
        total_orders=total_orders,
        pending_orders=pending_orders,
        ready_orders=ready_orders,
        total_paid=total_paid,
        total_balance=total_balance
    )


# =========================
# RUN APPLICATION
# =========================

if __name__ == "__main__":
    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )