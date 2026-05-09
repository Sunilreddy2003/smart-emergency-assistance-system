from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///emergency.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# DATABASE MODEL
class User(db.Model):

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    emergency_contact = db.Column(db.String(20))

# HOME PAGE
@app.route('/')
def home():

    return render_template('index.html')

# REGISTER PAGE
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        try:

            name = request.form['name']
            phone = request.form['phone']
            emergency_contact = request.form['emergency_contact']

            user = User(
                name=name,
                phone=phone,
                emergency_contact=emergency_contact
            )

            db.session.add(user)
            db.session.commit()

            print("User Registered Successfully!")

            return redirect('/dashboard')

        except Exception as e:

            return f"Error: {e}"

    return render_template('register.html')

# DASHBOARD
@app.route('/dashboard')
def dashboard():

    return render_template('dashboard.html')

# EMERGENCY ALERT
@app.route('/send_alert')
def send_alert():

    print("Emergency Alert Sent!")

    return "Emergency Alert Sent Successfully!"

# MAIN
if __name__ == '__main__':

    with app.app_context():
        db.create_all()

    app.run(host='127.0.0.1', port=5000, debug=True)