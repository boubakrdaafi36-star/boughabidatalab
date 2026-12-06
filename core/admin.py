from django.contrib import admin

from .models import ContactRequest


@admin.register(ContactRequest)
class ContactRequestAdmin(admin.ModelAdmin):
    list_display = ("name", "company", "subject", "email", "phone", "created_at", "handled")
    list_filter = ("handled", "subject", "created_at")
    list_editable = ("handled",)
    search_fields = ("name", "company", "email", "message")
    readonly_fields = ("created_at",)
