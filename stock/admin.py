from django.contrib import admin
from .models import StockMovement


@admin.register(StockMovement)
class StockMovementAdmin(admin.ModelAdmin):
    list_display = ('product', 'quantity', 'movement_type', 'reference_order', 'user', 'timestamp')
    list_filter = ('movement_type', 'timestamp', 'product')
    search_fields = ('product__sku', 'product__name', 'reference_order', 'user__username')
    readonly_fields = ('timestamp', 'product', 'quantity', 'movement_type', 'reference_order', 'user')
    
    def has_add_permission(self, request):
        # Stock movements should only be created programmatically
        return False
    
    def has_delete_permission(self, request, obj=None):
        # Prevent deletion of stock movement records (audit trail)
        return False
