from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Property, PropertyImage, Booking, Favorite, Review, Message, Notification

class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Custom Fields', {'fields': ('role', 'phone_number', 'profile_picture')}),
    )
    list_display = ['username', 'email', 'role', 'is_staff']

class PropertyImageInline(admin.TabularInline):
    model = PropertyImage
    extra = 1

@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ('title', 'owner', 'city', 'price_per_night', 'property_type')
    list_filter = ('property_type', 'city')
    search_fields = ('title', 'city', 'description')
    inlines = [PropertyImageInline]

admin.site.register(User, CustomUserAdmin)
admin.site.register(Booking)
admin.site.register(Favorite)
admin.site.register(Review)
admin.site.register(Message)
admin.site.register(Notification)
