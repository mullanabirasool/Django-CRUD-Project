# Django CRUD Web Application

A web-based **CRUD (Create, Read, Update, Delete) application** developed using **Python and Django**. The project demonstrates how to build a database-driven web application with Django, manage records through web forms, and perform complete CRUD operations using a structured MVC/MVT architecture.

## Project Overview

The Django CRUD Web Application allows users to create, view, update, and delete records through a web-based interface.

The application uses **Django's models, views, templates, forms, and SQLite database** to implement a complete data management workflow.

This project demonstrates practical experience in developing backend functionality and connecting a Django application with a relational database.

## Key Features

* Create new records
* View existing records
* Update stored records
* Delete records
* Database-driven application
* Django form handling
* Server-side data processing
* Dynamic HTML templates
* Static file management
* SQLite database integration
* User-friendly web interface
* Complete CRUD functionality

## Technology Stack

| Technology       | Purpose                   |
| ---------------- | ------------------------- |
| Python           | Backend programming       |
| Django           | Web application framework |
| SQLite           | Database management       |
| HTML5            | Web page structure        |
| CSS3             | Styling and UI            |
| JavaScript       | Client-side functionality |
| Django Templates | Dynamic web pages         |
| Git & GitHub     | Version control           |

## CRUD Operations

The application implements the four fundamental database operations:

### Create

Allows users to enter information through a web form and save new records to the database.

### Read

Retrieves records from the database and displays them dynamically on the web page.

### Update

Allows users to modify existing records and save the updated information.

### Delete

Allows users to remove records from the database.

```text id="v9rj04"
             Django CRUD Application

                     │
                     ▼
              User Interface
                     │
          ┌──────────┼──────────┐
          ▼          ▼          ▼
       Create       Read      Update
          │          │          │
          └──────────┼──────────┘
                     │
                     ▼
                  Delete
                     │
                     ▼
                SQLite DB
```

## Project Structure

```text id="4cw9n2"
crud-project/
│
├── crudApp/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   └── ...
│
├── crudDemo/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── static/
│   └── ...
│
├── templates/
│   └── ...
│
├── db.sqlite3
├── manage.py
├── popular.py
└── README.md
```

## File and Directory Description

### `crudApp/`

Django application containing the core CRUD functionality, including models, views, forms, URLs, and application configuration.

### `crudDemo/`

Main Django project configuration containing settings, URL routing, WSGI, and ASGI configuration.

### `static/`

Contains static assets such as CSS, JavaScript, and other frontend resources.

### `templates/`

Contains HTML templates used to render the application's web pages.

### `db.sqlite3`

SQLite database used to store application records during development.

### `manage.py`

Django's command-line utility used for running the development server, migrations, and other project management commands.

### `popular.py`

Python module used for additional project functionality or data processing.

## Prerequisites

Make sure you have the following installed:

* Python 3.x
* pip
* Django
* Git

## Installation

### 1. Clone the repository

```bash id="1v4w3p"
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash id="c8l9h2"
cd your-project-folder
```

### 3. Create a virtual environment

```bash id="f1s9sa"
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash id="j4ph6u"
venv\Scripts\activate
```

macOS/Linux:

```bash id="f8h6v0"
source venv/bin/activate
```

### 5. Install Django

```bash id="4u3h6a"
pip install django
```

### 6. Apply migrations

```bash id="93kq1v"
python manage.py migrate
```

### 7. Start the development server

```bash id="m4a8n7"
python manage.py runserver
```

Open the application in your browser:

```text id="9b1u3v"
http://127.0.0.1:8000/
```

## Django Concepts Demonstrated

This project demonstrates practical knowledge of:

* Django project structure
* Django applications
* Models
* Views
* URL routing
* Templates
* Django ORM
* Database migrations
* Forms
* CRUD operations
* Static files
* Template rendering
* HTTP GET and POST requests
* SQLite database integration
* MVT architecture

## Application Workflow

```text id="xj4g6k"
User
 │
 ▼
Django URL
 │
 ▼
View
 │
 ├── Create ──► Database
 │
 ├── Read ────► Database ──► Template
 │
 ├── Update ──► Database
 │
 └── Delete ──► Database
                     │
                     ▼
                  Response
```

## Skills Demonstrated

* Python
* Django
* Django ORM
* CRUD development
* Database management
* Backend development
* HTML/CSS
* Template development
* URL routing
* Form processing
* Database migrations
* Debugging and problem solving
* Git and GitHub

## Future Enhancements

Possible improvements include:

* MySQL database integration
* User authentication and authorization
* Search and filtering
* Pagination
* REST API integration
* Django REST Framework
* Form validation improvements
* Admin dashboard customization
* Responsive UI improvements
* Deployment to a cloud platform

## Project Objective

The objective of this project was to understand and implement the complete **CRUD application lifecycle using Django**, including database interaction, request handling, URL routing, template rendering, and user-driven record management.

## Author

**Mulla Nabirasool**

GitHub: https://github.com/mullanabirasool

## License

This project is developed for educational and portfolio purposes.
