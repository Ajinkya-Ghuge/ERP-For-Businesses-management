from django.db import models
from django.core.validators import MinValueValidator, RegexValidator

class Customer(models.Model):
    customer_code = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=255)
    phone = models.CharField(
        max_length=11,
        blank=True,
        null=True,
        validators=[
            RegexValidator(
                regex=r'^(012|011|010)\d{8}$',
                message='Phone must start with 012, 011, or 010 and have exactly 11 digits',
                code='invalid_phone'
            )
        ]
    )
    address = models.TextField(blank=True)
    email = models.EmailField(blank=True, null=True)
    opening_balance = models.DecimalField(max_digits=12, decimal_places=2, default=0, validators=[MinValueValidator(0)])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Customers"

    def __str__(self):
        return f"{self.customer_code} - {self.name}"
