# Hospital Patient Management System

A full-stack Hospital & Patient Management System built with **Django**, **Django REST Framework**, **M-Pesa Daraja** integration, and a **React + Vite** frontend dashboard.

---

## Features

- **Patient Management (Web & REST API):** Create, view, edit, search, and delete patient records (`patient_id`, `name`, `age`, `gender`, `address`, `phone_number`, `email`).
- **Authentication:** User registration, login, and logout using Django's built-in authentication system.
- **M-Pesa Payments:** STK Push payment initiation powered by `django-daraja`, with payment records stored in the database (`Payment` model).
- **React Dashboard (`hospital-frontend`):** Modern single-page interface built with React, Bootstrap 5, and Axios consuming the Django REST API.
- **Django Admin:** Built-in admin panel for managing records.

---

## Tech Stack

### Backend
- **Python / Django** `6.1.2`
- **Django REST Framework** `3.18.3`
- **django-cors-headers** `4.9.0`
- **django-daraja** `1.3.0`
- **python-decouple** `3.8`
- **SQLite** (`db.sqlite3`)

### Frontend (`hospital-frontend`)
- **React** `19`
- **Vite** `8`
- **Axios**
- **Bootstrap** `5.3` & **Bootstrap Icons**

---

## Project Structure

```text
.
├── Hospital/                 # Django project configuration (settings, urls, wsgi/asgi)
├── Patient/                  # Django app (models, views, forms, serializers, templates, urls)
├── hospital-frontend/        # React + Vite frontend application
│   ├── src/
│   │   ├── components/       # UI components (Sidebar, Topbar, PatientTable, PatientForm, etc.)
│   │   ├── services/api.js   # Axios client configured for http://127.0.0.1:8000/patient/
│   │   └── App.jsx
│   └── package.json
├── static/                   # Django static files
├── manage.py
├── requirements.txt
├── .env.example              # Environment variable template
└── .gitignore
```

---

## Getting Started

### Prerequisites
- Python 3.10+
- Node.js 18+ and npm

### 1. Clone the Repository
```bash
git clone https://github.com/JoelDataInsights/Hospital-Management-System.git
cd Hospital-Management-System
```

### 2. Backend Setup (Django)

Create and activate a virtual environment:

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

Install Python dependencies:
```bash
python -m pip install -r requirements.txt
```

Create your `.env` file from the example template:
```bash
cp .env.example .env        # macOS / Linux
copy .env.example .env      # Windows
```
Open `.env` and configure your secrets:
```env
SECRET_KEY=your-django-secret-key

MPESA_ENVIRONMENT=sandbox
MPESA_CONSUMER_KEY=your-consumer-key-here
MPESA_CONSUMER_SECRET=your-consumer-secret-here
MPESA_SHORTCODE=174379
MPESA_EXPRESS_SHORTCODE=174379
MPESA_SHORTCODE_TYPE=paybill
MPESA_PASSKEY=your-passkey-here
MPESA_INITIATOR_USERNAME=your-initiator-username-here
MPESA_INITIATOR_SECURITY_CREDENTIAL=your-initiator-security-credential-here
```

Apply database migrations and optionally create a superuser:
```bash
python manage.py migrate
python manage.py createsuperuser
```

Start the Django development server:
```bash
python manage.py runserver
```
The backend will run at `http://127.0.0.1:8000/`.

---

### 3. Frontend Setup (`hospital-frontend`)

In a separate terminal, navigate to the frontend directory and install packages:
```bash
cd hospital-frontend
npm install
```

Start the Vite development server:
```bash
npm run dev
```
The React dashboard will run at `http://localhost:5173/` (already allowed in Django's `CORS_ALLOWED_ORIGINS`).

---

## Available Routes & API Endpoints

### Web Routes (Django)
| Route | Description |
| :--- | :--- |
| `/admin/` | Django Admin interface |
| `/patient/index/` | User registration page |
| `/patient/login/` | User login page |
| `/patient/logout/` | User logout |
| `/patient/dashboard/` | Patient dashboard |
| `/patient/add_patient/` | Add a new patient |
| `/patient/edit_patient/<id>/` | Edit an existing patient |
| `/patient/delete_patient/<id>/` | Delete a patient (`POST`) |
| `/patient/patient_detail/<id>/` | View patient details |
| `/patient/bookappointment/` | Book appointment view |
| `/patient/profile/` | Profile view |
| `/patient/make_payment/` | Initiate M-Pesa STK Push payment |

### REST API Endpoints (`PatientViewSet`)
Base URL: `http://127.0.0.1:8000/patient/`

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/patient/patients/` | List all patients |
| `POST` | `/patient/patients/` | Create a new patient |
| `GET` | `/patient/patients/<id>/` | Retrieve a single patient |
| `PUT` / `PATCH` | `/patient/patients/<id>/` | Update a patient |
| `DELETE` | `/patient/patients/<id>/` | Delete a patient |

---

## Security Notes
- Never commit `.env` or `db.sqlite3` to version control (both are excluded in `.gitignore`).
- Set `DEBUG = False` and configure `ALLOWED_HOSTS` before deploying to production.
- Configure proper authentication/permissions on `PatientViewSet` (currently `AllowAny`) and restrict `CORS_ALLOWED_ORIGINS` for production environments.
