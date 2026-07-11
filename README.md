# Simple E-commerce Store

This is a minimal Django-based e-commerce demo with product listings, cart, checkout, and user authentication.

Setup:

1. Create a virtual environment and install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Run migrations and create a superuser:

```powershell
python manage.py migrate
python manage.py createsuperuser
```

3. Run the development server:

```powershell
python manage.py runserver
```

Open http://127.0.0.1:8000/ to view the store.
