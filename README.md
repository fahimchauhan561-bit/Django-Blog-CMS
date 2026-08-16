## 📌 Project Overview

This project is a **full-featured Blog Content Management System (CMS)** developed using **Python and Django**.

The application follows Django's **Model-View-Template (MVT) architecture** to maintain a clean, modular, maintainable, and scalable structure.

The project provides functionality for managing **blog posts, categories, user profiles, and comments** through Django's customized Admin Panel. It also includes **RESTful APIs** developed using Django REST Framework for structured and validated data exchange.

## 🚀 Key Features

### 🏗️ Django MVT Architecture

* Implemented Django's **Model-View-Template (MVT)** architecture.
* Separated application logic, templates, static files, and API functionality.
* Maintained a clean and organized project structure.

### 🗄️ Django ORM & Relational Models

* Designed relational database models using **Django ORM**.
* Utilized Django ORM for efficient CRUD operations and database interaction.

### ⚙️ Custom Django Admin Panel

* Customized the built-in Django Admin interface.
* Implemented efficient CRUD operations through the admin interface.

### 🔌 Django REST Framework

* Developed RESTful APIs using **Django REST Framework (DRF)**.
* Implemented:

  * Class-Based Views
  * Generic Views
  * Mixins
  * DRF Serializers
* Created modular and reusable API endpoints.

### 🔐 Serializers & Data Validation

* Implemented **DRF Serializers** for structured data exchange.
* Added data validation for API requests.
* Maintained consistent and secure API responses.

## 🛠️ Technologies Used

| Technology            | Purpose                   |
| --------------------- | ------------------------- |
| Python                | Backend programming       |
| Django                | Web application framework |
| Django REST Framework | REST API development      |
| Django ORM            | Database interaction      |
| HTML                  | Web page structure        |
| CSS                   | Styling                   |
| Django Admin          | Content management        |

## 📂 Project Structure

The following structure represents the actual project organization:

```text
Django/
│
├── venv/
│
└── website/
    │
    ├── api/
    │
    ├── app/
    │
    ├── static/
    │
    ├── templates/
    │
    ├── website/
    │
    ├── db.sqlite3
    │
    └── manage.py
```

### 📁 Directory Description

#### `api/`

Contains the REST API-related functionality developed using **Django REST Framework**.

#### `app/`

Contains the main Django application logic, including models, views, admin configuration, and application functionality.

#### `static/`

Contains static resources such as CSS, JavaScript, images, and other frontend assets.

#### `templates/`

Contains the HTML templates used by the Django application.

#### `website/`

Contains the main Django project configuration, including project-level settings, URL configuration, ASGI, and WSGI configuration.

#### `db.sqlite3`

SQLite database used for storing application data during development.

#### `manage.py`

Django's command-line utility used for running development commands such as migrations, creating superusers, and starting the development server.

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/fahimchauhan561-bit/Django-Blog-CMS.git
```

Navigate into the project:

```bash
cd Django-Blog-CMS/website
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Django and Django REST Framework

```bash
pip install django djangorestframework
```

### 4. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Django Superuser

```bash
python manage.py createsuperuser
```

Enter the required username, email, and password.

### 6. Start the Development Server

```bash
python manage.py runserver
```

The application will then be available at:

```text
http://127.0.0.1:8000/
```

## 🔐 Django Admin Panel

After creating a superuser, access the Django Admin Panel at:

```text
http://127.0.0.1:8000/admin/
```

## 🔌 REST API

The project includes RESTful API functionality using **Django REST Framework**.

The APIs are designed using:

* Class-Based Views
* Generic Views
* Mixins
* Serializers
* Django ORM

Example API operations include:

```text
GET     → Retrieve data
POST    → Create data
PUT     → Update data
DELETE  → Delete data
```

## 🧪 CRUD Operations

The CMS supports CRUD functionality for core application resources.

| Operation | HTTP Method | Purpose                 |
| --------- | ----------- | ----------------------- |
| Create    | POST        | Create new records      |
| Read      | GET         | Retrieve records        |
| Update    | PUT         | Modify existing records |
| Delete    | DELETE      | Remove records          |


## 🎯 Project Objectives

The main objectives of this project are:

* Understand and implement Django's **MVT architecture**.
* Build a functional Blog CMS using Django.
* Design relational database models using **Django ORM**.
* Perform database CRUD operations.
* Customize the Django Admin Panel.
* Develop RESTful APIs using Django REST Framework.
* Implement Class-Based Views, Generic Views, and Mixins.
* Use DRF Serializers for validation and structured API responses.
* Build modular and reusable backend components.

## 💡 Skills Demonstrated

* Python
* Django
* Django MVT Architecture
* Django ORM
* Django Admin Customization
* Django REST Framework
* REST API Development
* Class-Based Views
* Generic Views
* Mixins
* DRF Serializers
* CRUD Operations
* API Development

## 👨‍💻 Author

**Fahim Chauhan**

B.Sc. IT — Cybersecurity
