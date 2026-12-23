from django.contrib import admin
from .models import ContactMessage


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("full_name", "subject", "project_type", "is_read", "created_at")
    list_filter = ("is_read", "project_type")
    search_fields = ("full_name", "email", "subject")
    readonly_fields = ("full_name", "email", "subject", "project_type", "message", "created_at")

    def has_add_permission(self, request):
        return False