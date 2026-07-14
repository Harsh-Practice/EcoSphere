from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from werkzeug.security import generate_password_hash, check_password_hash
import matplotlib.pyplot as plt
import io
import base64

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
db = SQLAlchemy(app)
migrate = Migrate(app, db)

# Define SQLAlchemy models
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)
    profile = db.relationship('UserProfile', uselist=False, backref='user')
    # Persisted stats shown on the profile page (survive logout / new sessions)
    carbon_footprint = db.Column(db.Float, nullable=True)
    carpool_trips = db.Column(db.Integer, nullable=False, default=0)

class UserProfile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=False)
    twitter = db.Column(db.String(150))
    linkedin = db.Column(db.String(150))
    github = db.Column(db.String(150))
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

class Carpool(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    pickup_location = db.Column(db.String(150), nullable=False)
    destination = db.Column(db.String(150), nullable=False)
    available_seats = db.Column(db.Integer, nullable=False)
    departure_time = db.Column(db.String(50), nullable=False)
    distance = db.Column(db.Float, nullable=False)
    cost_per_person = db.Column(db.Float, nullable=False, default=0.0)
    vehicle_type = db.Column(db.String(20), nullable=False)

@app.before_request
def setup_db():
    db.create_all()

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            session['user_id'] = user.id
            return redirect(url_for('index'))
        return 'Invalid username or password'
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        hashed_password = generate_password_hash(password, method='pbkdf2:sha256')
        new_user = User(username=username, password=hashed_password)
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('login'))
    return render_template('signup.html')

@app.route('/tips', methods=['GET', 'POST'])
def tips():
    if request.method == 'POST':
        carpool_name = request.form['carpoolName']
        pickup_location = request.form['pickupLocation']
        destination = request.form['destination']
        available_seats = int(request.form['availableSeats'])
        departure_time = request.form['departureTime']
        distance = float(request.form['distance'])
        vehicle_type = request.form['vehicleType']

        # Calculate cost per person based on vehicle type, distance, and number of seats
        if vehicle_type == 'four_wheeler':
            total_cost = 0.4 * distance  # Base cost for four wheeler
        elif vehicle_type == 'two_wheeler':
            total_cost = 0.2 * distance  # Base cost for two wheeler
        else:
            return 'Invalid vehicle type'

        # Adjust cost based on available seats
        cost_per_person = total_cost / available_seats

        # Convert cost to local currency
        conversion_rate = 83.56
        cost_per_person = cost_per_person * conversion_rate

        new_carpool = Carpool(
            name=carpool_name,
            pickup_location=pickup_location,
            destination=destination,
            available_seats=available_seats,
            departure_time=departure_time,
            distance=distance,
            cost_per_person=cost_per_person,
            vehicle_type=vehicle_type
        )
        db.session.add(new_carpool)
        db.session.commit()
        return redirect(url_for('tips'))
    
    carpools = Carpool.query.filter(Carpool.available_seats > 0).all()
    return render_template('tips.html', carpools=carpools)

@app.route('/join_carpool/<int:carpool_id>', methods=['POST'])
def join_carpool(carpool_id):
    carpool = Carpool.query.get(carpool_id)
    if carpool and carpool.available_seats > 0:
        carpool.available_seats -= 1

        if 'user_id' in session:
            user = User.query.get(session['user_id'])
            if user:
                user.carpool_trips = (user.carpool_trips or 0) + 1

        db.session.commit()
        # Set success message in session
        session['join_message'] = f"You have successfully joined the carpool '{carpool.name}'."
    return redirect(url_for('tips'))

@app.route('/calculate', methods=['GET', 'POST'])
def calculate():
    if request.method == 'POST':
        # Retrieve form data
        miles_driven = float(request.form['milesDriven'])
        fuel_efficiency = float(request.form['fuelEfficiency'])
        public_transport = float(request.form['publicTransport'])
        electricity_bill = float(request.form['electricityBill'])
        heating_type = request.form['heatingType']
        household_size = float(request.form['householdSize'])
        meat_consumption = float(request.form['meatConsumption'])
        dairy_consumption = float(request.form['dairyConsumption'])
        local_food = request.form['localFood'] == 'yes'
        trash_bags = float(request.form['trashBags'])
        recycle = request.form['recycle'] == 'yes'
        compost = request.form['compost'] == 'yes'

        # Placeholder calculation for the carbon footprint
        carbon_footprint = (miles_driven / fuel_efficiency * 19.6) + \
                           (public_transport * 0.4) + \
                           (electricity_bill * 0.7) + \
                           (heating_type == 'gas' and 1 or heating_type == 'electric' and 0.5 or 1.2) + \
                           (meat_consumption * 2.5) + \
                           (dairy_consumption * 1.5) + \
                           (local_food and -1 or 1) + \
                           (trash_bags * 0.3) + \
                           (recycle and -0.5 or 0.5) + \
                           (compost and -0.5 or 0.5)

        global_emission = 35.8  # Global CO2 emissions for 2023 in Gt

        # Create the pie chart
        labels = ['User Emission', 'Remaining Global Emission']
        sizes = [carbon_footprint / 1000, global_emission - (carbon_footprint / 1000)]
        colors = ['#ff9999','#66b3ff']
        explode = (0.1, 0)  # explode the 1st slice (User Emission)

        fig, ax = plt.subplots()
        ax.pie(sizes, explode=explode, labels=labels, colors=colors,
               autopct='%1.1f%%', shadow=True, startangle=90)
        ax.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.

        # Save it to a temporary buffer
        buf = io.BytesIO()
        plt.savefig(buf, format='png')
        buf.seek(0)
        chart_url = base64.b64encode(buf.getvalue()).decode()
        buf.close()

        # Persist the latest result on the user's account when logged in
        if 'user_id' in session:
            user = User.query.get(session['user_id'])
            if user:
                user.carbon_footprint = carbon_footprint
                db.session.commit()

        return render_template('calculate.html', carbon_footprint=carbon_footprint, chart_url=chart_url)
    
    return render_template('calculate.html')

@app.route('/learn_more')
def learn_more():
    return render_template('learn_more.html')

@app.route('/logout', methods=['GET', 'POST'])
def logout():
    session.pop('user_id', None)
    return redirect(url_for('index'))

@app.route('/profile', methods=['GET', 'POST'])
def profile():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user = User.query.get(session['user_id'])
    if request.method == 'POST':
        name = request.form['name']
        title = request.form['title']
        description = request.form['description']
        twitter = request.form['twitter']
        linkedin = request.form['linkedin']
        github = request.form['github']
        
        if user.profile:
            user.profile.name = name
            user.profile.title = title
            user.profile.description = description
            user.profile.twitter = twitter
            user.profile.linkedin = linkedin
            user.profile.github = github
        else:
            user.profile = UserProfile(
                name=name,
                title=title,
                description=description,
                twitter=twitter,
                linkedin=linkedin,
                github=github,
                user=user
            )
        
        db.session.commit()
        return redirect(url_for('profile'))

    last_footprint = user.carbon_footprint
    carpool_trips = user.carpool_trips or 0

    if last_footprint is None:
        sustainability_level = 'Getting Started'
    elif last_footprint < 30:
        sustainability_level = 'Eco Champion'
    elif last_footprint < 60:
        sustainability_level = 'Eco Conscious'
    else:
        sustainability_level = 'Room to Improve'

    return render_template(
        'profile.html',
        user=user,
        last_footprint=last_footprint,
        carpool_trips=carpool_trips,
        sustainability_level=sustainability_level
    )

if __name__ == '__main__':
    app.run(debug=True)
