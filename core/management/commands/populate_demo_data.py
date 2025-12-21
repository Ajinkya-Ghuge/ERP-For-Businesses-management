from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group, Permission
from django.contrib.contenttypes.models import ContentType
from core.models import UserRole
from customers.models import Customer
from products.models import Product


class Command(BaseCommand):
    help = 'Populate the database with demo data'

    def handle(self, *args, **kwargs):
        # Create groups
        admin_group, _ = Group.objects.get_or_create(name='Admin')
        sales_group, _ = Group.objects.get_or_create(name='Sales User')

        # Create superuser
        if not User.objects.filter(username='admin').exists():
            admin_user = User.objects.create_superuser('admin', 'admin@erp.local', 'admin123')
            UserRole.objects.create(user=admin_user, role='admin')
            self.stdout.write(self.style.SUCCESS('✓ Admin user created (admin/admin123)'))

        # Create sales user
        if not User.objects.filter(username='sales').exists():
            sales_user = User.objects.create_user('sales', 'sales@erp.local', 'sales123')
            UserRole.objects.create(user=sales_user, role='sales_user')
            self.stdout.write(self.style.SUCCESS('✓ Sales user created (sales/sales123)'))

        # Create demo products
        products_data = [
            {'sku': 'LAP001', 'name': 'Laptop Pro 15', 'category': 'Electronics', 'cost_price': 600, 'selling_price': 899, 'stock_qty': 15},
            {'sku': 'LAP002', 'name': 'Laptop Basic 13', 'category': 'Electronics', 'cost_price': 400, 'selling_price': 599, 'stock_qty': 25},
            {'sku': 'MON001', 'name': 'Monitor 27 inch', 'category': 'Electronics', 'cost_price': 150, 'selling_price': 249, 'stock_qty': 8},
            {'sku': 'KEY001', 'name': 'Mechanical Keyboard', 'category': 'Accessories', 'cost_price': 50, 'selling_price': 99, 'stock_qty': 45},
            {'sku': 'MOU001', 'name': 'Wireless Mouse', 'category': 'Accessories', 'cost_price': 20, 'selling_price': 49, 'stock_qty': 60},
            {'sku': 'USB001', 'name': 'USB-C Hub', 'category': 'Accessories', 'cost_price': 30, 'selling_price': 79, 'stock_qty': 5},
            {'sku': 'CAM001', 'name': 'HD Webcam', 'category': 'Electronics', 'cost_price': 40, 'selling_price': 99, 'stock_qty': 12},
            {'sku': 'HEAD001', 'name': 'Wireless Headphones', 'category': 'Accessories', 'cost_price': 60, 'selling_price': 149, 'stock_qty': 20},
        ]

        for product_data in products_data:
            if not Product.objects.filter(sku=product_data['sku']).exists():
                Product.objects.create(**product_data)

        self.stdout.write(self.style.SUCCESS(f'✓ {len(products_data)} demo products created'))

        # Create demo customers
        customers_data = [
            {'customer_code': 'CUST001', 'name': 'ABC Corporation', 'email': 'contact@abccorp.com', 'phone': '555-1001', 'opening_balance': 5000},
            {'customer_code': 'CUST002', 'name': 'XYZ Industries', 'email': 'sales@xyz.com', 'phone': '555-1002', 'opening_balance': 2500},
            {'customer_code': 'CUST003', 'name': 'Tech Retail Ltd', 'email': 'orders@techretail.com', 'phone': '555-1003', 'opening_balance': 0},
            {'customer_code': 'CUST004', 'name': 'Digital Solutions Inc', 'email': 'contact@digisol.com', 'phone': '555-1004', 'opening_balance': 1000},
            {'customer_code': 'CUST005', 'name': 'Global Enterprises', 'email': 'purchasing@globalent.com', 'phone': '555-1005', 'opening_balance': 7500},
        ]

        for customer_data in customers_data:
            if not Customer.objects.filter(customer_code=customer_data['customer_code']).exists():
                Customer.objects.create(**customer_data)

        self.stdout.write(self.style.SUCCESS(f'✓ {len(customers_data)} demo customers created'))

        self.stdout.write(self.style.SUCCESS('\n✅ Demo data populated successfully!'))
        self.stdout.write(self.style.WARNING('\n📌 Login credentials:'))
        self.stdout.write('  Admin: admin / admin123')
        self.stdout.write('  Sales: sales / sales123')
