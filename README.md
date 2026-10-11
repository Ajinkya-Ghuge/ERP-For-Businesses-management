# Mini ERP System

**Author:** Ajinkya Ghuge  
**Technology Stack:** Django 5.1, Python 3.11+, Bootstrap 5, SQLite  
**Project Type:** Enterprise Resource Planning (ERP) System

A comprehensive yet simplified Enterprise Resource Planning (ERP) system built with Django for managing products, customers, sales orders, and stock movements. This system provides role-based access control and real-time inventory management capabilities.

## 🎯 Project Overview

This Mini ERP System is designed to streamline business operations by providing a centralized platform for managing:
- Product catalog and inventory
- Customer database
- Sales order processing
- Stock movement tracking
- Sales reporting and analytics

The system implements **role-based access control** to ensure proper authorization, with distinct permissions for administrators and sales personnel. All stock movements are automatically tracked and logged, providing complete visibility into inventory changes.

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
- **Python 3.11 or higher** (Python 3.12+ recommended for Django 6.0)
- **pip** (Python package manager)
- **Git** (for cloning the repository)

### Installation Steps

1. **Clone the Repository**
   ```bash
   git clone https://github.com/FelopaterAdel/-Mini-ERP-System-by-Django.git
   cd -Mini-ERP-System-by-Django
   ```

2. **Create Virtual Environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   
   **Note:** If you encounter Django version issues, ensure your Python version matches:
   - Django 6.0+ requires Python 3.12+
   - Django 5.1 works with Python 3.11+

4. **Run Database Migrations**
   ```bash
   python manage.py migrate
   ```

5. **Populate Demo Data (Optional but Recommended)**
   ```bash
   python manage.py populate_demo_data
   ```
   This creates sample users, products, and customers for testing.

6. **Start Development Server**
   ```bash
   python manage.py runserver
   ```

7. **Access the Application**
   - **Main Application:** http://localhost:8000
   - **Django Admin Panel:** http://localhost:8000/admin

### Default Login Credentials

After running `populate_demo_data`:

**Admin User**
- Username: `admin`
- Password: `admin123`

**Sales User**
- Username: `sales`
- Password: `sales123`

## 📊 Technology Stack

### Backend
- **Django 5.1** - Web framework
- **Django REST Framework 3.16.1** - API development
- **SQLite** - Default database (easily switchable to PostgreSQL/MySQL)
- **Python 3.11+** - Programming language

### Frontend
- **Bootstrap 5** - Responsive UI framework
- **HTML5/CSS3** - Markup and styling
- **JavaScript** - Client-side interactivity

### Libraries & Tools
- **Pillow 10.4.0** - Image processing for product images
- **OpenPyXL 3.1.5** - Excel report generation
- **python-decouple 3.8** - Environment variable management

## 📁 Project Structure

```
Mini ERP System/
├── erp_system/              # Main Django project directory
│   ├── settings.py          # Project configuration
│   ├── urls.py              # URL routing configuration
│   ├── wsgi.py              # WSGI application entry point
│   └── asgi.py              # ASGI application entry point
│
├── core/                    # Core application (authentication, dashboard)
│   ├── management/          # Custom management commands
│   │   └── commands/
│   │       └── populate_demo_data.py  # Demo data generator
│   ├── models.py            # UserRole model
│   ├── views.py             # Login, dashboard, reports views
│   ├── forms.py             # Authentication forms
│   └── urls.py              # Core URL patterns
│
├── products/                # Product management module
│   ├── models.py            # Product model
│   ├── views.py             # Product CRUD operations
│   ├── forms.py             # Product forms
│   ├── admin.py             # Django admin configuration
│   └── urls.py              # Product URL patterns
│
├── customers/               # Customer management module
│   ├── models.py            # Customer model
│   ├── views.py             # Customer CRUD operations
│   ├── forms.py             # Customer forms
│   └── urls.py              # Customer URL patterns
│
├── sales/                   # Sales order management module
│   ├── models.py            # SalesOrder, SalesOrderDetail models
│   ├── views.py             # Order CRUD and status management
│   ├── forms.py             # Order forms
│   └── urls.py              # Sales URL patterns
│
├── stock/                   # Stock movement tracking module
│   ├── models.py            # StockMovement model
│   ├── views.py             # Stock history views
│   └── admin.py             # Stock admin configuration
│
├── templates/               # HTML templates
│   ├── base.html            # Base template with navigation
│   ├── core/                # Core app templates
│   │   ├── login.html       # Login page
│   │   └── dashboard.html   # Dashboard page
│   ├── products/            # Product templates
│   │   ├── product_list.html
│   │   ├── product_form.html
│   │   └── product_detail.html
│   ├── customers/           # Customer templates
│   │   ├── customer_list.html
│   │   ├── customer_form.html
│   │   └── customer_detail.html
│   └── sales/               # Sales templates
│       ├── sales_list.html
│       ├── sales_form.html
│       └── sales_detail.html
│
├── media/                   # User-uploaded files (product images)
├── static/                  # Static files (CSS, JS, images)
├── db.sqlite3               # SQLite database file
├── manage.py                # Django management script
├── requirements.txt         # Python dependencies
└── README.md                # Project documentation
```

