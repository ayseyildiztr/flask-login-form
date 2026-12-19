from flask import Flask, render_template, request


app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def login():
    message = ""
    message_type = ""

    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        if not email or not password:
            message = "Lütfen tüm alanları doldurun."
            message_type = "error"
        else:
            message = "Bu bir arayüz demosudur; hesap doğrulaması henüz bağlı değil."
            message_type = "info"

    return render_template("login.html", message=message, message_type=message_type)


if __name__ == "__main__":
    app.run(debug=True)