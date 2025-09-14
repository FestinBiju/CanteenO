# Canteen Management System - Setup Instructions

This is a complete Django-based Canteen Management System with MySQL database integration.

## Prerequisites

### 1. Python Installation
- Download and install Python 3.8+ from [python.org](https://www.python.org/downloads/)
- Make sure to check "Add Python to PATH" during installation
- Verify installation: `python --version`

### 2. MySQL Installation
- Download and install MySQL Server from [mysql.com](https://dev.mysql.com/downloads/mysql/)
- During installation, set a root password (remember this for database configuration)
- Verify installation: `mysql --version`

### 3. Create MySQL Database
Open MySQL command line or MySQL Workbench and run:
```sql
CREATE DATABASE canteen_db;
```

## Project Setup

### 1. Install Dependencies
```bash
# Install required Python packages
pip install -r requirements.txt
```

### 2. Database Configuration
Update the database settings in `canteen_project/settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'canteen_db',
        'USER': 'root',
        'PASSWORD': 'your_mysql_password',  # Change this to your MySQL root password
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### 3. Run Migrations
```bash
# Create and apply database migrations
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

### 5. Seed Database with Sample Data
```bash
python manage.py seed_data
```

This will create:
- Admin user (username: admin, password: admin123)
- Customer user (username: customer, password: customer123)
- Sample menu items across different categories

### 6. Run Development Server
```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## Application Features

### User Roles
- **Customer**: Can browse menu, add items to cart, place orders, view order history
- **Admin**: Full access to admin panel for managing menu items and orders

### Key Features
1. **User Authentication**: Registration, login, logout
2. **Menu Management**: Browse menu items by category
3. **Shopping Cart**: Session-based cart functionality
4. **Order Management**: Place orders, view order history and details
5. **Admin Panel**: Manage users, menu items, and orders

### Default Login Credentials
- **Admin**: username: `admin`, password: `admin123`
- **Customer**: username: `customer`, password: `customer123`

## Project Structure

```
canteen_project/
├── canteen_project/          # Main project settings
│   ├── settings.py           # Django settings
│   ├── urls.py              # Main URL configuration
│   └── ...
├── users/                   # User management app
│   ├── models.py            # Custom User model
│   ├── views.py             # Authentication views
│   └── ...
├── menu/                    # Menu management app
│   ├── models.py            # MenuItem model
│   ├── views.py             # Menu display views
│   └── ...
├── orders/                  # Order management app
│   ├── models.py            # Order and OrderItem models
│   ├── views.py             # Cart and order views
│   └── ...
├── templates/               # HTML templates
│   ├── base.html            # Base template with Bootstrap
│   ├── menu/                # Menu templates
│   ├── orders/              # Order templates
│   └── users/               # User templates
├── static/                  # Static files (CSS, JS, images)
├── requirements.txt         # Python dependencies
└── manage.py               # Django management script
```

## Troubleshooting

### Common Issues

1. **MySQL Connection Error**
   - Ensure MySQL server is running
   - Check database credentials in settings.py
   - Verify database exists: `canteen_db`

2. **Module Not Found Error**
   - Ensure virtual environment is activated
   - Install dependencies: `pip install -r requirements.txt`

3. **Migration Errors**
   - Delete migration files and recreate: `python manage.py makemigrations`
   - Reset database if needed

4. **Static Files Not Loading**
   - Run: `python manage.py collectstatic`
   - Check STATIC_URL and STATICFILES_DIRS in settings.py

### Database Reset (if needed)
```bash
# Drop and recreate database
mysql -u root -p
DROP DATABASE canteen_db;
CREATE DATABASE canteen_db;
exit

# Recreate migrations and migrate
python manage.py makemigrations
python manage.py migrate
python manage.py seed_data
```

## Production Deployment

For production deployment:

1. Set `DEBUG = False` in settings.py
2. Configure proper database credentials
3. Set up static file serving
4. Use environment variables for sensitive data
5. Configure proper logging
6. Set up HTTPS

## Support

If you encounter any issues:
1. Check the troubleshooting section above
2. Verify all prerequisites are installed
3. Ensure database is properly configured
4. Check Django logs for specific error messages
