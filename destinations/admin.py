from django.contrib import admin
from django.utils.html import format_html
from .models import Region, DestinationType, Destination


@admin.register(Region)
class RegionAdmin(admin.ModelAdmin):
    list_display  = ('name', 'description')
    search_fields = ('name',)


@admin.register(DestinationType)
class DestinationTypeAdmin(admin.ModelAdmin):
    list_display  = ('name',)
    search_fields = ('name',)


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display    = ('name', 'region', 'destination_type', 'is_featured', 'image_preview', 'created_at')
    list_filter     = ('region', 'destination_type', 'is_featured')
    search_fields   = ('name', 'short_description')
    list_editable   = ('is_featured',)
    readonly_fields = ('image_preview', 'created_at')

    fieldsets = (
        ('Basic Info', {
            'fields': ('name', 'region', 'destination_type', 'is_featured')
        }),
        ('Description', {
            'fields': ('short_description', 'full_description', 'highlights')
        }),
        ('Travel Info', {
            'fields': ('best_time_to_visit', 'travel_tips')
        }),
        ('Location & Media', {
            'fields': ('image', 'image_preview', 'latitude', 'longitude')
        }),
        ('Metadata', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:60px; border-radius:6px;" />', obj.image.url)
        return '—'
    image_preview.short_description = 'Preview'
