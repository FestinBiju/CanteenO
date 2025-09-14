from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from menu.models import MenuItem

User = get_user_model()


class Command(BaseCommand):
    help = 'Seed the database with initial data'

    def handle(self, *args, **options):
        self.stdout.write('Seeding database...')
        
        # Create admin user
        if not User.objects.filter(username='admin').exists():
            admin_user = User.objects.create_user(
                username='admin',
                email='admin@canteen.com',
                password='admin123',
                role='admin',
                is_staff=True,
                is_superuser=True
            )
            self.stdout.write(
                self.style.SUCCESS(f'Created admin user: {admin_user.username}')
            )
        else:
            self.stdout.write('Admin user already exists')
        
        # Create sample customer
        if not User.objects.filter(username='customer').exists():
            customer_user = User.objects.create_user(
                username='customer',
                email='customer@canteen.com',
                password='customer123',
                role='customer'
            )
            self.stdout.write(
                self.style.SUCCESS(f'Created customer user: {customer_user.username}')
            )
        else:
            self.stdout.write('Customer user already exists')
        
        # Create menu items
        menu_items_data = [
            # Appetizers
            {
                'name': 'Chicken Wings',
                'description': 'Crispy chicken wings with your choice of sauce',
                'price': 8.99,
                'category': 'appetizer'
            },
            {
                'name': 'Mozzarella Sticks',
                'description': 'Golden fried mozzarella sticks with marinara sauce',
                'price': 6.99,
                'category': 'appetizer'
            },
            {
                'name': 'Buffalo Cauliflower',
                'description': 'Crispy cauliflower florets with buffalo sauce',
                'price': 7.99,
                'category': 'appetizer'
            },
            
            # Main Courses
            {
                'name': 'Grilled Chicken Sandwich',
                'description': 'Grilled chicken breast with lettuce, tomato, and mayo on a brioche bun',
                'price': 12.99,
                'category': 'main_course'
            },
            {
                'name': 'Beef Burger',
                'description': 'Juicy beef patty with cheese, lettuce, tomato, and special sauce',
                'price': 14.99,
                'category': 'main_course'
            },
            {
                'name': 'Fish and Chips',
                'description': 'Beer-battered fish with crispy fries and tartar sauce',
                'price': 13.99,
                'category': 'main_course'
            },
            {
                'name': 'Vegetarian Pasta',
                'description': 'Penne pasta with seasonal vegetables in a creamy tomato sauce',
                'price': 11.99,
                'category': 'main_course'
            },
            {
                'name': 'BBQ Ribs',
                'description': 'Slow-cooked pork ribs with BBQ sauce and coleslaw',
                'price': 16.99,
                'category': 'main_course'
            },
            
            # Desserts
            {
                'name': 'Chocolate Cake',
                'description': 'Rich chocolate cake with chocolate ganache',
                'price': 5.99,
                'category': 'dessert'
            },
            {
                'name': 'Apple Pie',
                'description': 'Homemade apple pie with vanilla ice cream',
                'price': 6.99,
                'category': 'dessert'
            },
            {
                'name': 'Tiramisu',
                'description': 'Classic Italian dessert with coffee and mascarpone',
                'price': 7.99,
                'category': 'dessert'
            },
            
            # Beverages
            {
                'name': 'Fresh Orange Juice',
                'description': 'Freshly squeezed orange juice',
                'price': 3.99,
                'category': 'beverage'
            },
            {
                'name': 'Iced Coffee',
                'description': 'Cold brew coffee with ice and cream',
                'price': 4.99,
                'category': 'beverage'
            },
            {
                'name': 'Green Tea',
                'description': 'Premium green tea served hot',
                'price': 2.99,
                'category': 'beverage'
            },
            {
                'name': 'Coca Cola',
                'description': 'Classic Coca Cola soft drink',
                'price': 2.49,
                'category': 'beverage'
            },
            
            # Snacks
            {
                'name': 'French Fries',
                'description': 'Crispy golden french fries with sea salt',
                'price': 4.99,
                'category': 'snack'
            },
            {
                'name': 'Onion Rings',
                'description': 'Crispy beer-battered onion rings',
                'price': 5.99,
                'category': 'snack'
            },
            {
                'name': 'Mixed Nuts',
                'description': 'Assorted roasted nuts and dried fruits',
                'price': 6.99,
                'category': 'snack'
            }
        ]
        
        created_count = 0
        for item_data in menu_items_data:
            item, created = MenuItem.objects.get_or_create(
                name=item_data['name'],
                defaults=item_data
            )
            if created:
                created_count += 1
                self.stdout.write(f'Created menu item: {item.name}')
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {created_count} menu items')
        )
        
        self.stdout.write(
            self.style.SUCCESS('Database seeding completed!')
        )
