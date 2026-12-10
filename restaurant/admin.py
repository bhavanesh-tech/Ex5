from django.contrib import admin
from .models import ContactMessage, MenuItem, StaffMember


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price_inr", "is_veg")
    list_filter = ("category", "is_veg")
    search_fields = ("name",)


@admin.register(StaffMember)
class StaffMemberAdmin(admin.ModelAdmin):
    list_display = ("name", "designation", "photo_filename")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "created_at")
    readonly_fields = ("created_at",)
