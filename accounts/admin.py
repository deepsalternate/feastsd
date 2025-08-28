from django.contrib import admin
from .models import CustomUser , userprofile
from django.contrib.auth.admin import UserAdmin 

class CustomUserAdmin(UserAdmin):
    list_display=('username','email','first_name','last_name','is_staff','is_superadmin','role')
    ordering = ('-date_joined',)
    filter_horizontal=()
    list_filter=()
    fieldsets = ()


# Register your models here.
admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(userprofile)


