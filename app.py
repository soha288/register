from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Temporary storage (in-memory)
users = []

@app.route('/')
def home():
    return redirect(url_for('register'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')

        # Save user (temporary)
        users.append({
            'name': name,
            'email': email,
            'password': password
        })

        return f"User {name} registered successfully!"

    return render_template('register.html')


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=3009)
