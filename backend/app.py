from flask import Flask, request, render_template
from datetime import datetime

app = Flask(__name__, template_folder="frontend")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return "<h2>About the Program</h2><p>A 2-day full-stack bootcamp covering HTML, CSS, Python, SQL, and deployment.</p>"

@app.route("/register", methods=["POST"])
def register():

    full_name = request.form.get("full_name", "").strip()
    email = request.form.get("email", "").strip().lower()
    course = request.form.get("course", "")
    enroll_date = request.form.get("enroll_date", "")
    phone = request.form.get("phone", "").strip()
    remarks = request.form.get("remarks", "").strip()

    errors = []

    if not full_name or len(full_name) < 2:
        errors.append("Full name must be at least 2 characters.")

    if not email or "@" not in email:
        errors.append("Valid email address is required.")

    if not course:
        errors.append("Please select a course.")

    if errors:
        return f"<h2>Validation Failed</h2><ul>{''.join(f'<li>{e}</li>' for e in errors)}</ul><a href='/'>Go Back</a>", 400

    submission_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print(f"NEW REGISTRATION: {full_name} | {email}")

    return f"""
        <h2>Registration Successful!</h2>
        <p>Thank you, <strong>{full_name}</strong>!</p>

        <p>
        <strong>Email:</strong> {email}<br>
        <strong>Course:</strong> {course}<br>
        <strong>Enrollment:</strong> {enroll_date or 'Not specified'}<br>
        <strong>Submitted:</strong> {submission_time}
        </p>

        <a href="/">Go Back</a>
    """

@app.route("/myprofile")
def myprofile():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Sinduja Profile</title>

        <style>
            body{
                margin:0;
                padding:0;
                font-family: Arial, sans-serif;
                background: linear-gradient(to right, #dfe9f3, #ffffff);
                display:flex;
                justify-content:center;
                align-items:center;
                height:100vh;
            }

            .card{
                background:white;
                padding:40px;
                border-radius:20px;
                box-shadow:0 8px 20px rgba(0,0,0,0.15);
                text-align:center;
                width:400px;
            }

            img{
                width:250px;
                border-radius:15px;
                margin-top:20px;
            }

            h1{
                color:#2c3e50;
                margin-bottom:10px;
            }

            p{
                color:#555;
                font-size:18px;
            }

            .tag{
                margin-top:15px;
                display:inline-block;
                background:#2563eb;
                color:white;
                padding:8px 16px;
                border-radius:20px;
                font-size:14px;
            }
        </style>
    </head>

    <body>

        <div class="card">

            <h1>Hello! I'm Sinduja 👋</h1>

            <p>
                I am learning Flask and Web Development.
            </p>

            <span class="tag">
                Full Stack Learner 🚀
            </span>

            <br>

            <img src="https://images.unsplash.com/photo-1506744038136-46273834b3fb">

        </div>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True, port=8000)