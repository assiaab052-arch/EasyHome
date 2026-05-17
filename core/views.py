from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Property, Booking, Favorite, Review, PropertyImage, Message, Notification
from .forms import UserRegisterForm, UserUpdateForm, PropertyForm, BookingForm, ReviewForm, MessageForm

def home(request):
    recent_properties = Property.objects.all().order_by('-created_at')[:6]
    return render(request, 'home.html', {'properties': recent_properties})

def property_list(request):
    properties = Property.objects.all()
    
    # Search filters
    city = request.GET.get('city')
    prop_type = request.GET.get('type')
    max_price = request.GET.get('max_price')
    
    if city:
        properties = properties.filter(city__icontains=city)
    if prop_type:
        properties = properties.filter(property_type=prop_type)
    if max_price:
        properties = properties.filter(price_per_night__lte=max_price)
        
    return render(request, 'property/list.html', {'properties': properties})

def property_detail(request, pk):
    property = get_object_or_404(Property, pk=pk)
    booking_form = BookingForm()
    review_form = ReviewForm()
    
    is_favorite = False
    if request.user.is_authenticated:
        is_favorite = Favorite.objects.filter(user=request.user, property=property).exists()
        
    return render(request, 'property/detail.html', {
        'property': property,
        'booking_form': booking_form,
        'review_form': review_form,
        'is_favorite': is_favorite
    })

@login_required
def book_property(request, pk):
    property = get_object_or_404(Property, pk=pk)
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.property = property
            booking.tenant = request.user
            
            # Simple price calculation
            delta = booking.check_out_date - booking.check_in_date
            days = delta.days if delta.days > 0 else 1
            booking.total_price = property.price_per_night * days
            
            booking.save()
            messages.success(request, 'Votre demande de réservation a été envoyée.')
            return redirect('core:tenant_dashboard')
    return redirect('core:property_detail', pk=pk)

@login_required
def toggle_favorite(request, pk):
    property = get_object_or_404(Property, pk=pk)
    favorite, created = Favorite.objects.get_or_create(user=request.user, property=property)
    if not created:
        favorite.delete()
        messages.success(request, 'Logement retiré des favoris.')
    else:
        messages.success(request, 'Logement ajouté aux favoris.')
    return redirect(request.META.get('HTTP_REFERER', 'core:property_detail', pk=pk))

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Inscription réussie ! Bienvenue sur EasyHome.')
            return redirect('core:home')
    else:
        form = UserRegisterForm()
    return render(request, 'auth/register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('core:dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'auth/login.html', {'form': form})

def user_logout(request):
    logout(request)
    return redirect('core:home')

@login_required
def profile(request):
    if request.method == 'POST':
        form = UserUpdateForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profil mis à jour avec succès.')
            return redirect('core:profile')
    else:
        form = UserUpdateForm(instance=request.user)
    return render(request, 'auth/profile.html', {'form': form})

@login_required
def dashboard_router(request):
    if request.user.is_owner():
        return redirect('core:owner_dashboard')
    elif request.user.is_admin():
        return redirect('/admin/')
    return redirect('core:tenant_dashboard')

@login_required
def tenant_dashboard(request):
    bookings = Booking.objects.filter(tenant=request.user).order_by('-created_at')
    favorites = Favorite.objects.filter(user=request.user)
    return render(request, 'dashboard/tenant.html', {'bookings': bookings, 'favorites': favorites})

@login_required
def owner_dashboard(request):
    properties = Property.objects.filter(owner=request.user)
    bookings = Booking.objects.filter(property__owner=request.user).order_by('-created_at')
    return render(request, 'dashboard/owner.html', {'properties': properties, 'bookings': bookings})

@login_required
def add_property(request):
    if not request.user.is_owner():
        messages.error(request, 'Accès refusé.')
        return redirect('core:home')
        
    if request.method == 'POST':
        form = PropertyForm(request.POST)
        if form.is_valid():
            property = form.save(commit=False)
            property.owner = request.user
            property.save()
            
            # Handle images
            images = request.FILES.getlist('images')
            for img in images:
                PropertyImage.objects.create(property=property, image=img)
                
            messages.success(request, 'Logement ajouté avec succès.')
            return redirect('core:owner_dashboard')
    else:
        form = PropertyForm()
    return render(request, 'property/add.html', {'form': form})

@login_required
def edit_property(request, pk):
    property = get_object_or_404(Property, pk=pk, owner=request.user)
    if request.method == 'POST':
        form = PropertyForm(request.POST, instance=property)
        if form.is_valid():
            form.save()
            messages.success(request, 'Logement mis à jour.')
            return redirect('core:owner_dashboard')
    else:
        form = PropertyForm(instance=property)
    return render(request, 'property/edit.html', {'form': form})

@login_required
def delete_property(request, pk):
    property = get_object_or_404(Property, pk=pk, owner=request.user)
    if request.method == 'POST':
        property.delete()
        messages.success(request, 'Logement supprimé.')
        return redirect('core:owner_dashboard')
    return render(request, 'property/delete_confirm.html', {'property': property})

@login_required
def update_booking_status(request, pk, status):
    booking = get_object_or_404(Booking, pk=pk, property__owner=request.user)
    if status in ['ACCEPTED', 'REJECTED']:
        booking.status = status
        booking.save()
        
        # Create a notification for the tenant
        status_fr = "acceptée" if status == 'ACCEPTED' else "refusée"
        Notification.objects.create(
            user=booking.tenant,
            content=f"Votre réservation pour {booking.property.title} a été {status_fr}."
        )
        
        messages.success(request, f'Réservation {status_fr}.')
    return redirect('core:owner_dashboard')

@login_required
def inbox(request):
    received_messages = Message.objects.filter(receiver=request.user).order_by('-created_at')
    sent_messages = Message.objects.filter(sender=request.user).order_by('-created_at')
    return render(request, 'messages/inbox.html', {
        'received_messages': received_messages,
        'sent_messages': sent_messages
    })

@login_required
def send_message(request):
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.sender = request.user
            message.save()
            messages.success(request, 'Message envoyé avec succès.')
            return redirect('core:inbox')
    else:
        # Pre-fill receiver if passed in GET
        receiver_id = request.GET.get('to')
        initial = {}
        if receiver_id:
            initial['receiver'] = receiver_id
        form = MessageForm(initial=initial)
    return render(request, 'messages/send.html', {'form': form})

@login_required
def notifications_list(request):
    notifications = Notification.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'notifications/list.html', {'notifications': notifications})

@login_required
def mark_notification_read(request, pk):
    notification = get_object_or_404(Notification, pk=pk, user=request.user)
    notification.is_read = True
    notification.save()
    return redirect('core:notifications')
