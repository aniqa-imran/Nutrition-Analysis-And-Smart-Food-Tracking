# 🥗 NutriTrack AI

NutriTrack AI is an AI-powered nutrition analysis and smart food tracking web application developed using Python and Flask.

The application helps users track their daily meals, monitor nutrition intake, record water consumption, analyze nutritional progress, and receive personalized nutrition recommendations.

---

## ✨ Features

### 🔐 User Authentication
- User registration
- User login
- Secure session-based authentication
- Logout functionality

### 📷 AI Food Scanner
- Upload food images
- Food recognition interface
- Nutrition information based on recognized food

### 🍽️ Meal Tracker
- Add daily meals
- Select meal type
- Select food
- Enter quantity in grams
- Automatically calculate nutrition values
- Track calories, protein, carbohydrates, and fat
- View today's meals

### 📊 Nutrition Analytics
- View nutritional intake
- Analyze calorie consumption
- Monitor protein intake
- Monitor carbohydrate intake
- Monitor fat intake
- View nutrition progress and daily data

### 💡 AI Recommendations
- Personalized nutrition insights
- Protein recommendations
- Healthy carbohydrate suggestions
- Healthy fat suggestions
- Calorie intake suggestions
- Hydration recommendations
- Vegetable and balanced diet suggestions

### 💧 Water Tracker
- Record daily water intake
- Add water in milliliters
- Quick-add options
- Track daily hydration progress
- View today's water log
- 2,000 ml daily hydration target

### 👤 User Profile
- View user information
- Display account status
- Quick logout option

### 📱 Responsive UI
- Responsive dashboard
- Mobile-friendly sidebar
- Clean nutrition cards
- Interactive navigation
- Modern user interface

---

## 🛠️ Technologies Used

### Frontend
- HTML5
- CSS3
- JavaScript
- Chart.js

### Backend
- Python
- Flask
- Flask-CORS
- Flask-SQLAlchemy

### Database
- SQLite

### AI / Data Processing
- Python
- Pillow
- Requests

### Development Tools
- Visual Studio Code
- Git
- GitHub

---
Clone the repository: git clone https://github.com/aniqa-imran/Nutrition-Analysis-And-Smart-Food-Tracking

## 📁 Project Structure

NutriTrack-AI/
│
├── app.py
├── requirements.txt
├── README.md
│
├── database/
│   ├── extensions.py
│   └── nutritrack.db
│
├── models/
│   └── models.py
│
├── routes/
│   ├── auth.py
│   ├── meals.py
│   ├── scanner.py
│   └── features.py
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── meals.html
│   ├── analytics.html
│   ├── recommendations.html
│   ├── water.html
│   └── scanner.html
│
└── static/
    └── css/
        ├── dashboard.css
        └── ...
