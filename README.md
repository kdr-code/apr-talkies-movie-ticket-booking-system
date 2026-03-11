# 🎬 APR Talkies – Movie Ticket Booking System

A **desktop movie ticket booking system** built using **Python (Tkinter GUI)** and **MySQL**.
The application allows administrators to manage movie details and customers to book, view, and cancel reservations.

---

# 🚀 Features

## 👨‍💼 Admin Panel

* Admin authentication
* Add new movies
* Edit show timings
* View reservations
* Delete movies

## 👤 Customer Panel

* User signup and login
* Browse available movies
* Seat selection interface
* Book tickets
* View reservations
* Cancel reservations

---

# 🛠 Tech Stack

| Technology             | Purpose                   |
| ---------------------- | ------------------------- |
| Python                 | Core programming language |
| Tkinter                | GUI development           |
| MySQL                  | Database management       |
| mysql-connector-python | Python–MySQL connection   |
| ttkthemes              | GUI styling               |

---

# 📂 Project Structure

```
APR-Talkies-Movie-Ticket-Booking-System
│
├── main.py
├── database_schema.sql
├── requirements.txt
├── README.md
└── screenshots
```

---

# ⚙️ Installation

### 1️⃣ Clone the Repository

```
git clone https://github.com/yourusername/APR-Talkies-Movie-Ticket-Booking-System.git
cd APR-Talkies-Movie-Ticket-Booking-System
```

### 2️⃣ Install Dependencies

```
pip install mysql-connector-python
pip install ttkthemes
```

Or install from requirements file:

```
pip install -r requirements.txt
```

### 3️⃣ Setup Database

Open MySQL and run:

```
database_schema.sql
```

### 4️⃣ Configure Database Connection

Update the password in **main.py**

```python
sqlpw = "your_mysql_password"
```

### 5️⃣ Run the Application

```
python main.py
```

---

# 🔐 Default Admin Login

```
Username: Admin
Password: 1234
```

---

# 📸 Screenshots

Add screenshots in the `screenshots` folder.

Example:

```
screenshots/
├── main_menu.png
├── admin_panel.png
├── seat_selection.png
└── booking_confirmation.png
```

---

# 📚 Learning Outcomes

This project demonstrates:

* GUI development using **Tkinter**
* Database integration using **MySQL**
* CRUD operations
* Seat booking logic
* User authentication system
* Desktop application design

---

# ⭐ Future Improvements

* Online payment integration
* Movie posters and UI improvements
* Web-based version using Flask/Django
* Email confirmation for bookings

---

# 👩‍💻 Author

Developed as a **Python + MySQL GUI project** for learning database-driven applications.
