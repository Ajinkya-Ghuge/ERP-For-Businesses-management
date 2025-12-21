from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Customer
from .forms import CustomerForm
from core.models import UserRole


def is_admin(user):
    try:
        return user.userrole.role == 'admin'
    except UserRole.DoesNotExist:
        return False

@login_required
def customer_list(request):
    search_query = request.GET.get('search', '')
    
    customers = Customer.objects.all()
    
    if search_query:
        customers = customers.filter(Q(customer_code__icontains=search_query) | Q(name__icontains=search_query))
    
    context = {
        'customers': customers,
        'search_query': search_query,
        'is_admin': is_admin(request.user),
    }
    return render(request, 'customers/customer_list.html', context)


@login_required
def customer_detail(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    context = {'customer': customer, 'is_admin': is_admin(request.user)}
    return render(request, 'customers/customer_detail.html', context)


@login_required
def customer_create(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Customer created successfully.')
            return redirect('customer_list')
    else:
        form = CustomerForm()
    
    return render(request, 'customers/customer_form.html', {'form': form, 'action': 'Create'})


@login_required
def customer_update(request, pk):
    if not is_admin(request.user):
        messages.error(request, 'Only admins can edit customers.')
        return redirect('customer_list')
    
    customer = get_object_or_404(Customer, pk=pk)
    
    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            messages.success(request, 'Customer updated successfully.')
            return redirect('customer_detail', pk=customer.pk)
    else:
        form = CustomerForm(instance=customer)
    
    return render(request, 'customers/customer_form.html', {'form': form, 'action': 'Edit', 'customer': customer})


@login_required
def customer_delete(request, pk):
    if not is_admin(request.user):
        messages.error(request, 'Only admins can delete customers.')
        return redirect('customer_list')
    
    customer = get_object_or_404(Customer, pk=pk)
    
    if request.method == 'POST':
        customer.delete()
        messages.success(request, 'Customer deleted successfully.')
        return redirect('customer_list')
    
    return render(request, 'customers/customer_confirm_delete.html', {'customer': customer})
