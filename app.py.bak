
from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="smartambulance-db.cpk0uw206xyh.ap-south-1.rds.amazonaws.com",
    user="admin",
    password="smartambulance",
    database="smart_ambulance"
)

cursor = db.cursor()

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/request", methods=["GET", "POST"])
def request_ambulance():
    if request.method == "POST":

        patient_name = request.form["patient_name"]
        mobile = request.form["mobile"]
        pickup_location = request.form["pickup_location"]
        emergency_type = request.form["emergency_type"]

        sql = """
        INSERT INTO bookings
        (patient_name, mobile, pickup_location, emergency_type)
        VALUES (%s, %s, %s, %s)
        """

        values = (
            patient_name,
            mobile,
            pickup_location,
            emergency_type
        )

        cursor.execute(sql, values)
        db.commit()

        return redirect("/success")

    return render_template("request.html")


@app.route("/success")
def success():
    return render_template("success.html")


@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/patient-dashboard")
def patient_dashboard():

    cursor.execute("""
        SELECT status
        FROM bookings
        ORDER BY booking_time DESC
        LIMIT 1
    """)

    booking = cursor.fetchone()

    return render_template(
        "patient-dashboard.html",
        booking=booking
    )


@app.route("/booking-history")
def booking_history():

    cursor.execute("""
        SELECT patient_name,
               pickup_location,
               emergency_type,
               status,
               booking_time
        FROM bookings
        ORDER BY booking_time DESC
    """)

    bookings = cursor.fetchall()

    return render_template(
        "booking-history.html",
        bookings=bookings
    )


@app.route("/admin")
def admin():
    return render_template("admin.html")


@app.route("/admin-dashboard")
def admin_dashboard():
    cursor.execute("""
        SELECT id, patient_name, mobile, pickup_location,
               emergency_type, status, booking_time
        FROM bookings
        ORDER BY booking_time DESC
    """)

    bookings = cursor.fetchall()

    return render_template(
        "admin-dashboard.html",
        bookings=bookings
    )

@app.route("/assign/<int:booking_id>")
def assign_booking(booking_id):

    cursor.execute(
        "UPDATE bookings SET status='On The Way' WHERE id=%s",
        (booking_id,)
    )
    db.commit()

    return redirect("/admin-dashboard")
@app.route("/complete/<int:booking_id>")
def complete_booking(booking_id):

    cursor.execute(
        "UPDATE bookings SET status='Completed' WHERE id=%s",
        (booking_id,)
    )
    db.commit()

    return redirect("/admin-dashboard")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
