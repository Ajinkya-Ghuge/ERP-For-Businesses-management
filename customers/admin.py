from django.contrib import admin
from .models import Customer


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('customer_code', 'name', 'email', 'phone', 'opening_balance')
    list_filter = ('created_at',)
    search_fields = ('customer_code', 'name', 'email')
    readonly_fields = ('created_at', 'updated_at')
