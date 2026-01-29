# Secure Authentication System

A simple and secure authentication system built using Flask, JWT, and SQLite.
This project demonstrates user registration, login, password hashing,
token-based authentication, and a minimal frontend to visualize the
authentication flow.

--------------------------------------------------

## FEATURES

- User Registration
- Secure Password Hashing using bcrypt
- User Login with JWT Token
- Protected API Route (accessible only after login)
- Simple Frontend (HTML + CSS + JavaScript)
- SQLite Database
- Logout functionality

--------------------------------------------------

## TECHNOLOGIES USED

- Python
- Flask
- Flask-JWT-Extended
- SQLite
- bcrypt
- HTML, CSS, JavaScript

--------------------------------------------------

## PROJECT STRUCTURE

secure-auth-system/
|
|-- app.py
|-- auth.db
|-- requirements.txt
|-- README.md
|
|-- templates/
|   |-- index.html        (Register page)
|   |-- login.html        (Login page)
|   |-- dashboard.html   (User dashboard)
|
|-- static/
    |-- style.css

--------------------------------------------------

## HOW TO RUN THE PROJECT

1. Clone the repository
   git clone <your-github-repo-link>
   cd secure-auth-system

2. Install dependencies
   pip install -r requirements.txt

3. Run the application
   python app.py

4. Open in browser
   http://127.0.0.1:5000/

--------------------------------------------------

## HOW IT WORKS

1. User registers with a username and password
2. Password is securely hashed using bcrypt
3. User logs in and receives a JWT token
4. Token is stored in browser localStorage
5. Protected routes require the JWT token
6. User can logout and clear session

--------------------------------------------------

## LEARNING OUTCOMES

- Understanding authentication and authorization
- Secure password handling
- JWT-based session management
- Backend API development with Flask
- Basic frontend-backend integration

--------------------------------------------------

## INTERNSHIP RELEVANCE

This project demonstrates core backend security concepts and full-stack
fundamentals, making it suitable for internship and entry-level software
development roles.

--------------------------------------------------

## AUTHOR

Yoga Prabu E
