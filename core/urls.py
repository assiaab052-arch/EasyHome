from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('properties/', views.property_list, name='property_list'),
    path('properties/<int:pk>/', views.property_detail, name='property_detail'),
    path('properties/<int:pk>/book/', views.book_property, name='book_property'),
    path('properties/<int:pk>/favorite/', views.toggle_favorite, name='toggle_favorite'),
    
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('profile/', views.profile, name='profile'),
    
    path('dashboard/', views.dashboard_router, name='dashboard'),
    path('tenant/dashboard/', views.tenant_dashboard, name='tenant_dashboard'),
    path('owner/dashboard/', views.owner_dashboard, name='owner_dashboard'),
    
    path('owner/property/add/', views.add_property, name='add_property'),
    path('owner/property/<int:pk>/edit/', views.edit_property, name='edit_property'),
    path('owner/property/<int:pk>/delete/', views.delete_property, name='delete_property'),
    path('owner/booking/<int:pk>/<str:status>/', views.update_booking_status, name='update_booking_status'),
    
    path('messages/', views.inbox, name='inbox'),
    path('messages/send/', views.send_message, name='send_message'),
    
    path('notifications/', views.notifications_list, name='notifications'),
    path('notifications/<int:pk>/read/', views.mark_notification_read, name='mark_notification_read'),
]
