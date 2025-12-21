from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from core.models import UserRole
from .models import Product
from .forms import ProductForm


def is_admin(user):
    try:
        return user.userrole.role == 'admin'
    except UserRole.DoesNotExist:
        return False


@login_required
def product_list(request):
    search_query = request.GET.get('search', '')
    category = request.GET.get('category', '')
    
    products = Product.objects.all()
    
    if search_query:
        products = products.filter(Q(sku__icontains=search_query) | Q(name__icontains=search_query))
    
    if category:
        products = products.filter(category=category)
    
    categories = Product.objects.values_list('category', flat=True).distinct()
    
    context = {
        'products': products,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category,
        'is_admin': is_admin(request.user),
    }
    return render(request, 'products/product_list.html', context)


@login_required
def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    context = {'product': product}
    return render(request, 'products/product_detail.html', context)


@login_required
def product_create(request):
    if not is_admin(request.user):
        messages.error(request, 'Only admins can create products.')
        return redirect('product_list')
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product created successfully.')
            return redirect('product_list')
    else:
        form = ProductForm()
    
    return render(request, 'products/product_form.html', {'form': form, 'action': 'Create'})


@login_required
def product_update(request, pk):
    if not is_admin(request.user):
        messages.error(request, 'Only admins can edit products.')
        return redirect('product_list')
    
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product updated successfully.')
            return redirect('product_detail', pk=product.pk)
    else:
        form = ProductForm(instance=product)
    
    return render(request, 'products/product_form.html', {'form': form, 'action': 'Edit', 'product': product})


@login_required
def product_delete(request, pk):
    if not is_admin(request.user):
        messages.error(request, 'Only admins can delete products.')
        return redirect('product_list')
    
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product deleted successfully.')
        return redirect('product_list')
    
    return render(request, 'products/product_confirm_delete.html', {'product': product})
