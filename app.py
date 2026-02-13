from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET"])
def contact():
    return render_template("contact.html")

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form["name"]
    email = request.form["email"]
    message = request.form["message"]

    # Print data to terminal (testing)
    print("Name:", name)
    print("Email:", email)
    print("Message:", message)

    return """
        <h2>Message Sent Successfully ✅</h2>
        <p>Thank you for contacting me.</p>
        <a href="/">Go Back</a>
    """

if __name__ == "__main__":
    app.run(debug=True)
