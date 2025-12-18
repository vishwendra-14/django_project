from django.contrib import admin
from contactdetail.models import ContactForm

# Register your models here.
class ContactAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "message")
    # search_fields = ("name", "email", "message", "subject")

admin.site.register(ContactForm, ContactAdmin)