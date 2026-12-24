# Eventora – Event Registration System

A web-based Event Registration System developed as part of the **CodeAlpha Internship Program**. The project provides an organized platform where users can explore events, register for them, and manage their registrations.

The project includes an enhanced **Django implementation** along with the original Flask implementation.

## Features

### Django Version (Main Implementation)

- User registration, login and logout
- Browse available events
- Individual event details pages
- Separate registration forms for each event
- Participant details collection (Full Name, Email and Phone Number)
- 10-digit phone number validation
- Duplicate registration prevention
- Event capacity management
- My Registrations dashboard
- Registration cancellation
- Django Admin dashboard for managing events and participants
- REST-style API endpoints for event information and registration
- Custom cherry-red Eventora admin theme

### Original Flask Version

- Event registration form
- Participant details collection
- 10-digit phone number validation
- Duplicate email prevention
- Admin login
- Admin dashboard
- Search and delete registrations
- Total registration counter

## Technologies Used

| Component | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Main Backend | Python, Django |
| Original Backend | Python, Flask |
| Database | SQLite |
| Tools | VS Code, Git, GitHub |

## Project Structure

```text
CodeAlpha_Event_Registration/
│
├── django_app/
│   ├── config/
│   ├── events/
│   │   ├── migrations/
│   │   └── templates/
│   ├── static/
│   │   └── admin/css/
│   ├── templates/
│   │   └── admin/
│   └── manage.py
│
├── templates/
│   ├── index.html
│   ├── admin_login.html
│   └── admin.html
│
├── app.py
├── .gitignore
└── README.md
```

## How to Run the Django Project

### 1. Clone the Repository

```bash
git clone https://github.com/saanvisabikhi53-ctrl/CodeAlpha_Event_Registration.git
```

### 2. Open the Project Folder

```bash
cd CodeAlpha_Event_Registration
```

### 3. Create and Activate a Virtual Environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 4. Install Django

```bash
pip install django
```

### 5. Navigate to the Django Application

```bash
cd django_app
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Create an Admin Account

```bash
python manage.py createsuperuser
```

Follow the prompts to create your admin account.

### 8. Start the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

**Website:** http://127.0.0.1:8000/

**Admin Dashboard:** http://127.0.0.1:8000/admin/

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/events/` | View available events |
| GET | `/api/events/3/` | View event details |
| POST | `/api/events/3/register/` | Register for an event |

*Replace the event ID with the relevant event ID when using the endpoints.*

## Learning Outcomes

Through this project, I gained practical experience in:

- Python backend development using Flask and Django
- Django models, views, templates and migrations
- Database management using SQLite
- User authentication and session management
- Form validation and error handling
- API development and testing
- Git and GitHub version control
- Customizing Django Admin interfaces

## Project Screenshots

### Original Flask Implementation

**Event Registration Page**

![Event Registration Page](registration-page.png)

**Admin Dashboard**

![Admin Dashboard](admin-dashboard.png)

### Django Implementation

**1. Eventora Home Page**

![Django Home](django-home.png)

**2. Event Details and Registration**

![Event Details](django-event-details.png)

**3. My Registrations Dashboard**

![My Registrations](django-my-registrations.png)

**4. Customized Django Admin Dashboard**

![Django Admin](django-admin.png)
## Internship Project

Developed as part of the **CodeAlpha Internship Program**.

## Note

Database files, virtual environments and sensitive information are excluded from the GitHub repository. The Django database is created locally by applying migrations.

