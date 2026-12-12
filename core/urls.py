from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('login/', views.user_login, name='login'),
    path('register/', views.user_register, name='register'),
    path('logout/', views.user_logout, name='logout'),
    path('account/settings/', views.account_settings, name='account_settings'),
    path('export-sales/', views.export_sales_report, name='export_sales'),
]
