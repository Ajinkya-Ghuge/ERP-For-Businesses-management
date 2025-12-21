from django import forms
from .models import SalesOrder, SalesOrderDetail
from products.models import Product
from customers.models import Customer


class SalesOrderForm(forms.ModelForm):
    customer = forms.ModelChoiceField(queryset=Customer.objects.all(), widget=forms.Select(attrs={'class': 'form-control'}))

    class Meta:
        model = SalesOrder
        fields = ['customer', 'status']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-control'}),
        }


class SalesOrderDetailForm(forms.ModelForm):
    product = forms.ModelChoiceField(queryset=Product.objects.all(), widget=forms.Select(attrs={'class': 'form-control'}))

    class Meta:
        model = SalesOrderDetail
        fields = ['product', 'quantity', 'price']
        widgets = {
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Quantity', 'min': '1'}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Price', 'step': '0.01'}),
        }


SalesOrderDetailFormSet = forms.inlineformset_factory(
    SalesOrder, SalesOrderDetail, form=SalesOrderDetailForm, extra=3, can_delete=True
)
