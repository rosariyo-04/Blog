# My Blog — Django Project

## Features
- User login, logout & signup
- Create, read, update, delete blog posts
- Slug URLs (e.g. /post/my-first-post/)
- Pagination (5 posts per page)
- Django ModelForms with validation
- Custom CSS styling (no Bootstrap)

## Setup Instructions

1. Create and activate virtual environment:
   python -m venv venv
   venv\Scripts\activate  (Windows)
   source venv/bin/activate  (Mac/Linux)

2. Install dependencies:
   pip install django

3. Run migrations:
   python manage.py makemigrations
   python manage.py migrate

4. Create superuser (for admin panel):
   python manage.py createsuperuser

5. Run the server:
   python manage.py runserver

6. Open browser:
   http://127.0.0.1:8000/

## URL Reference
/                          → post list
/post/create/              → create post (login required)
/post/<slug>/              → post detail
/post/<slug>/update/       → edit post (login required)
/post/<slug>/delete/       → delete post (login required)
/accounts/login/           → login
/accounts/logout/          → logout
/accounts/signup/          → signup
/admin/                    → Django admin panel
