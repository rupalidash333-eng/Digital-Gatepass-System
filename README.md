# CampusPass – Digital Campus Gate Pass Management System

Digital GatePass is a web-based campus gate pass management system developed using Python and Django. It simplifies the process of student leave applications, faculty approvals and gate pass verification through QR codes.

The system provides separate dashboards for students, faculty members, administrators and security personnel, making campus leave management more organized, efficient and secure.

## Features

### Student Module
- Student registration and login.
- Submit online leave applications.
- View application status and history.
- Access approved digital gate passes.
- View QR codes generated for approved passes.

### Faculty Module
- View pending student leave applications.
- Review application details.
- Approve or reject leave requests.
- Add review remarks.
- Notify students about application decisions.

### Admin Module
- Manage student and faculty records.
- Monitor leave applications.
- View gate pass records.
- Access system reports and activity information.

### Security Module
- Scan QR codes to verify gate passes.
- Manually enter pass codes.
- View verified pass details.
- Record student exit and return activities.
- Maintain gate activity records.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web application framework |
| SQLite | Database management |
| HTML | Web page structure |
| CSS | Interface styling |
| JavaScript | Frontend functionality |
| QR Code | Digital gate pass verification |

## System Architecture

CampusPass follows a three-tier architecture:

1. **Presentation Layer:** HTML, CSS and JavaScript provide the user interface.
2. **Application Layer:** Python and Django handle authentication, application processing, approvals and QR verification.
3. **Database Layer:** SQLite stores user details, applications, gate passes and activity records.

## Installation and Setup

Follow these steps to run the project on your local computer.

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/CampusPass.git
```

### 2. Open the Project Folder

```bash
cd CampusPass
```

Navigate to the directory containing `manage.py`.

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Apply Database Migrations

```bash
python manage.py migrate
```

### 6. Create an Administrator Account

```bash
python manage.py createsuperuser
```

Follow the instructions to create your admin credentials.

### 7. Run the Development Server

```bash
python manage.py runserver
```

### 8. Open the Application

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

The CampusPass home page will appear.

## How to Use

1. Open the application in a web browser.
2. Register as a student or log in using existing credentials.
3. Students submit leave applications through their dashboard.
4. Faculty members review and approve or reject applications.
5. Approved applications receive a digital gate pass with a QR code.
6. Security personnel scan the QR code or enter the pass code manually.
7. Security personnel record student exit and return activities.
8. Administrators monitor users, applications and system records.

## Project Structure

```text
CampusPass/
│
├── CampusPassProject/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── campus/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── tests.py
│   └── ...
│
├── templates/
│   └── campus/
│
├── static/
│   └── assets/
│       ├── css/
│       └── js/
│
├── manage.py
├── requirements.txt
└── db.sqlite3
```

*Note: The structure above shows the main project components. The actual repository may contain additional files and folders.*

## Database

CampusPass uses SQLite with Django ORM for database operations.

Main database entities include:

- User
- Profile
- Department
- LeaveApplication
- GatePass
- GateLog
- Notification
- ContactMessage

## Future Enhancements

- Android and iOS mobile application.
- SMS and email notifications.
- Biometric verification.
- Advanced reporting and analytics.
- Cloud deployment.
- Improved real-time campus activity monitoring.

## Project Purpose

The main objective of CampusPass is to digitize the traditional campus gate pass process, reduce paperwork, save time, improve transparency and maintain organized records of student movement.

## Author

**Developed as an MCA Minor Project.**

## License

This project is developed for academic and educational purposes.
