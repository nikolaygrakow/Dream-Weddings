from django.contrib import admin
from django.utils.html import format_html
from weddings.models import Wedding, Review, RealWedding, GalleryImage


@admin.register(Wedding)
class WeddingAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'image_preview']
    search_fields = ['name']
    filter_horizontal = ['services']
    ordering = ['id']

    @admin.display(description='Preview')
    def image_preview(self, obj):
        if obj.image:
            image_src = obj.image.url
        elif obj.image_url:
            image_src = obj.image_url
        else:
            return 'No image'

        return format_html(
            '<img src="{}" width="100" height="60" style="object-fit: cover;">',
            image_src
        )


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['id', 'author', 'rating', 'wedding', 'created_at']
    search_fields = ['author__email', 'wedding__name']
    list_filter = ['rating', 'created_at']
    ordering = ['-created_at']


@admin.register(RealWedding)
class RealWeddingAdmin(admin.ModelAdmin):
    list_display = ['bride_name', 'groom_name', 'wedding_date', 'location', 'created_at']
    list_filter = ['wedding_date', 'created_at']
    search_fields = ['bride_name', 'groom_name', 'location']
    ordering = ['-wedding_date']
    readonly_fields = ['created_at']
    list_per_page = 20
    filter_horizontal = ['services']
    

@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ['id', 'real_wedding', 'uploaded_at']
    list_filter = ['real_wedding', 'uploaded_at']
    search_fields = ['real_wedding__bride_name', 'real_wedding__groom_name']
    ordering = ['-uploaded_at']
    readonly_fields = ['uploaded_at']
    list_per_page = 20
