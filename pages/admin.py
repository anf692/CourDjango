from django.contrib import admin
from .models import Contact
# Register your models here.


class ContactAdmin(admin.ModelAdmin):
    list_display = ('nom', 'email', 'message', 'created_at', 'est_traiter')
    list_filter = ('est_traiter', 'created_at')
    search_fields = ('nom', 'email', 'message')
admin.site.register(Contact, ContactAdmin)