## 🗄️ Database Models

### Product Model
Stores product information and inventory levels.

| Field | Type | Description |
|-------|------|-------------|
| `sku` | CharField(50) | Unique product identifier |
| `name` | CharField(200) | Product name |
| `category` | CharField(100) | Product category |
| `cost_price` | DecimalField | Purchase/cost price |
| `selling_price` | DecimalField | Selling price |
| `stock_qty` | IntegerField | Current stock quantity |
| `image` | ImageField | Product image (optional) |
| `created_at` | DateTimeField | Record creation timestamp |
| `updated_at` | DateTimeField | Last update timestamp |

### Customer Model
Manages customer information and opening balances.

| Field | Type | Description |
|-------|------|-------------|
| `customer_code` | CharField(20) | Unique customer code |
| `name` | CharField(200) | Customer name |
| `phone` | CharField(20) | Contact number (optional) |
| `address` | TextField | Address (optional) |
| `email` | EmailField | Email address (optional) |
| `opening_balance` | DecimalField | Initial account balance |
| `created_at` | DateTimeField | Record creation timestamp |
| `updated_at` | DateTimeField | Last update timestamp |

### SalesOrder Model
Tracks sales orders and their status.

| Field | Type | Description |
|-------|------|-------------|
| `order_number` | CharField(20) | Auto-generated order ID |
| `customer` | ForeignKey | Link to Customer |
| `order_date` | DateField | Order date |
| `status` | CharField(20) | pending/confirmed/cancelled |
| `created_by` | ForeignKey | User who created order |
| `total_amount` | DecimalField | Total order value |
| `created_at` | DateTimeField | Record creation timestamp |
| `updated_at` | DateTimeField | Last update timestamp |

### SalesOrderDetail Model
Stores individual line items for each order.

| Field | Type | Description |
|-------|------|-------------|
| `sales_order` | ForeignKey | Link to SalesOrder |
| `product` | ForeignKey | Link to Product |
| `quantity` | IntegerField | Quantity ordered |
| `price` | DecimalField | Unit price at time of order |
| `total` | DecimalField | Line total (quantity × price) |

### StockMovement Model
Logs all inventory movements for audit trail.

| Field | Type | Description |
|-------|------|-------------|
| `product` | ForeignKey | Link to Product |
| `quantity` | IntegerField | Movement quantity |
| `movement_type` | CharField(10) | 'in' or 'out' |
| `reference_order` | CharField(50) | Related order number |
| `user` | ForeignKey | User who performed action |
| `timestamp` | DateTimeField | Movement timestamp |

### UserRole Model
Manages user roles and permissions.

| Field | Type | Description |
|-------|------|-------------|
| `user` | OneToOneField | Link to Django User |
| `role` | CharField(20) | 'admin' or 'sales_user' |

## 🔗 API Endpoints

### Product Endpoints
| Method | Endpoint | Description | Access |
|--------|----------|-------------|--------|
| GET | `/products/` | List all products | All authenticated users |
| GET | `/products/<id>/` | View product details | All authenticated users |
| POST | `/products/create/` | Create new product | Admin only |
| POST | `/products/<id>/edit/` | Update product | Admin only |
| POST | `/products/<id>/delete/` | Delete product | Admin only |

### Customer Endpoints
| Method | Endpoint | Description | Access |
|--------|----------|-------------|--------|
| GET | `/customers/` | List all customers | All authenticated users |
| GET | `/customers/<id>/` | View customer details | All authenticated users |
| POST | `/customers/create/` | Create new customer | Admin & Sales users |
| POST | `/customers/<id>/edit/` | Update customer | Admin only |
| POST | `/customers/<id>/delete/` | Delete customer | Admin only |

### Sales Order Endpoints
| Method | Endpoint | Description | Access |
|--------|----------|-------------|--------|
| GET | `/sales/` | List all orders | All authenticated users |
| GET | `/sales/<id>/` | View order details | All authenticated users |
| POST | `/sales/create/` | Create new order | Admin & Sales users |
| POST | `/sales/<id>/edit/` | Update order | Admin only (pending orders) |
| POST | `/sales/<id>/confirm/` | Confirm order | Admin only |
| POST | `/sales/<id>/cancel/` | Cancel order | Admin only |

### Dashboard & Reports
| Method | Endpoint | Description | Access |
|--------|----------|-------------|--------|
| GET | `/` | Main dashboard | All authenticated users |
| GET | `/stock-movements/` | Stock movement log | All authenticated users |
| GET | `/export-sales/` | Export sales to Excel | Admin only |

## 🔄 Key Features Implementation

### Automatic Stock Management
The system implements intelligent stock tracking:

1. **Order Creation** - Creates order with "pending" status (no stock change)
2. **Order Confirmation** - Automatically:
   - Decreases product stock quantities
   - Creates "out" stock movement records
   - Logs the user and timestamp
3. **Order Cancellation** - Automatically:
   - Restores product stock quantities
   - Creates "in" stock movement records
   - Maintains complete audit trail

