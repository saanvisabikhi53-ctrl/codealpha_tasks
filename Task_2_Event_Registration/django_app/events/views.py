
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from .models import Event, Registration
from django.contrib import messages
from django.db.models import Count
from django.http import JsonResponse
from django.views.decorators.http import require_GET


def home(request):
    events = Event.objects.filter(
        is_active=True
    ).order_by('date')

    return render(request, 'events/home.html', {
        'events': events
    })


def event_detail(request, event_id):
    event = get_object_or_404(
        Event,
        id=event_id,
        is_active=True
    )

    return render(request, 'events/event_detail.html', {
        'event': event
    })

@login_required
@require_POST

@login_required
@require_POST
def register_event(request, event_id):
    event = get_object_or_404(
        Event,
        id=event_id,
        is_active=True
    )

    if Registration.objects.filter(
        user=request.user,
        event=event
    ).exists():
        messages.warning(
            request,
            "You are already registered for this event."
        )
        return redirect('event_detail', event_id=event.id)

    if event.registrations.count() >= event.capacity:
        messages.error(
            request,
            "Sorry! This event is fully booked."
        )
        return redirect('event_detail', event_id=event.id)

    full_name = request.POST.get('full_name', '').strip()
    email = request.POST.get('email', '').strip()
    phone_number = request.POST.get('phone_number', '').strip()

    if not full_name or not email or not phone_number:
        messages.error(request, "Please fill in all registration fields.")
        return redirect('event_detail', event_id=event.id)

    if not phone_number.isdigit() or len(phone_number) != 10:
        messages.error(request, "Please enter a valid 10-digit phone number.")
        return redirect('event_detail', event_id=event.id)

    Registration.objects.create(
        user=request.user,
        event=event,
        full_name=full_name,
        email=email,
        phone_number=phone_number
    )

    messages.success(
        request,
        "Registration successful! You are now registered for this event."
    )

    return redirect('event_detail', event_id=event.id)



def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()

    return render(request, 'events/signup.html', {
        'form': form
    })


def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():
            login(request, form.get_user())
            return redirect('home')
    else:
        form = AuthenticationForm()

    return render(request, 'events/login.html', {
        'form': form
    })


@require_POST
def user_logout(request):
    logout(request)
    return redirect('home')

@login_required
def my_registrations(request):
    registrations = Registration.objects.filter(
        user=request.user
    ).select_related('event').order_by('-registered_at')

    return render(request, 'events/my_registrations.html', {
        'registrations': registrations
    })
@login_required
@require_POST
def cancel_registration(request, registration_id):
    registration = get_object_or_404(
        Registration,
        id=registration_id,
        user=request.user
    )

    registration.delete()

    messages.success(
        request,
        "Your event registration has been cancelled successfully."
    )

    return redirect('my_registrations')
@require_GET
def events_api(request):
    events = Event.objects.filter(is_active=True).order_by('date')

    data = []

    for event in events:
        data.append({
            'id': event.id,
            'name': event.name,
            'description': event.description,
            'date': event.date.strftime('%d %B %Y, %I:%M %p'),
            'venue': event.venue,
            'capacity': event.capacity,
            'available_seats': event.capacity - event.registrations.count()
        })
    

    return JsonResponse({
        'status': 'success',
        'total_events': len(data),
        'events': data
    })
@require_GET
def event_detail_api(request, event_id):
    event = get_object_or_404(
        Event,
        id=event_id,
        is_active=True
    )

    data = {
        'id': event.id,
        'name': event.name,
        'description': event.description,
        'date': event.date.strftime('%d %B %Y, %I:%M %p'),
        'venue': event.venue,
        'capacity': event.capacity,
        'available_seats': event.capacity - event.registrations.count()
    }

    return JsonResponse({
        'status': 'success',
        'event': data
    })
@require_POST
@login_required
def register_event_api(request, event_id):
    event = get_object_or_404(
        Event,
        id=event_id,
        is_active=True
    )

    if Registration.objects.filter(
        user=request.user,
        event=event
    ).exists():
        return JsonResponse({
            'status': 'error',
            'message': 'You are already registered for this event.'
        }, status=400)

    if event.registrations.count() >= event.capacity:
        return JsonResponse({
            'status': 'error',
            'message': 'This event is fully booked.'
        }, status=400)

    full_name = request.POST.get('full_name', '').strip()
    email = request.POST.get('email', '').strip()
    phone_number = request.POST.get('phone_number', '').strip()

    if not full_name or not email or not phone_number:
        return JsonResponse({
            'status': 'error',
            'message': 'Please fill in all registration fields.'
        }, status=400)

    if not phone_number.isdigit() or len(phone_number) != 10:
        return JsonResponse({
            'status': 'error',
            'message': 'Please enter a valid 10-digit phone number.'
        }, status=400)

    Registration.objects.create(
        user=request.user,
        event=event,
        full_name=full_name,
        email=email,
        phone_number=phone_number
    )

    return JsonResponse({
        'status': 'success',
        'message': 'Registration successful!'
    }, status=201)

