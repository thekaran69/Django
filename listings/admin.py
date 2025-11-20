from django.contrib import admin
from .models import Listing, ListingImage


class ListingImageInline(admin.TabularInline):
    model = ListingImage
    extra = 1


@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    list_display = ('title', 'city', 'price', 'listing_type', 'category', 'bedrooms', 'bathrooms', 'created_at')
    list_filter = ('city', 'listing_type', 'category')
    search_fields = ('title', 'description', 'city', 'address')
    inlines = [ListingImageInline]
