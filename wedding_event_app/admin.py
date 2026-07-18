from django.contrib import admin
from .models import Guest

# Register your models here.
class GuestAdmin(admin.ModelAdmin):
  list_display = ("first_name", "last_name", "email", "is_attending", "number_of_guests", "created_at",)

admin.site.register(Guest, GuestAdmin)