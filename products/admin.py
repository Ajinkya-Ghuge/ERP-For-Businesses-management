from django.contrib import admin
from .models import Product
from stock.models import StockMovement
from django.contrib.auth.models import User


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('sku', 'name', 'category', 'cost_price', 'selling_price', 'stock_qty')
    list_filter = ('category', 'created_at')
    search_fields = ('sku', 'name')
    readonly_fields = ('created_at', 'updated_at')
    
    def save_model(self, request, obj, form, change):
        # If this is an existing product being modified, check for stock changes
        if change and 'stock_qty' in form.changed_data:
            try:
                original_product = Product.objects.get(pk=obj.pk)
                original_qty = original_product.stock_qty
                new_qty = obj.stock_qty
                qty_difference = new_qty - original_qty
                
                # Determine movement type based on whether stock increased or decreased
                if qty_difference != 0:
                    movement_type = 'in' if qty_difference > 0 else 'out'
                    
                    # Log the stock movement
                    StockMovement.objects.create(
                        product=obj,
                        quantity=abs(qty_difference),
                        movement_type=movement_type,
                        reference_order=f"Manual Adjustment by Admin",
                        user=request.user,
                    )
            except Product.DoesNotExist:
                pass
        
        super().save_model(request, obj, form, change)
