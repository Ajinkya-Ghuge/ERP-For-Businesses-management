from django.urls import path
from . import views

urlpatterns = [
    path('movements/', views.stock_movements_list, name='stock_movements_list'),
]
