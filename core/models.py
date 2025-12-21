from django.db import models
from django.contrib.auth.models import User, Group

class UserRole(models.Model):
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('sales_user', 'Sales User'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='sales_user')

    def __str__(self):
        return f"{self.user.username} - {self.get_role_display()}"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # Assign to appropriate group
        if self.role == 'admin':
            admin_group, _ = Group.objects.get_or_create(name='Admin')
            self.user.groups.set([admin_group])
        elif self.role == 'sales_user':
            sales_group, _ = Group.objects.get_or_create(name='Sales User')
            self.user.groups.set([sales_group])
