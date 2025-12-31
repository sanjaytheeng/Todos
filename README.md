# 📝 HTMX Todo App

A minimal, modern Todo app built with **Django**, **HTMX**, and vanilla CSS — no JavaScript framework required. Fast, progressive, and backend-focused.

![HTMX Todo Demo](https://i.imgur.com/placeholder.png) <!-- optional: add screenshot later -->

## ✨ Features
- Add, toggle completion, and delete todos — all via HTMX (no full-page reloads)
- Clean, responsive UI with subtle animations
- CSRF-protected AJAX requests
- Works on mobile & desktop
- Lightweight (~5 KB CSS, zero external JS beyond HTMX)

## 🛠️ Tech Stack
- **Backend**: Django 4.2+
- **Frontend**: HTMX + Vanilla CSS
- **Database**: SQLite (dev) / PostgreSQL (prod-ready)
- **Deployment**: Ready for Nginx + Gunicorn (see Deployment)

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- `pip` and `venv`
- (Optional) PostgreSQL for production

### 1. Clone & Setup
```bash
git clone https://github.com/your-username/htmx-todo.git
cd htmx-todo
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate   # Windows
```

### 2. install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Migrate & Run
```bash
python manage.py migrate
python manage.py runserver
```

## Project Structure
htmx-todo/
├── todo/               # Django app
│   ├── models.py       # Todo model
│   ├── views.py        # HTMX-powered views
│   ├── urls.py
│   └── templates/
│       └── todos/
│           ├── base.html
│           ├── index.html
│           └── todo_list.html   # Partial for HTMX swaps
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore

