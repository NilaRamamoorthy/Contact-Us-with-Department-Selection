from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "supersecretkey"  # required for flash messages

# In-memory storage for contacts
contacts = []

@app.route("/contact", methods=["GET"])
def contact_form():
    return render_template("contact.html")

@app.route("/submit", methods=["POST"])
def submit_contact():
    name = request.form.get("name")
    email = request.form.get("email")
    message = request.form.get("message")
    department = request.form.get("department")
    source = request.args.get("source", "website")

    if not name or not email or not message or not department:
        flash("All fields are required!", "danger")
        return redirect(url_for("contact_form"))

    contacts.append({
        "name": name,
        "email": email,
        "message": message,
        "department": department,
        "source": source
    })

    flash(f"Thank you {name}! Your message has been sent to {department} department.", "success")
    return redirect(url_for("thank_you"))

@app.route("/contact/thank-you")
def thank_you():
    return render_template("thank_you.html")

@app.route("/contact/<department>")
def contact_department(department):
    # Filter contacts by department
    filtered = [c for c in contacts if c["department"].lower() == department.lower()]
    return {"department": department, "contacts": filtered}

if __name__ == "__main__":
    app.run(debug=False)
