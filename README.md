# Expense-Tracker
Developed a full-stack Expense Tracker web application using Flask and SQLite. Implemented user authentication (login/signup), session management, and CRUD operations for managing expenses. Enabled user-specific data handling to ensure secure and personalized expense tracking.
# 💰 Expense Tracker Web Application

## 📌 Overview

The Expense Tracker is a full-stack web application built using Flask and SQLite that allows users to manage their daily expenses efficiently. It supports user authentication and ensures that each user can securely access and manage only their own data.

---

## 🚀 Features

* 🔐 User Authentication (Signup & Login)
* 👤 Session Management (User-specific access)
* ➕ Add Expenses
* 📋 View Expenses
* ✏️ Edit Expenses
* ❌ Delete Expenses
* 📊 Category-wise Expense Chart (Data Visualization)
* 🔓 Logout Functionality

---

## 🛠️ Tech Stack

* **Backend:** Python, Flask
* **Database:** SQLite (SQLAlchemy ORM)
* **Frontend:** HTML, Jinja Templates

---

## 🧠 How It Works

* Users register and log in to the system.
* Session is used to track the logged-in user.
* Each expense is linked to a specific user using `user_id`.
* Users can perform CRUD operations on their expenses.
* Expenses are filtered based on the logged-in user.

---

## 📂 Project Structure

```
Expense Tracker/
│── app.py
│── instance/
│   └── users.db
│── templates/
│   ├── login.html
│   ├── signup.html
│   ├── expense.html
│   ├── view.html
│   ├── edit.html
```

---

## ⚙️ Installation & Setup

1. Clone the repository:

```
git clone https://github.com/your-username/expense-tracker.git
cd expense-tracker
```

2. Install dependencies:

```
pip install flask flask_sqlalchemy
```

3. Run the application:

```
python app.py
```

4. Open in browser:

```
http://127.0.0.1:5000/
```

---

