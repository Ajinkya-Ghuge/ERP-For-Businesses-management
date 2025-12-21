# Mini ERP System

A simplified Enterprise Resource Planning (ERP) system built with Django for managing products, customers, sales orders, and stock movements.

## Features

### 🔐 Authentication & Permissions
- User login system
- Two user roles:
  - **Admin**: Full access to all features
  - **Sales User**: Can only create sales orders, view products and customers

### 📦 Product Management
- Create, read, update, delete products
- Track product SKU, name, category, cost price, selling price
- Manage stock quantities
- Upload product images
- Admin-only CRUD operations
- Sales users can view products only

### 👥 Customer Management
- Create customers with code, name, phone, address, email
- Track opening balance
- Both admin and sales users can create customers
- Admin can edit and delete customers
- Sales users cannot delete customers

### 📋 Sales Orders
- Create sales orders with automatic order number generation
- Add multiple items per order with quantity and price
- Three order statuses: Pending, Confirmed, Cancelled
- Automatic stock reduction when order is confirmed
- Automatic stock restoration when order is cancelled
- Track order creator and date

### 📊 Stock Movements
- Automatic logging of all stock movements
- Track product, quantity, type (in/out), reference order, user, and timestamp
- View complete stock history

### 💼 Dashboard
- Overview of key metrics:
  - Total customers
  - Total products
  - Today's sales amount
  - Low stock items count
- Quick access to low stock items
- Recent orders list
- Quick action buttons

### 📥 Reporting
- Export sales reports to Excel (XLSX)
- Formatted report with headers and proper styling

### 🎨 User Interface
- Bootstrap 5 responsive design
- Modern, intuitive dashboard
- Role-based menu display
- Search and filter functionality
- Pagination support

## Setup Instructions

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)

### Installation

1. **Create Virtual Environment**
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # On Windows
   # or
   source venv/bin/activate  # On macOS/Linux
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run Migrations**
   ```bash
   python manage.py migrate
   ```

4. **Populate Demo Data**
   ```bash
   python manage.py populate_demo_data
   ```

5. **Start Development Server**
   ```bash
   python manage.py runserver
   ```

6. **Access Application**
   - Open browser and go to: `http://localhost:8000`
   - Admin URL: `http://localhost:8000/admin`

### Default Login Credentials

After running `populate_demo_data`:

**Admin User**
- Username: `admin`
- Password: `admin123`

**Sales User**
- Username: `sales`
- Password: `sales123`

## Project Structure

```
Mini ERP System/
├── erp_system/          # Main Django project
│   ├── settings.py      # Project settings
│   ├── urls.py          # URL routing
│   └── wsgi.py          # WSGI configuration
├── core/                # Core app (authentication, dashboard)
│   ├── models.py        # UserRole model
│   ├── views.py         # Login, dashboard, reports
│   └── urls.py
├── products/            # Product management
│   ├── models.py        # Product model
│   ├── views.py         # Product CRUD
│   ├── forms.py         # Product forms
│   └── urls.py
├── customers/           # Customer management
│   ├── models.py        # Customer model
│   ├── views.py         # Customer CRUD
│   ├── forms.py         # Customer forms
│   └── urls.py
├── sales/               # Sales orders
│   ├── models.py        # SalesOrder, SalesOrderDetail
│   ├── views.py         # Order CRUD and actions
│   ├── forms.py         # Order forms
│   └── urls.py
├── stock/               # Stock movements
│   ├── models.py        # StockMovement model
│   └── admin.py
├── templates/           # HTML templates
│   ├── base.html        # Base template
│   ├── core/            # Core templates
│   ├── products/        # Product templates
│   ├── customers/       # Customer templates
│   └── sales/           # Sales templates
├── manage.py            # Django management script
└── requirements.txt     # Python dependencies
```

## Database Models

### Product
- `sku` (CharField, unique)
- `name` (CharField)
- `category` (CharField)
- `cost_price` (DecimalField)
- `selling_price` (DecimalField)
- `stock_qty` (IntegerField)
- `image` (ImageField, optional)
- `created_at`, `updated_at` (DateTimeField)

### Customer
- `customer_code` (CharField, unique)
- `name` (CharField)
- `phone` (CharField, optional)
- `address` (TextField, optional)
- `email` (EmailField, optional)
- `opening_balance` (DecimalField)
- `created_at`, `updated_at` (DateTimeField)

### SalesOrder
- `order_number` (CharField, auto-generated)
- `customer` (ForeignKey to Customer)
- `order_date` (DateField)
- `status` (CharField: pending/confirmed/cancelled)
- `created_by` (ForeignKey to User)
- `total_amount` (DecimalField)
- `created_at`, `updated_at` (DateTimeField)

### SalesOrderDetail
- `sales_order` (ForeignKey to SalesOrder)
- `product` (ForeignKey to Product)
- `quantity` (IntegerField)
- `price` (DecimalField)
- `total` (DecimalField, auto-calculated)

### StockMovement
- `product` (ForeignKey to Product)
- `quantity` (IntegerField)
- `movement_type` (CharField: in/out)
- `reference_order` (CharField)
- `user` (ForeignKey to User)
- `timestamp` (DateTimeField)

### UserRole
- `user` (OneToOneField to User)
- `role` (CharField: admin/sales_user)

## API Endpoints

### Products
- `GET /products/` - List products
- `GET /products/<id>/` - View product
- `POST /products/create/` - Create product (admin only)
- `POST /products/<id>/edit/` - Edit product (admin only)
- `POST /products/<id>/delete/` - Delete product (admin only)

### Customers
- `GET /customers/` - List customers
- `GET /customers/<id>/` - View customer
- `POST /customers/create/` - Create customer
- `POST /customers/<id>/edit/` - Edit customer (admin only)
- `POST /customers/<id>/delete/` - Delete customer (admin only)

### Sales Orders
- `GET /sales/` - List orders
- `GET /sales/<id>/` - View order
- `POST /sales/create/` - Create order
- `POST /sales/<id>/edit/` - Edit order (admin only)
- `POST /sales/<id>/confirm/` - Confirm order (admin only)
- `POST /sales/<id>/cancel/` - Cancel order (admin only)

### Dashboard & Reports
- `GET /` - Dashboard
- `GET /stock-movements/` - Stock movement log
- `GET /export-sales/` - Export sales to Excel

## Key Features Implementation

### Stock Management
- When an order is **confirmed**, stock automatically decreases
- When an order is **cancelled**, stock automatically returns to inventory
- All stock movements are logged with product, quantity, user, and timestamp

### User Roles
- **Admin**: Can manage all entities (products, customers, orders)
- **Sales User**: Can only view products, manage customers (create only), create and view orders

### Order Workflow
1. Create order (pending status)
2. Add items to order
3. Confirm order (stock decreases, movement logged)
4. Cancel order if needed (stock restored, movement logged)

## Testing the Application

### Create a Test Order
1. Login as admin
2. Go to Sales Orders
3. Click "New Order"
4. Select customer
5. Add products with quantities
6. Save order
7. Confirm order (stock will update automatically)

### View Stock Movements
1. Go to "Stock Movements" in menu
2. View all stock in/out movements
3. Filter by product SKU if needed

### Export Reports
1. Login as admin
2. Go to Dashboard
3. Click "Export Sales" button
4. Excel file will download with all confirmed orders

## Bonus Features Implemented

✅ Product images upload  
✅ Pagination and search  
✅ Role-based menu display  
✅ Dashboard with key metrics  
✅ Excel export functionality  
✅ Low stock alerts  
✅ Stock movement history  

