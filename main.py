from flask import Flask, render_template, request
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/", methods=["GET", "POST"])
def upload():

    message = ""

    if request.method == "POST":

        file = request.files["file"]

        if file:

            path = os.path.join(
                app.config["UPLOAD_FOLDER"],
                file.filename
            )

            file.save(path)

            message = "File uploaded!"

    return render_template(
        "index.html",
        message=message
    )

if __name__ == "__main__":
    app.run(debug=True)
