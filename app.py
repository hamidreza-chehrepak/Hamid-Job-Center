
import sqlite3
import os

from flask import (
    Flask, render_template, request, send_from_directory,
    session, redirect, url_for
)

from werkzeug.utils import secure_filename
from werkzeug.security import check_password_hash

app = Flask(__name__)

# Security settings
app.secret_key = os.environ["SECRET_KEY"]

ADMIN_USERNAME = os.environ["ADMIN_USERNAME"]
ADMIN_PASSWORD_HASH = os.environ["ADMIN_PASSWORD_HASH"]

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

    if not filename:
        return "Invalid filename", 400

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


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':

        username = request.form.get('username', '')
        password = request.form.get('password', '')

        if (
            username == ADMIN_USERNAME
            and check_password_hash(ADMIN_PASSWORD_HASH, password)
        ):
            session.clear()
            session['admin_logged_in'] = True
            return redirect(url_for('admin'))

        return "Invalid username or password", 401

    return '''
        <form method="POST">
            <h2>Admin Login</h2>
            <input name="username" placeholder="Username" required>
            <input name="password" type="password" placeholder="Password" required>
            <button type="submit">Login</button>
        </form>
    '''


@app.route('/admin')
def admin():

    if not session.get('admin_logged_in'):
        return redirect(url_for('login'))

    connection = sqlite3.connect('jobs.db')
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM applicants")
    applicants = cursor.fetchall()

    connection.close()

    return render_template("admin.html", applicants=applicants)


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


@app.route('/uploads/<filename>')
def download_resume(filename):

    if not session.get('admin_logged_in'):
        return redirect(url_for('login'))

    return send_from_directory(
        app.config['UPLOAD_FOLDER'],
        filename,
        as_attachment=True
    )


if __name__ == '__main__':
    app.run(debug=False)
