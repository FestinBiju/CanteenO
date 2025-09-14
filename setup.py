#!/usr/bin/env python
"""
Setup script for Canteen Management System
This script helps set up the Django project with proper database configuration
"""

import os
import sys
import subprocess
import getpass

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n{description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✓ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ {description} failed: {e.stderr}")
        return False

def check_python():
    """Check if Python is installed"""
    try:
        version = sys.version_info
        if version.major >= 3 and version.minor >= 8:
            print(f"✓ Python {version.major}.{version.minor}.{version.micro} is installed")
            return True
        else:
            print(f"✗ Python {version.major}.{version.minor}.{version.micro} is too old. Please install Python 3.8+")
            return False
    except Exception as e:
        print(f"✗ Python check failed: {e}")
        return False

def install_dependencies():
    """Install required Python packages"""
    return run_command("pip install -r requirements.txt", "Installing Python dependencies")

def setup_database():
    """Configure database settings"""
    print("\nDatabase Configuration")
    print("=" * 50)
    
    # Get database credentials
    db_name = input("Enter database name (default: canteen_db): ").strip() or "canteen_db"
    db_user = input("Enter MySQL username (default: root): ").strip() or "root"
    db_password = getpass.getpass("Enter MySQL password: ")
    db_host = input("Enter MySQL host (default: localhost): ").strip() or "localhost"
    db_port = input("Enter MySQL port (default: 3306): ").strip() or "3306"
    
    # Update settings.py
    settings_file = "canteen_project/settings.py"
    try:
        with open(settings_file, 'r') as f:
            content = f.read()
        
        # Replace database configuration
        old_config = """DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'canteen_db',
        'USER': 'root',
        'PASSWORD': 'your_mysql_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}"""
        
        new_config = f"""DATABASES = {{
    'default': {{
        'ENGINE': 'django.db.backends.mysql',
        'NAME': '{db_name}',
        'USER': '{db_user}',
        'PASSWORD': '{db_password}',
        'HOST': '{db_host}',
        'PORT': '{db_port}',
    }}
}}"""
        
        content = content.replace(old_config, new_config)
        
        with open(settings_file, 'w') as f:
            f.write(content)
        
        print("✓ Database configuration updated")
        return True
    except Exception as e:
        print(f"✗ Failed to update database configuration: {e}")
        return False

def create_database():
    """Create MySQL database"""
    print("\nCreating MySQL database...")
    db_name = input("Enter database name (default: canteen_db): ").strip() or "canteen_db"
    
    try:
        # Try to create database using MySQL command
        cmd = f"mysql -u root -p -e \"CREATE DATABASE IF NOT EXISTS {db_name};\""
        subprocess.run(cmd, shell=True, check=True)
        print(f"✓ Database '{db_name}' created successfully")
        return True
    except subprocess.CalledProcessError:
        print(f"⚠ Could not create database automatically. Please create it manually:")
        print(f"   mysql -u root -p")
        print(f"   CREATE DATABASE {db_name};")
        return input("Press Enter when database is created...")

def run_migrations():
    """Run Django migrations"""
    commands = [
        ("python manage.py makemigrations", "Creating migrations"),
        ("python manage.py migrate", "Applying migrations"),
        ("python manage.py seed_data", "Seeding database with sample data")
    ]
    
    for command, description in commands:
        if not run_command(command, description):
            return False
    return True

def main():
    """Main setup function"""
    print("Canteen Management System Setup")
    print("=" * 50)
    
    # Check Python
    if not check_python():
        print("\nPlease install Python 3.8+ and try again.")
        return
    
    # Install dependencies
    if not install_dependencies():
        print("\nFailed to install dependencies. Please check your Python/pip installation.")
        return
    
    # Setup database
    if not setup_database():
        print("\nFailed to configure database. Please check your settings.")
        return
    
    # Create database
    create_database()
    
    # Run migrations
    if not run_migrations():
        print("\nFailed to run migrations. Please check your database connection.")
        return
    
    print("\n" + "=" * 50)
    print("✓ Setup completed successfully!")
    print("\nNext steps:")
    print("1. Start the development server: python manage.py runserver")
    print("2. Open your browser to: http://127.0.0.1:8000/")
    print("3. Login with admin/admin123 or customer/customer123")
    print("\nFor detailed instructions, see SETUP_INSTRUCTIONS.md")

if __name__ == "__main__":
    main()
