from flask import Flask, render_template, request, send_file
import pyAesCrypt
import os
from rasShifr import decrypt_file

app = Flask(__name__)

BUFFER_SIZE = 512 * 1024

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/encrypt", methods=["POST"])
def encryption():

    file = request.files["file"]
    password = request.form["password"]

    file.save(file.filename)

    pyAesCrypt.encryptFile(
        str(file),
        str(file) + ".crp",
        password,
        BUFFER_SIZE
    )

    os.remove(file.filename)

    return send_file(file.filename + ".crp", as_attachment=True )



@app.route("/decrypt", methods=["POST"])
def decrypt():
    file = request.files["file"]
    password = request.form["password"]

    file.save(file.filename)

    output = file.filename.replace(".crp", "")

    decrypt_file(file.filename, output, password)

    os.remove(file.filename)

    return send_file(output, as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)
