from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import StockMovement
from products.models import Product
from core.models import UserRole


@login_required
def stock_movements_list(request):
    """View all stock movements with filtering options"""
    movements = StockMovement.objects.all()
    
    # Filter by product
    product_filter = request.GET.get('product')
    if product_filter:
        movements = movements.filter(product__id=product_filter)
    
    # Filter by movement type
    movement_type = request.GET.get('type')
    if movement_type:
        movements = movements.filter(movement_type=movement_type)
    
    # Filter by user
    user_filter = request.GET.get('user')
    if user_filter:
        movements = movements.filter(user__id=user_filter)
    
    products = Product.objects.all()
    context = {
        'movements': movements,
        'products': products,
        'selected_product': product_filter,
        'selected_type': movement_type,
        'selected_user': user_filter,
    }
    return render(request, 'stock/movements_list.html', context)
