from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from customers.models import Customer
from products.models import Product
from decimal import Decimal

class SalesOrder(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    ]

    order_number = models.CharField(max_length=50, unique=True)
    customer = models.ForeignKey(Customer, on_delete=models.PROTECT)
    order_date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Sales Orders"

    def __str__(self):
        return f"{self.order_number}"

    def calculate_total(self):
        total = sum(item.total for item in self.salesorderdetail_set.all())
        self.total_amount = total
        return total

    def save(self, *args, **kwargs):
        if not self.order_number:
            from django.utils import timezone
            import uuid
            self.order_number = f"SO-{timezone.now().strftime('%Y%m%d')}-{uuid.uuid4().hex[:6].upper()}"
        super().save(*args, **kwargs)


class SalesOrderDetail(models.Model):
    sales_order = models.ForeignKey(SalesOrder, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.IntegerField(validators=[MinValueValidator(1)])
    price = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0)])
    total = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    class Meta:
        verbose_name_plural = "Sales Order Details"

    def __str__(self):
        return f"{self.sales_order.order_number} - {self.product.sku}"

    def save(self, *args, **kwargs):
        self.total = Decimal(str(self.quantity)) * self.price
        super().save(*args, **kwargs)

