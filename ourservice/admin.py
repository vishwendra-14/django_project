from django.contrib import admin
from .models import Service, Guard, About, Contact

class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'read_more_link')

class GuardAdmin(admin.ModelAdmin):
    list_display = ('name', 'position', 'experience_years')

class AboutAdmin(admin.ModelAdmin):
    list_display = ('title', 'read_link')

class ContactAdmin(admin.ModelAdmin):
    list_display = ('fullname', 'email', 'phone', 'message', 'created_at')

admin.site.register(Service, ServiceAdmin)
admin.site.register(Guard, GuardAdmin)
admin.site.register(About, AboutAdmin)
admin.site.register(Contact, ContactAdmin)
