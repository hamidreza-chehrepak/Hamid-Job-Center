import sqlite3
import os
from flask import Flask, render_template, request, send_from_directory
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


@app.route('/')
def home():
    return render_template("Hamid.html")


@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    phone = request.form['phone']

    file = request.files['resume']
    filename = secure_filename(file.filename)
    file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

    connection = sqlite3.connect('jobs.db')
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO applicants (name, phone, resume) VALUES (?, ?, ?)",
        (name, phone, filename)
    )

    connection.commit()
    connection.close()

    return "Resume submitted successfully!"


@app.route('/admin')
def admin():
    connection = sqlite3.connect('jobs.db')
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM applicants")
    applicants = cursor.fetchall()

    connection.close()

    return render_template("admin.html", applicants=applicants)


@app.route('/uploads/<filename>')
def download_resume(filename):
    return send_from_directory(
        app.config['UPLOAD_FOLDER'],
        filename,
        as_attachment=True
    )


if __name__ == '__main__':
    app.run(debug=True)