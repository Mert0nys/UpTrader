from django.contrib import admin
from .models import MenuItem

class MenuItenAdmin(admin.ModelAdmin):
    list_display = ('title', 'url', 'parent', 'menu_name')
    list_filter = ('menu_name',)
    search_fields = ('title',)

admin.site.register(MenuItem, MenuItenAdmin)