### Role-Based Access Control
Two distinct user roles with different permissions:

**Admin Role:**
- Full CRUD access to all entities
- Can confirm/cancel orders
- Can export reports
- Manages all products and customers

**Sales User Role:**
- Can view all products (read-only)
- Can create customers (but not edit/delete)
- Can create sales orders
- Cannot confirm/cancel orders
- Limited dashboard access

### Order Workflow
```
1. Create Order (Status: Pending)
   ↓
2. Add Products & Quantities
   ↓
3. Admin Reviews Order
   ↓
4. Confirm Order → Stock Decreases
   OR
   Cancel Order → Stock Restored (if was confirmed)
```

## 🧪 Testing the Application

### Test Scenario 1: Create and Confirm Order
1. Login as **admin** (admin/admin123)
2. Navigate to **Sales Orders**
3. Click **"New Order"**
4. Select a customer from dropdown
5. Add products with desired quantities
6. Click **"Save Order"** (Order created with "pending" status)
7. Click **"Confirm Order"** button
8. ✅ **Result:** Stock quantities automatically decrease

### Test Scenario 2: Cancel Order
1. From order detail page, click **"Cancel Order"**
2. ✅ **Result:** Stock quantities are restored

### Test Scenario 3: View Stock Movements
1. Go to **"Stock Movements"** from navigation menu
2. View complete history of all stock changes
3. Filter by product SKU if needed
4. See who made changes and when

### Test Scenario 4: Export Sales Report
1. Login as **admin**
2. Go to **Dashboard**
3. Click **"Export Sales"** button
4. ✅ **Result:** Excel file downloads with all confirmed orders

### Test Scenario 5: Sales User Permissions
1. Login as **sales** (sales/sales123)
2. Try to edit a product
3. ✅ **Result:** Access denied (sales users can only view products)
4. Create a new sales order
5. ✅ **Result:** Order created successfully (sales users can create orders)

## 🎨 User Interface Features

- **Responsive Design** - Works on desktop, tablet, and mobile
- **Bootstrap 5** - Modern, professional appearance
- **Role-Based Menus** - Dynamic navigation based on user permissions
- **Search & Filter** - Quickly find products, customers, and orders
- **Pagination** - Efficient handling of large datasets
- **Low Stock Alerts** - Dashboard highlights products with low inventory
- **Real-Time Metrics** - Dashboard shows current business statistics

## ✨ Bonus Features Implemented

✅ **Product Image Upload** - Visual product catalog with image support  
✅ **Pagination & Search** - Efficient browsing of large datasets  
✅ **Role-Based Menu Display** - Dynamic UI based on user permissions  
✅ **Interactive Dashboard** - Real-time business metrics and KPIs  
✅ **Excel Export** - Professional sales reports in XLSX format  
✅ **Low Stock Alerts** - Automatic notifications for inventory replenishment  
✅ **Complete Stock History** - Full audit trail of all inventory movements  
✅ **Auto-Generated Order Numbers** - Unique order identifiers  
✅ **Customer Balance Tracking** - Opening balance management  
✅ **Multi-Status Order Management** - Pending/Confirmed/Cancelled workflow

## 🚀 Future Enhancements

Potential features for future development:

- 📧 **Email Notifications** - Order confirmations and low stock alerts
- 📱 **Mobile App** - Native iOS/Android applications
- 📊 **Advanced Analytics** - Sales trends, profit analysis, forecasting
- 🔍 **Barcode Scanning** - Quick product lookup and inventory management
- 💳 **Payment Integration** - Stripe, PayPal integration
- 📦 **Purchase Orders** - Vendor management and procurement
- 🏢 **Multi-Warehouse** - Support for multiple storage locations
- 📄 **Invoice Generation** - PDF invoices with company branding
- 🌐 **Multi-Language** - Internationalization support
- 🔐 **Two-Factor Authentication** - Enhanced security

## 🐛 Known Issues & Limitations

- Currently uses SQLite (not recommended for production at scale)
- No real-time notifications (requires WebSocket implementation)
- Single currency support (no multi-currency handling)
- Basic reporting (no advanced analytics dashboard)

## 📝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/YourFeature`)
3. Commit your changes (`git commit -m 'Add some feature'`)
4. Push to the branch (`git push origin feature/YourFeature`)
5. Open a Pull Request

## 📄 License

This project is open source and available for educational purposes.

## 👤 Author

**Ajinkya Ghuge**

- GitHub: [@AjinkyaGhuge](https://github.com/AjinkyaGhuge) *(update with your actual GitHub)*
- Email: ajinkya.ghuge@example.com *(update with your email)*
- LinkedIn: [Ajinkya Ghuge](https://linkedin.com/in/ajinkya-ghuge) *(update with your LinkedIn)*

## 🙏 Acknowledgments

- Original repository by [FelopaterAdel](https://github.com/FelopaterAdel)
- Django framework and community
- Bootstrap team for the UI framework
- All open-source contributors

## 📞 Support

For support, please open an issue in the GitHub repository or contact the author directly.

---

**Made with ❤️ by Ajinkya Ghuge**