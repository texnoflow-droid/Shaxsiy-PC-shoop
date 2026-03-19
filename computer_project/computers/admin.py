from django.contrib import admin
from .models import Computer

@admin.register(Computer)
class ComputerAdmin(admin.ModelAdmin):
    list_display = ('name', 'brand', 'price', 'processor', 'ram', 'storage', 'created_at')
    list_filter = ('brand', 'created_at', 'ram')
    search_fields = ('name', 'brand', 'processor', 'description')
    list_editable = ('price', 'ram', 'storage')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-created_at',)
    
    fieldsets = (
        ('Asosiy ma\'lumotlar', {
            'fields': ('name', 'brand', 'price')
        }),
        ('Texnik xususiyatlar', {
            'fields': ('processor', 'ram', 'storage', 'gpu')
        }),
        ('Qo\'shimcha ma\'lumotlar', {
            'fields': ('description',),
            'classes': ('collapse',)
        }),
        ('Vaqt ma\'lumotlari', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related()
