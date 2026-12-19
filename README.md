
# 🏥 WaitWise – Smart Hospital Queue and Waiting Time Predictor

## 1. Project Overview

WaitWise is a smart hospital queue management system developed using Python, Streamlit, SQLite, and Machine Learning.

The main purpose of this project is to reduce patient waiting time and improve hospital queue management.

It allows patients to register, track their queue position, and view their estimated waiting time. Hospital administrators can manage patient records and monitor queue information through an admin dashboard.

## 2. Project Objectives

- Reduce patient waiting time.
- Manage hospital queues efficiently.
- Provide estimated waiting time predictions.
- Simplify patient registration.
- Help administrators monitor patient information.
- Improve hospital management using Machine Learning.

## 3. Features

### Patient Registration
- Register new patients.
- Enter patient name and age.
- Select hospital department.
- Enter symptoms.
- Generate a unique queue token.

### Waiting Time Prediction
- Predict estimated patient waiting time.
- Use a Random Forest Regressor algorithm.
- Consider queue size and other input features.

### Live Queue Tracking
- View department-wise patient queues.
- Check patient token numbers.
- View queue positions.
- Monitor patient status.
- Refresh queue information.

### Admin Dashboard
- Admin login.
- View total registered patients.
- View waiting patients.
- Update patient status.
- Delete patient records.
- Download patient records as CSV.
- View department statistics and charts.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | User interface |
| SQLite | Database |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| Random Forest | Waiting time prediction |
| Joblib | Save and load ML model |
| Matplotlib | Dashboard charts |
| Python-dotenv | Environment variables |

## 5. Machine Learning Algorithm

**Algorithm:** Random Forest Regressor

The system uses the following features to predict waiting time:

- Number of patients ahead in the queue.
- Average consultation time.
- Number of available doctors.
- Current hour.
- Hospital department.

The model is trained using synthetic sample data.

Note: The prediction model is an academic demonstration and has not been clinically validated for real hospital use.

## 6. Project Structure

```text
WaitWise/
│
├── app.py
├── settings.py
├── db_connection.py
├── waiting_time_prediction.py
├── patient_registration.py
├── queue_tracking.py
├── admin_dashboard.py
├── train_model.py
├── helper.py
│
├── requirements.txt
├── README.md
├── .env
├── .gitignore
├── sample_patients.csv
└── style.css
```

Automatically generated files:

- waitwise.db
- waitwise_model.pkl

## 7. Installation and Setup

### Step 1: Install Python

Install Python 3.11.9.

Download:
https://www.python.org/downloads/

### Step 2: Open Project in VS Code

Open your WaitWise project folder in Visual Studio Code.

### Step 3: Create Virtual Environment

Open the VS Code terminal and execute:

```bash
py -3.11 -m venv venv
```

### Step 4: Activate Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Train Machine Learning Model

```bash
python train_model.py
```

This generates the model file:

```text
waitwise_model.pkl
```

### Step 7: Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

Default local address:

http://localhost:8501

## 8. Admin Login

Default demonstration credentials:

Username: admin

Password: admin123

Important: Change the default credentials in your `.env` file before sharing or deploying the application.

## 9. Database

WaitWise uses SQLite to store patient information.

Database file:

```text
waitwise.db
```

The database stores:

- Patient ID
- Token number
- Patient name
- Age
- Department
- Symptoms
- Patient status
- Registration date
- Consultation timestamps

## 10. Advantages

- Easy to use.
- Reduces manual queue management.
- Provides estimated waiting times.
- Supports department-wise queue tracking.
- Provides a centralized admin dashboard.
- Uses free and open-source technologies.

## 11. Limitations

- Uses synthetic training data.
- Predictions may not match actual hospital waiting times.
- Queue refresh is manual.
- Uses a local SQLite database.
- Not designed for real clinical deployment.

## 12. Future Enhancements

- Automatic live queue updates.
- SMS and email notifications.
- Doctor availability management.
- Multiple hospital support.
- Mobile application integration.
- Real hospital data for model training.
- Secure patient authentication.
- Cloud database integration.

## 13. Conclusion

WaitWise provides a smart and simple solution for hospital queue management.

It combines Machine Learning and web technologies to estimate patient waiting times, manage patient registrations, track queues, and support hospital administrators.

The project demonstrates how technology can help improve hospital queue management and patient experience.

---

**Project Name:** WaitWise

**Project Title:** Smart Hospital Queue and Waiting Time Predictor

**Technology:** Python, Streamlit, SQLite, Machine Learning

**Version:** 1.0.0

