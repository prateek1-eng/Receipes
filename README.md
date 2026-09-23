# 🍳 Recipe Website

A simple **Recipe Management Website** built using **Django, HTML, and Bootstrap**.

This project allows users to manage recipes through a simple web interface. Users can **add new recipes, view existing recipes, edit recipes, and delete recipes**.

## 🚀 Features

* ➕ Add a new recipe
* 👀 View recipes
* ✏️ Edit existing recipes
* 🗑️ Delete recipes
* 🖼️ Upload recipe images
* 📱 Responsive UI using Bootstrap
* 💾 Store recipe data using Django models and database

## 🛠️ Technologies Used

* **Python**
* **Django**
* **HTML5**
* **Bootstrap**
* **SQLite** (Django's default database)

## 📂 Project Structure

```text
recipe/
│
├── manage.py
├── db.sqlite3
│
├── core/
│   ├── settings.py
│   ├── urls.py
│   └── _inti.py
│   └── _pycache_
│   └── wsgi.py
│
├── vege/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── ...
│
├── templates/
│   └── ...
│
├── public/static/receipe
│   └── ...
│
└── README.md
```

> The folder and app names may be different depending on your project structure.

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
```

### 2. Navigate to the project folder

```bash
cd YOUR-REPOSITORY
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install django
```

If your project has a `requirements.txt` file:

```bash
pip install -r requirements.txt
```

### 6. Apply migrations

```bash
python manage.py migrate
```

### 7. Run the development server

```bash
python manage.py runserver
```

Open the website in your browser:

```text
http://127.0.0.1:8000/receipes/
```

## 📌 CRUD Operations

The website demonstrates the basic **CRUD operations**:

| Operation  | Function                |
| ---------- | ----------------------- |
| **Create** | Add a new recipe        |
| **Read**   | View existing recipes   |
| **Update** | Edit an existing recipe |
| **Delete** | Delete a recipe         |

## 🎯 Purpose of the Project

This project was created to practice **Django fundamentals and CRUD operations** while building a practical web application.

Through this project, I practiced:

* Django project and app structure
* Django models
* Views and URL routing
* HTML templates
* Forms and `POST` requests
* Handling uploaded images
* Database operations
* Bootstrap for frontend styling
* CRUD functionality

## 🔮 Future Improvements

Some features that could be added in the future:

* 🔐 User registration and login
* 👤 User-specific recipes
* ❤️ Favorite recipes
* 🔍 Recipe search
* 🏷️ Recipe categories
* ⭐ Recipe ratings
* 💬 Comments and reviews
* 🌐 Deployment with a production database

## 👨‍💻 Author

**Prateek Bansal**

Built as a learning project while learning **Django and backend web development**.

---
{DISCLAIMER: ALL PHOTOS N DATA USED ARE FOR TESTING PORPUSE ONLY}

⭐ If you find this project useful, consider giving the repository a star!
