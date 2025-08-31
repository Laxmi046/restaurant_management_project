from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User
from .models import Menu

class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ('username', 'email', 'role', 'is_staff', 'is_active')
    list_filter = ('role', 'is_staff', 'is_active')
    fieldsets = (
        (None, {'fields': ('username', 'email', 'password', 'role')}),
        ('Permissions', {'fields': ('is_staff', 'is_active', 'groups', 'user_permissions')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2', 'role', 'is_staff', 'is_active')}
        ),
    )
    search_fields = ('username', 'email')
    ordering = ('username',)
    @admin.register(Menu)
    class MenuAdmin(admin.ModelAdmin):
       list_display = ('name', 'price')
       search_fields = ('name',)

admin.site.register(User, CustomUserAdmin)


# Register your models here.
