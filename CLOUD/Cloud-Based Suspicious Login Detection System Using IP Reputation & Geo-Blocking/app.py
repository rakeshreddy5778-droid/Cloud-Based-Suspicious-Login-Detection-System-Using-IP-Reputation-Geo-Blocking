from flask import Flask,render_template,request,redirect,session

from modules.signup_module import signup_user
from modules.login_module import get_user
from modules.ip_extraction import get_ip
from modules.geo_location import get_geo
from modules.ip_reputation import check_ip
from modules.vpn_detection import check_vpn
from modules.risk_engine import calculate_risk
from modules.decision_engine import decide
from modules.otp_email import send_otp

app = Flask(__name__)
app.secret_key="secret123"

@app.route("/")
def login():
    return render_template("login.html")

@app.route("/signup")
def signup():
    return render_template("signup.html")

@app.route("/signup_user",methods=["POST"])
def signup_user_route():

    data={
    "name":request.form["name"],
    "email":request.form["email"],
    "password":request.form["password"],
    "phone":request.form["phone"],
    "country":request.form["country"],
    "city":request.form["city"]
    }

    signup_user(data)

    return redirect("/")

@app.route("/login_user",methods=["POST"])
def login_user():

    email=request.form["email"]
    password=request.form["password"]

    user=get_user(email)

    if not user or user["password"]!=password:
        return "Invalid Login"

    ip=get_ip(request)

    geo=get_geo(ip)

    ip_score=check_ip(ip)

    vpn=check_vpn(ip)

    risk=calculate_risk(user,geo,ip_score,vpn)

    decision=decide(risk)

    if decision=="allow":

        session["user"]=email

        return redirect("/dashboard")

    if decision=="otp":

        otp=send_otp(email)

        session["otp"]=otp
        session["temp_user"]=email

        return render_template("otp_verify.html")

    return render_template("blocked.html")

@app.route("/verify_otp",methods=["POST"])
def verify():

    user_otp=request.form["otp"]

    if user_otp==session["otp"]:

        session["user"]=session["temp_user"]

        return redirect("/dashboard")

    return "Invalid OTP"

@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/")

    return render_template("dashboard.html",user=session["user"])

app.run(debug=True)