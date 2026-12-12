from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from django.db.models import Q
from django.http import JsonResponse
from .models import SalesOrder, SalesOrderDetail
from .forms import SalesOrderForm, SalesOrderDetailFormSet
from products.models import Product
from stock.models import StockMovement
from core.models import UserRole

def is_admin(user):
    try:
        return user.userrole.role == 'admin'
    except UserRole.DoesNotExist:
        return False

@login_required
def sales_order_list(request):
    search_query = request.GET.get('search', '')
    status = request.GET.get('status', '')
    
    orders = SalesOrder.objects.all()
    
    if search_query:
        orders = orders.filter(order_number__icontains=search_query)
    
    if status:
        orders = orders.filter(status=status)
    
    context = {
        'orders': orders,
        'search_query': search_query,
        'selected_status': status,
        'is_admin': is_admin(request.user),
    }
    return render(request, 'sales/order_list.html', context)


@login_required
def sales_order_detail(request, pk):
    order = get_object_or_404(SalesOrder, pk=pk)
    details = order.salesorderdetail_set.all()
    context = {'order': order, 'details': details, 'is_admin': is_admin(request.user)}
    return render(request, 'sales/order_detail.html', context)


@login_required
def sales_order_create(request):
    if request.method == 'POST':
        form = SalesOrderForm(request.POST)
        formset = SalesOrderDetailFormSet(request.POST)
        
        if form.is_valid() and formset.is_valid():
            order = form.save(commit=False)
            order.created_by = request.user
            order.save()
            
            formset.instance = order
            formset.save()
            
            order.calculate_total()
            order.save()
            
            messages.success(request, f'Sales Order {order.order_number} created successfully.')
            return redirect('sales_order_detail', pk=order.pk)
    else:
        form = SalesOrderForm()
        formset = SalesOrderDetailFormSet()
    
    return render(request, 'sales/order_form.html', {'form': form, 'formset': formset, 'action': 'Create'})


@login_required
def sales_order_update(request, pk):
    if not is_admin(request.user):
        messages.error(request, 'Only admins can edit sales orders.')
        return redirect('sales_order_list')
    
    order = get_object_or_404(SalesOrder, pk=pk)
    
    if request.method == 'POST':
        form = SalesOrderForm(request.POST, instance=order)
        formset = SalesOrderDetailFormSet(request.POST, instance=order)
        
        if form.is_valid() and formset.is_valid():
            form.save()
            formset.save()
            
            order.calculate_total()
            order.save()
            
            messages.success(request, 'Sales Order updated successfully.')
            return redirect('sales_order_detail', pk=order.pk)
    else:
        form = SalesOrderForm(instance=order)
        formset = SalesOrderDetailFormSet(instance=order)
    
    return render(request, 'sales/order_form.html', {'form': form, 'formset': formset, 'action': 'Edit', 'order': order})


@login_required
def sales_order_confirm(request, pk):
    if not is_admin(request.user):
        messages.error(request, 'Only admins can confirm sales orders.')
        return redirect('sales_order_list')
    
    order = get_object_or_404(SalesOrder, pk=pk)
    
    if order.status == 'pending':
        with transaction.atomic():
            locked_order = SalesOrder.objects.select_for_update().get(pk=order.pk)
            if locked_order.status != 'pending':
                return redirect('sales_order_detail', pk=locked_order.pk)

            details = list(
                locked_order.salesorderdetail_set.select_related('product').select_for_update()
            )

            insufficient = next(
                (detail.product for detail in details if detail.product.stock_qty < detail.quantity),
                None,
            )
            if insufficient:
                messages.error(request, f'Not enough product in stock for {insufficient.name}')
                return redirect('sales_order_detail', pk=locked_order.pk)

            for detail in details:
                product = detail.product
                product.stock_qty -= detail.quantity
                product.save(update_fields=['stock_qty'])

                StockMovement.objects.create(
                    product=product,
                    quantity=detail.quantity,
                    movement_type='out',
                    reference_order=locked_order.order_number,
                    user=request.user,
                )

            locked_order.status = 'confirmed'
            locked_order.save(update_fields=['status', 'updated_at'])

        messages.success(request, 'Sales Order confirmed and stock updated.')
    
    return redirect('sales_order_detail', pk=order.pk)


@login_required
def sales_order_cancel(request, pk):
    if not is_admin(request.user):
        messages.error(request, 'Only admins can cancel sales orders.')
        return redirect('sales_order_list')
    
    order = get_object_or_404(SalesOrder, pk=pk)
    
    if request.method == 'POST':
        if order.status == 'confirmed':
            # Restore stock for each item
            for detail in order.salesorderdetail_set.all():
                product = detail.product
                product.stock_qty += detail.quantity
                product.save()
                
                # Log stock movement
                StockMovement.objects.create(
                    product=product,
                    quantity=detail.quantity,
                    movement_type='in',
                    reference_order=order.order_number,
                    user=request.user,
                )
        
        order.status = 'cancelled'
        order.save()
        messages.success(request, 'Sales Order cancelled and stock restored.')
        return redirect('sales_order_detail', pk=order.pk)
    
    return render(request, 'sales/order_confirm_cancel.html', {'order': order})


@login_required
def get_product_price(request, product_id):
    try:
        product = Product.objects.get(pk=product_id)
        return JsonResponse({'price': str(product.selling_price)})
    except Product.DoesNotExist:
        return JsonResponse({'error': 'Product not found'}, status=404)
