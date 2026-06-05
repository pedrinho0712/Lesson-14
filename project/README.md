# Soccer Performance Tracker

## Project Overview

Soccer Performance Tracker is a full-stack Django web application designed to help soccer coaches manage players, training sessions, and performance tracking. Coaches can create accounts, log in securely, add players, create training sessions, and monitor workout categories such as strength, conditioning, agility, and recovery.

The project was built as a capstone project for IT 140 and combines multiple technologies from the course into one larger application. The application demonstrates backend development with Django, frontend interactivity with JavaScript, responsive CSS design, database relationships, authentication, and API communication using JSON.

This project solves the problem of organizing player development and training information in a structured and easy-to-use dashboard. Instead of keeping training notes on paper or spreadsheets, coaches can store and manage everything in one centralized application.

---

# Main Features

- User registration and login system
- Secure authentication with Django
- Add soccer players
- Add training sessions
- Player detail pages
- Training categories:
  - Strength
  - Conditioning
  - Agility
  - Recovery
- Dashboard statistics
- Responsive mobile layout
- JavaScript filtering without page reload
- Django JSON API endpoint
- Django Admin integration

---

# Technologies Used

## Backend
- Python
- Django

## Frontend
- HTML
- CSS
- JavaScript

## Database
- SQLite

## API
- Django JsonResponse
- fetch()

---

# Database Structure

## Player Model

The Player model represents one soccer athlete.

Fields:
- coach (ForeignKey to User)
- name
- position
- age
- goal

Relationship:
- One coach can manage many players.

---

## TrainingSession Model

The TrainingSession model represents one workout or training activity.

Fields:
- player (ForeignKey to Player)
- title
- category
- duration
- intensity
- notes
- created_at

Relationship:
- One player can have many training sessions.

---

# Authentication System

The project uses Django authentication.

Users can:
- Register
- Login
- Logout

Protected pages use:

```python
@login_required