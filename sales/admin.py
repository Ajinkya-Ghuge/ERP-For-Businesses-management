from django.contrib import admin
from .models import SalesOrder, SalesOrderDetail


class SalesOrderDetailInline(admin.TabularInline):
    model = SalesOrderDetail
    extra = 0


@admin.register(SalesOrder)
class SalesOrderAdmin(admin.ModelAdmin):
    list_display = ('order_number', 'customer', 'order_date', 'status', 'total_amount')
    list_filter = ('status', 'order_date')
    search_fields = ('order_number', 'customer__name')
    readonly_fields = ('order_number', 'status', 'created_at', 'updated_at')
    inlines = [SalesOrderDetailInline]


@admin.register(SalesOrderDetail)
class SalesOrderDetailAdmin(admin.ModelAdmin):
    list_display = ('sales_order', 'product', 'quantity', 'price', 'total')
    search_fields = ('sales_order__order_number', 'product__sku')
