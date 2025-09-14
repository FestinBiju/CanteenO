# Canteen Management System

A complete Django-based web application for managing a canteen's menu, orders, and user authentication.

## Features

- **User Authentication**: Registration, login, and logout with role-based access (Customer/Admin)
- **Menu Management**: Display available menu items organized by categories
- **Shopping Cart**: Session-based cart for adding/removing items
- **Order Management**: Place orders and view order history
- **Admin Panel**: Django admin interface for managing users, menu items, and orders
- **Responsive Design**: Modern Bootstrap 5 UI with mobile-friendly design

## Technology Stack

- **Backend**: Django 4.2.7
- **Database**: MySQL
- **Frontend**: Django Templates with Bootstrap 5
- **Authentication**: Django's built-in session authentication

## Installation and Setup

### Prerequisites

- Python 3.8 or higher
- MySQL 5.7 or higher
- pip (Python package installer)

### 1. Clone and Setup Project

```bash
# Navigate to the project directory
cd canteen_project

# Create a virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Database Setup

1. **Create MySQL Database**:
   ```sql
   CREATE DATABASE canteen_db;
   ```

2. **Update Database Configuration**:
   Edit `canteen_project/settings.py` and update the database credentials:
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.mysql',
           'NAME': 'canteen_db',
           'USER': 'your_mysql_username',
           'PASSWORD': 'your_mysql_password',
           'HOST': 'localhost',
           'PORT': '3306',
       }
   }
   ```

### 3. Django Setup

```bash
# Create and apply migrations
python manage.py makemigrations
python manage.py migrate

# Create a superuser (optional - admin user will be created by seed command)
python manage.py createsuperuser

# Seed the database with initial data
python manage.py seed_data

# Run the development server
python manage.py runserver
```

### 4. Access the Application

- **Main Application**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

## Default Users

After running the seed command, you can use these accounts:

- **Admin**: username: `admin`, password: `admin123`
- **Customer**: username: `customer`, password: `customer123`

## Project Structure

```
canteen_project/
├── canteen_project/          # Main project directory
│   ├── __init__.py
│   ├── settings.py           # Django settings
│   ├── urls.py              # Main URL configuration
│   ├── wsgi.py              # WSGI configuration
│   └── asgi.py              # ASGI configuration
├── users/                   # User management app
│   ├── models.py            # Custom User model
│   ├── views.py             # Authentication views
│   ├── urls.py              # User URLs
│   ├── admin.py             # User admin configuration
│   └── management/commands/ # Custom management commands
├── menu/                    # Menu management app
│   ├── models.py            # MenuItem model
│   ├── views.py             # Menu views
│   ├── urls.py              # Menu URLs
│   └── admin.py             # Menu admin configuration
├── orders/                  # Order management app
│   ├── models.py            # Order and OrderItem models
│   ├── views.py             # Order views
│   ├── urls.py              # Order URLs
│   └── admin.py             # Order admin configuration
├── templates/               # HTML templates
│   ├── base.html            # Base template
│   ├── users/               # User templates
│   ├── menu/                # Menu templates
│   └── orders/              # Order templates
├── static/                  # Static files (CSS, JS, images)
├── manage.py                # Django management script
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Usage

### For Customers

1. **Register/Login**: Create an account or login with existing credentials
2. **Browse Menu**: View available menu items organized by categories
3. **Add to Cart**: Add items to your shopping cart
4. **Manage Cart**: Update quantities or remove items from cart
5. **Place Order**: Submit your order for processing
6. **View History**: Check your order history and status

### For Admins

1. **Admin Panel**: Access the Django admin interface at `/admin/`
2. **Manage Menu**: Add, edit, or remove menu items
3. **Manage Orders**: View and update order statuses
4. **Manage Users**: View and manage user accounts

## Features in Detail

### User Management
- Custom User model with role-based permissions
- Customer and Admin roles
- Secure authentication with Django's built-in system

### Menu System
- Menu items with categories (Appetizer, Main Course, Dessert, Beverage, Snack)
- Price management
- Availability toggle
- Rich descriptions

### Order System
- Session-based shopping cart
- Order creation and management
- Order status tracking (Pending, Confirmed, Preparing, Ready, Delivered, Cancelled)
- Order history for users

### Admin Interface
- Comprehensive Django admin panel
- Custom admin configurations for better usability
- Bulk operations support

## Customization

### Adding New Menu Categories
Edit the `CATEGORY_CHOICES` in `menu/models.py`:

```python
CATEGORY_CHOICES = [
    ('appetizer', 'Appetizer'),
    ('main_course', 'Main Course'),
    ('dessert', 'Dessert'),
    ('beverage', 'Beverage'),
    ('snack', 'Snack'),
    ('your_category', 'Your Category'),  # Add new category
]
```

### Styling
The application uses Bootstrap 5 for styling. You can customize the appearance by:
- Modifying the base template (`templates/base.html`)
- Adding custom CSS in the static directory
- Overriding Bootstrap classes in templates

## Troubleshooting

### Common Issues

1. **MySQL Connection Error**:
   - Ensure MySQL is running
   - Check database credentials in settings.py
   - Verify the database exists

2. **Migration Errors**:
   - Delete migration files and recreate them
   - Ensure all apps are in INSTALLED_APPS

3. **Static Files Not Loading**:
   - Run `python manage.py collectstatic`
   - Check STATIC_URL and STATICFILES_DIRS settings

## License

This project is for educational purposes. Feel free to modify and use as needed.

## Support

For issues or questions, please check the Django documentation or create an issue in the project repository.
