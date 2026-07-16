from flask import Flask, render_template, request, redirect, session
import mysql.connector
import random
import boto3
from datetime import datetime, timedelta

app = Flask(__name__)

app.secret_key = "smartambulance_secret"


# ================= DATABASE =================

db = mysql.connector.connect(
    host="smartambulance-db.cpk0uw206xyh.ap-south-1.rds.amazonaws.com",
    user="admin",
    password="smartambulance",
    database="smart_ambulance"
)

cursor = db.cursor()


# ================= AWS SNS =================

sns = boto3.client(
    "sns",
    region_name="ap-south-1"
)

TOPIC_ARN = "arn:aws:sns:ap-south-1:556183271661:smartambulance-alerts"



# ================= HOME =================

@app.route("/")
def home():
    return render_template("index.html")



# ================= REQUEST AMBULANCE =================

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
        VALUES (%s,%s,%s,%s)
        """


        cursor.execute(
            sql,
            (
                patient_name,
                mobile,
                pickup_location,
                emergency_type
            )
        )

        db.commit()


        message = f"""
🚑 Smart Ambulance Alert

New Ambulance Request Received

Patient Name: {patient_name}
Mobile: {mobile}
Location: {pickup_location}
Emergency: {emergency_type}

Please take immediate action.
"""


        sns.publish(
            TopicArn=TOPIC_ARN,
            Subject="New Ambulance Request",
            Message=message
        )


        return redirect("/success")


    return render_template("request.html")



@app.route("/success")
def success():

    return render_template("success.html")



# ================= LOGIN =================


@app.route("/login")
def login():

    return render_template("login.html")



# ================= SEND OTP =================


@app.route("/send-otp", methods=["POST"])
def send_otp():

    mobile = request.form["mobile"]


    otp = str(random.randint(100000,999999))
    print("GENERATED OTP:", otp)
    print("MOBILE:", mobile)

    expiry = datetime.now() + timedelta(minutes=5)



    cursor.execute(
        """
        UPDATE bookings
        SET otp=%s,
            otp_expiry=%s
        WHERE mobile=%s
        ORDER BY id DESC
        LIMIT 1
        """,
        (
            otp,
            expiry,
            mobile
        )
    )


    db.commit()



    try:

        sns.publish(
            PhoneNumber="+91"+mobile,
            Message=f"Your Smart Ambulance OTP is {otp}. Valid for 5 minutes."
        )


        return {
             "status": "success",
             "message": "OTP Sent Successfully"

        }



    except Exception as e:

        return f"Error sending OTP: {str(e)}"



# ================= VERIFY OTP =================


@app.route("/verify-otp", methods=["POST"])
def verify_otp():

    mobile = request.form["mobile"]

    entered_otp = request.form["otp"]



    cursor.execute(
        """
        SELECT otp, otp_expiry
        FROM bookings
        WHERE mobile=%s
        ORDER BY id DESC
        LIMIT 1
        """,
        (mobile,)
    )


    booking = cursor.fetchone()



    if booking is None:

        return "Mobile number not found"



    saved_otp = booking[0]

    expiry = booking[1]



    if str(saved_otp) == str(entered_otp):


        if datetime.now() <= expiry:


            session["mobile"] = mobile


            return redirect("/patient-dashboard")


        else:

            return "OTP Expired"



    else:

        return "Invalid OTP"
# ================= PATIENT DASHBOARD =================


@app.route("/patient-dashboard")
def patient_dashboard():

    mobile = session.get("mobile")


    cursor.execute(
        """
        SELECT patient_name,
               pickup_location,
               emergency_type,
               status,
               booking_time
        FROM bookings
        WHERE mobile=%s
        ORDER BY booking_time DESC
        LIMIT 1
        """,
        (mobile,)
    )


    booking = cursor.fetchone()


    return render_template(
        "patient-dashboard.html",
        booking=booking
    )




# ================= BOOKING HISTORY =================


@app.route("/booking-history")
def booking_history():

    if "mobile" not in session:
        return redirect("/login")

    mobile = session["mobile"]

    history_cursor = db.cursor(dictionary=True)

    history_cursor.execute("""
        SELECT patient_name,
               pickup_location,
               emergency_type,
               status,
               booking_time
        FROM bookings
        WHERE mobile = %s
        ORDER BY booking_time DESC
    """, (mobile,))

    bookings = history_cursor.fetchall()

    history_cursor.close()

    return render_template(
        "booking-history.html",
        bookings=bookings
    )

# ================= ADMIN =================


@app.route("/admin")
def admin():

    return render_template("admin.html")




@app.route("/admin-dashboard")
def admin_dashboard():


    cursor.execute(
        """
        SELECT id,
               patient_name,
               mobile,
               pickup_location,
               emergency_type,
               status,
               booking_time
        FROM bookings
        ORDER BY booking_time DESC
        """
    )


    bookings = cursor.fetchall()



    return render_template(
        "admin-dashboard.html",
        bookings=bookings
    )




# ================= ADMIN ACTIONS =================


@app.route("/assign/<int:booking_id>")
def assign_booking(booking_id):


    cursor.execute(
        """
        UPDATE bookings
        SET status='On The Way'
        WHERE id=%s
        """,
        (booking_id,)
    )


    db.commit()


    return redirect("/admin-dashboard")




@app.route("/complete/<int:booking_id>")
def complete_booking(booking_id):


    cursor.execute(
        """
        UPDATE bookings
        SET status='Completed'
        WHERE id=%s
        """,
        (booking_id,)
    )


    db.commit()


    return redirect("/admin-dashboard")




@app.route("/cancel-booking/<int:booking_id>")
def cancel_booking(booking_id):


    cursor.execute(
        """
        UPDATE bookings
        SET status='Cancelled'
        WHERE id=%s
        """,
        (booking_id,)
    )


    db.commit()


    return redirect("/booking-history")





# ================= RUN =================


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
