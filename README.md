# CodeAlpha Simple E-commerce Store

A polished Django shopping experience with product browsing, cart management, checkout, and user accounts.

## 🚀 Highlights

- Modern storefront UI with responsive design
- Product detail pages with real product images
- Shopping cart with quantity updates and checkout flow
- User registration, login, and session support
- Admin dashboard for managing products and orders

## 📦 Features

- Browse featured products
- Add items to cart and update quantities
- Checkout with a simple order confirmation flow
- Register and login with Django auth
- Automatically load sample product data

## 🧰 Tech stack

- Django 6
- SQLite for local development
- HTML, CSS, and JavaScript frontend

## ⚙️ Setup

```powershell
cd "c:\codealpha ecommerce"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata
python manage.py runserver
```

> The sample products are loaded using:
>
> ```powershell
> python manage.py load_sample_data
> ```

Open the app at:

```text
http://127.0.0.1:8000/
```

## 🧑‍💻 Admin access

```powershell
python manage.py createsuperuser
```

Then visit:

```text
http://127.0.0.1:8000/admin/
```

## 📁 Project structure

- `ecom/` — Django project settings and URLs
- `store/` — app logic, models, views, templates, and management commands
- `templates/` — UI templates
- `static/` — CSS, JS, and product images

## ✅ GitHub repository

This project is ready to push to your GitHub repo: [priyangshy/CodeAlpha_Simple-E-commerce-Store](https://github.com/priyangshy/CodeAlpha_Simple-E-commerce-Store)

## 💡 Notes

- `db.sqlite3` is ignored in `.gitignore`
- Use `.venv` for local Python packaging
- Production deployment should update `DEBUG=False` and `SECRET_KEY`
