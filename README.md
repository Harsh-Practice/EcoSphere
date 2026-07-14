# 🌱 EcoSphere – Carbon Footprint & Sustainable Living Platform

EcoSphere is a Flask-based web application that helps users understand and reduce their carbon footprint through personalized emission calculations, sustainability tips, and carpooling support. The platform promotes environmentally conscious living by combining carbon tracking with practical green solutions.

---

## ✨ Features

### 🌍 Carbon Footprint Calculator
- Calculate personal carbon emissions based on:
  - Transportation
  - Household energy consumption
  - Food habits
  - Waste generation
- View estimated CO₂ emissions instantly.

### 🚗 Carpooling Support
- Create or join carpool trips.
- Encourage shared transportation to reduce emissions.

### 👤 User Authentication
- Secure user registration and login.
- Password hashing for security.
- Personalized user profiles.

### 📊 Dashboard
- View your carbon footprint summary.
- Track your sustainability activities.
- Display emission statistics and visualizations.

### 📈 Emission Visualization
- Carbon emission graphs generated using Matplotlib.
- Easy-to-understand visual representation of environmental impact.

### 🌿 Sustainability Tips
- Learn practical ways to reduce your carbon footprint.
- Eco-friendly lifestyle recommendations.

### 🎨 Responsive Interface
- Clean Flask + HTML/CSS interface.
- User-friendly navigation and layout.

---

# 🛠 Tech Stack

| Layer | Technology |
|--------|------------|
| Backend | Python, Flask |
| Database | SQLite |
| ORM | SQLAlchemy |
| Authentication | Flask Sessions |
| Frontend | HTML, CSS, JavaScript |
| Charts | Matplotlib |
| Database Migration | Flask-Migrate |

---

# 📂 Project Structure

```
EcoSphere/
│
├── app.py
├── requirements.txt
├── migrations/
├── static/
│   ├── styles.css
│   ├── script.js
│   ├── uploads/
│   └── images/
├── templates/
│   ├── index.html
│   ├── calculate.html
│   ├── profile.html
│   ├── tips.html
│   ├── login.html
│   └── signup.html
└── .gitignore
```

---

# 🚀 Installation

## Clone the repository

```bash
git clone https://github.com/yourusername/EcoSphere.git
cd EcoSphere
```

## Create a virtual environment

```bash
python -m venv .venv
```

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

## Install dependencies

```bash
pip install -r requirements.txt
```

## Run the application

```bash
python app.py
```

Open your browser and visit

```
http://127.0.0.1:5000
```

---

# 🎯 Project Highlights

- Carbon footprint estimation
- Sustainable lifestyle recommendations
- Carpooling feature
- Secure authentication
- Data visualization with Matplotlib
- Responsive user interface
- SQLite database integration

---

# 📚 Future Improvements

- Store profile statistics permanently in the database.
- Cloud image storage (Cloudinary).
- Interactive analytics dashboard.
- Email notifications.
- Leaderboard for sustainability achievements.
- Carbon footprint history and trends.
- Real-time carpool matching.
- Deployment on Render or PythonAnywhere.

---

# 👨‍💻 Developer

**Harsh Singh**

Computer Science Engineering Student

Built as an academic full-stack project to promote sustainable living using Python and Flask.

---

# ⭐ If you found this project useful, consider giving it a star.
