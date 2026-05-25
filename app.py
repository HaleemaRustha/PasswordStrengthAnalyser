from flask import Flask, render_template, request
import re

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    strength = ""
    feedback = []

    if request.method == "POST":

        password = request.form["password"]
        score = 0

        if len(password) >= 8:
            score += 1
        else:
            feedback.append("Password should be at least 8 characters long.")

        if re.search(r"[A-Z]", password):
            score += 1
        else:
            feedback.append("Add at least one uppercase letter.")

        if re.search(r"[a-z]", password):
            score += 1
        else:
            feedback.append("Add at least one lowercase letter.")

        if re.search(r"\d", password):
            score += 1
        else:
            feedback.append("Add at least one number.")

        if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            score += 1
        else:
            feedback.append("Add at least one special character.")

        if score <= 2:
            strength = "Weak"
        elif score <= 4:
            strength = "Medium"
        else:
            strength = "Strong"

    return render_template("index.html",
                           strength=strength,
                           feedback=feedback)

if __name__ == "__main__":
    app.run(debug=True)