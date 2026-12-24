
from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
import os

app = Flask(__name__)

app.secret_key = os.environ.get("SECRET_KEY")
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD")

if not app.secret_key or not ADMIN_PASSWORD:
    raise RuntimeError("Please set SECRET_KEY and ADMIN_PASSWORD first.")


def create_table():
    conn = sqlite3.connect("events.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            phone TEXT NOT NULL
        )
    """)
    # Remove duplicate email entries, keeping the first registration
    conn.execute("""
    DELETE FROM registrations
    WHERE id NOT IN (
        SELECT MIN(id)
        FROM registrations
        GROUP BY email
    )
""")

# Prevent future duplicate email registrations
    conn.execute("""
    CREATE UNIQUE INDEX IF NOT EXISTS idx_unique_email
    ON registrations(email)
""")
    conn.commit()
    conn.close()



   

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]

        # Validate phone number
        if not phone.isdigit() or len(phone) != 10:
            message = "Please enter a valid 10-digit phone number."

        else:
            conn = sqlite3.connect("events.db")

            try:
                conn.execute(
                    "INSERT INTO registrations (name, email, phone) VALUES (?, ?, ?)",
                    (name, email, phone)
                )
                conn.commit()
                message = "Registration successful!"

            except sqlite3.IntegrityError:
                message = "This email is already registered!"

            finally:
                conn.close()

    return render_template("index.html", message=message)






@app.route("/admin", methods=["GET", "POST"])
def admin():
    if request.method == "POST":
        password = request.form["password"]

        if password == ADMIN_PASSWORD:
            session["admin"] = True
            return redirect(url_for("admin"))

        return render_template(
            "admin_login.html",
            error="Incorrect password!"
        )

    if not session.get("admin"):
        return render_template("admin_login.html", error="")

    conn = sqlite3.connect("events.db")
    conn.row_factory = sqlite3.Row

    registrations = conn.execute(
        "SELECT * FROM registrations ORDER BY id ASC"
    ).fetchall()

    total_registrations = conn.execute(
        "SELECT COUNT(*) FROM registrations"
    ).fetchone()[0]

    conn.close()

    return render_template(
        "admin.html",
        registrations=registrations,
        total_registrations=total_registrations
    )


@app.route("/delete/<int:registration_id>", methods=["POST"])
def delete_registration(registration_id):
    if not session.get("admin"):
        return redirect(url_for("admin"))

    conn = sqlite3.connect("events.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM registrations WHERE id = ?",
        (registration_id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("admin"))


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("admin"))


if __name__ == "__main__":
    create_table()
    app.run(debug=True)
