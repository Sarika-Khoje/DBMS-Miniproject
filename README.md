# Smart College Attendance System

A simple full-stack attendance management mini project created for a Database Management System course.

The application allows users to add and remove students through a browser interface. Student records are stored in a MongoDB database using a Python backend.

## Features

- Add a student using a name and roll number
- View all registered students
- Delete a student record
- Store data in MongoDB

## Tech Stack

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python HTTP server
- **Database:** MongoDB
- **Python Driver:** PyMongo

## Project Structure

```text
DBMS-Miniproject/
├── backend/
│   ├── db.py
│   ├── models.py
│   └── server.py
└── frontend/
    ├── index.html
    ├── script.js
    └── style.css
```

## Prerequisites

Make sure the following are installed:

- Python 3
- MongoDB running locally on port `27017`
- PyMongo

Install PyMongo with:

```bash
pip install pymongo
```

## Running the Project

1. Start MongoDB locally.

2. From the project root, start the backend server:

```bash
cd backend
python server.py
```

The backend will start at `http://localhost:5000`.

3. Open a second terminal and serve the frontend:

```bash
cd frontend
python -m http.server 8000
```

4. Open `http://localhost:8000` in your browser.

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/students` | Fetch all students |
| `POST` | `/add_student` | Add a student |
| `POST` | `/delete_student` | Delete a student by roll number |
