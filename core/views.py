from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.db.models import Count, Sum, F
from django.utils import timezone
from django.http import HttpResponse
from datetime import timedelta
import openpyxl
from openpyxl.styles import Font, PatternFill
from customers.models import Customer
from sales.models import SalesOrder, SalesOrderDetail
from products.models import Product
from stock.models import StockMovement
from .models import UserRole
from .forms import CustomUserCreationForm


def is_admin(user):
    try:
        return user.userrole.role == 'admin'
    except UserRole.DoesNotExist:
        return False


@require_http_methods(["GET", "POST"])
def user_login(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'core/login.html')


@require_http_methods(["GET", "POST"])
def user_register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Account created successfully! You can now log in.')
            return redirect('login')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'core/register.html', {'form': form})


@require_http_methods(["GET"])
@login_required
def user_logout(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('login')


@login_required
@require_http_methods(["GET", "POST"])
def account_settings(request):
    try:
        current_role = request.user.userrole.role
    except UserRole.DoesNotExist:
        current_role = 'sales_user'
        UserRole.objects.create(user=request.user, role=current_role)

    if request.method == 'POST':
        if 'change_role' in request.POST:
            selected_role = request.POST.get('role')

            if selected_role not in ('admin', 'sales_user'):
                messages.error(request, 'Please select a valid role.')
            else:
                user_role, _ = UserRole.objects.get_or_create(user=request.user)
                user_role.role = selected_role
                user_role.save()
                messages.success(request, f'Your role was changed to {user_role.get_role_display()}.')
                return redirect('account_settings')

    context = {
        'current_role': current_role,
        'is_admin': is_admin(request.user),
    }
    return render(request, 'core/account_settings.html', context)


@login_required
def dashboard(request):
    # Dashboard stats
    total_customers = Customer.objects.count()
    total_products = Product.objects.count()
    
    # Today's sales
    today = timezone.now().date()
    today_orders = SalesOrder.objects.filter(order_date=today, status='confirmed')
    today_sales = today_orders.aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    
    # Low stock items
    low_stock = Product.objects.filter(stock_qty__lt=10)
    
    # Recent orders
    recent_orders = SalesOrder.objects.all()[:10]
    
    context = {
        'total_customers': total_customers,
        'total_products': total_products,
        'today_sales': today_sales,
        'low_stock_count': low_stock.count(),
        'low_stock': low_stock,
        'recent_orders': recent_orders,
        'is_admin': is_admin(request.user),
    }
    
    return render(request, 'core/dashboard.html', context)




@login_required
def export_sales_report(request):
    if not is_admin(request.user):
        messages.error(request, 'Only admins can export reports.')
        return redirect('dashboard')
    
    # Get all confirmed orders
    orders = SalesOrder.objects.filter(status='confirmed')
    
    # Create workbook
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Sales Report"
    
    # Header styling
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF")
    
    # Headers
    headers = ['Order Number', 'Customer', 'Order Date', 'Total Amount', 'Status']
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.fill = header_fill
        cell.font = header_font
    
    # Data
    for row, order in enumerate(orders, 2):
        ws.cell(row=row, column=1, value=order.order_number)
        ws.cell(row=row, column=2, value=order.customer.name)
        ws.cell(row=row, column=3, value=order.order_date)
        ws.cell(row=row, column=4, value=float(order.total_amount))
        ws.cell(row=row, column=5, value=order.status)
    
    # Adjust column widths
    ws.column_dimensions['A'].width = 15
    ws.column_dimensions['B'].width = 20
    ws.column_dimensions['C'].width = 12
    ws.column_dimensions['D'].width = 15
    ws.column_dimensions['E'].width = 12
    
    # Response
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=sales_report.xlsx'
    wb.save(response)
    
    return response
