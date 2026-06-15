# Persistent Calculator

A simple full-stack web application built with **React**, **FastAPI**, and **PostgreSQL**.

Users can enter a number and add it to a running total. The total is stored in a PostgreSQL database, so it remains available even after refreshing the page or restarting the application.

---

## Features

- Add numbers to a persistent running total
- Data stored in PostgreSQL
- FastAPI REST API backend
- React frontend
- Automatic synchronization between frontend and backend
- Total persists across page refreshes

---

## Tech Stack

### Frontend
- React
- JavaScript
- Vite

### Backend
- FastAPI
- SQLAlchemy
- Uvicorn

### Database
- PostgreSQL

---

## Project Structure

```text
persistent-counter/
│
├── backend/
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   └── App.jsx
│   ├── public/
│   ├── package.json
│   └── vite.config.js
│
├── screenshots/
│   ├── initial-state.png
│   └── total-updated.png
│
├── .gitignore
└── README.md
```

---

## Screenshots

### Initial State

![Initial State](screenshots/initial-state.png)

### After Adding Numbers

![Updated Total](screenshots/total-updated.png)

---

## API Endpoints

### Get Current Total

```http
GET /api/result
```

Response:

```json
{
  "result": 36
}
```

### Add Number

```http
POST /api/add
```

Request:

```json
{
  "number": 6
}
```

Response:

```json
{
  "result": 42
}
```

---

## Database Configuration

Configure PostgreSQL in `backend/main.py`:

```python
DATABASE_URL = "postgresql://gora@localhost:5432/counter_db"
```

---

## Setup and Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Gorachand2501/Persistant_Count_App.git
cd Persistant_Count_App
```

---

### 2. Start PostgreSQL

Make sure PostgreSQL is installed and running.

Create the database:

```sql
CREATE DATABASE counter_db;
```

---

### 3. Run the Backend

Navigate to the backend directory:

```bash
cd backend
```

Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install fastapi uvicorn sqlalchemy psycopg2-binary
```

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

---

### 4. Run the Frontend

Open a new terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the React application:

```bash
npm run dev
```

Frontend URL:

```text
http://localhost:5173
```

---

## How It Works

1. The frontend loads the current total from the backend.
2. The user enters a number.
3. Clicking **Add** sends a POST request to the FastAPI backend.
4. The backend updates the value stored in PostgreSQL.
5. The updated total is returned to the frontend.
6. Refreshing the page shows the same total because it is stored in the database.

---

## Future Improvements

- Add reset functionality
- Add user authentication
- Support subtraction and multiplication
- Dockerize the application
- Deploy using AWS or Render

---

## Author

**Gorachand Mondal**

GitHub: https://github.com/Gorachand2501