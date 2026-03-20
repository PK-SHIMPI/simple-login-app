from flask import Flask, render_template, request

app = Flask(__name__)

# Dummy data store (for demo)
users = []

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def validate():
    username = request.form['username']
    password = request.form['password']

    # Save data in list
    users.append({"username": username, "password": password})

    return render_template('dashboard.html', users=users)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)