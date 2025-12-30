from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import user_passes_test
from django.contrib import messages
from .models import Event, participants
from django.utils import timezone
from .models import Registration
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.db import models
from .forms import EventForm
from django.http import JsonResponse
from django.urls import reverse
from django.contrib.auth import logout
from django.shortcuts import redirect
from .models import Gallery

# -----------------------------
# Home Page
# -----------------------------
def home(request):
    events = Event.objects.all().order_by('-start_time')
    return render(request, 'events/home.html', {'events': events})

# -----------------------------
# Other Pages
# -----------------------------
def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        if name and email and message:
            from .models import ContactMessage
            ContactMessage.objects.create(name=name, email=email, message=message)
            messages.success(request, "Your message has been sent successfully!")
            return redirect('contact')
        else:
            messages.error(request, "Please fill in all fields.")
    return render(request, 'events/contact.html')

def events(request):
    all_events = Event.objects.all().order_by('-start_time')
    images = Gallery.objects.all().order_by('-uploaded_at')
    return render(request, 'events/events.html', {'events': all_events, 'images': images})

def competitions(request):
    competition_events = Event.objects.filter(category__name='Competition').order_by('-start_time')
    return render(request, 'events/competitions.html', {'events': competition_events})

def team(request):
    return render(request, 'events/team.html')

def events_page(request):
    events = Event.objects.all().order_by('start_time')
    return render(request, 'events/events.html', {'events': events})




def event_gallery(request):
    images = Gallery.objects.all().order_by('-uploaded_at')
    return render(request, 'events/gallery.html', {'images': images})


def logout_view(request):
    auth_logout(request)
    messages.success(request, "You have been logged out.")
    return redirect('home')


# -----------------------------
# Calendar and Event CRUD
# -----------------------------
def calendar_view(request):
    # Simple calendar listing: show upcoming events ordered by start_time
    upcoming = Event.objects.filter(end_time__gte=timezone.now()).order_by('start_time')
    return render(request, 'events/calendar.html', {'events': upcoming})


def superuser_required(view_func):
    return user_passes_test(lambda u: u.is_superuser, login_url='login')(view_func)


@superuser_required
def event_create(request):
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            ev = form.save(commit=False)
            # default created_by to current user if available
            if request.user.is_authenticated:
                ev.created_by = request.user
            else:
                ev.created_by = User.objects.filter(is_superuser=True).first()
            ev.save()
            messages.success(request, 'Event created successfully.')
            return redirect('events')
    else:
        form = EventForm()
    return render(request, 'events/event_form.html', {'form': form, 'action': 'Create Event'})


@superuser_required
def event_edit(request, pk):
    ev = get_object_or_404(Event, pk=pk)
    if request.method == 'POST':
        form = EventForm(request.POST, instance=ev)
        if form.is_valid():
            form.save()
            messages.success(request, 'Event updated successfully.')
            return redirect('events')
    else:
        form = EventForm(instance=ev)
    return render(request, 'events/event_form.html', {'form': form, 'action': 'Edit Event'})


@superuser_required
def event_delete(request, pk):
    ev = get_object_or_404(Event, pk=pk)
    if request.method == 'POST':
        ev.delete()
        messages.success(request, 'Event deleted successfully.')
        return redirect('events')
    return render(request, 'events/event_confirm_delete.html', {'event': ev})


def events_json(request):
    qs = Event.objects.all()
    data = []
    for ev in qs:
        data.append({
            'id': ev.id,
            'title': ev.title,
            'start': ev.start_time.isoformat(),
            'end': ev.end_time.isoformat(),
            'category': ev.category.name if ev.category else '',
            'url': request.build_absolute_uri(reverse('event_detail', args=[ev.id]))
        })
    return JsonResponse(data, safe=False)


def event_detail(request, pk):
    ev = get_object_or_404(Event, pk=pk)
    # check if current user is registered for this event
    is_registered = False
    if request.user.is_authenticated:
        is_registered = ev.registrations.filter(user=request.user).exists()
    return render(request, 'events/event_detail.html', {'event': ev, 'is_registered': is_registered})

# Registration view: shows form on GET, creates account + participant on POST
def register_view(request):
    events_list = Event.objects.all().order_by('-start_time')

    if request.method == 'POST':
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        college = request.POST.get('college')
        department = request.POST.get('department')
        event_id = request.POST.get('event')
        year = request.POST.get('year')
        gender = request.POST.get('gender')
        password = request.POST.get('password')

        # Basic validation
        if not email or not password or not fullname:
            messages.error(request, "Please provide a name, email and password.")
            return render(request, 'events/register.html')

        # Use email as username (ensure uniqueness)
        username = email
        if User.objects.filter(username=username).exists():
            messages.error(request, "An account with this email already exists. Please login.")
            return redirect('login')

        # Create Django auth user (password will be hashed)
        user = User.objects.create_user(username=username, password=password, email=email, first_name=fullname)

        # Resolve selected event: template should send event id
        event_obj = None
        if event_id:
            try:
                event_obj = Event.objects.filter(id=int(event_id)).first()
            except (ValueError, TypeError):
                event_obj = None

        # Create participant record and link to the created user
        try:
            p = participants.objects.create(
                user=user,
                fullname=fullname,
                email=email,
                phone=phone or '',
                college=college or '',
                event=event_obj if event_obj else None,
                department=department or '',
                year=year or '',
                gender=gender or '',
                password='',  # don't store plaintext password here
            )
            # If no matching event was found, keep participant.event null-safe handling
        except Exception:
            # If participant creation fails, still keep the user but notify
            messages.warning(request, "Account created but participant info couldn't be saved.")
            return redirect('login')

        messages.success(request, "Registration successful!")
        # Auto-login the newly created user
        auth_login(request, user)
        messages.success(request, "You are now logged in.")
        return redirect('home')

    # GET → show registration page
    return render(request, 'events/register.html', {'events': events_list})


def login_view(request):
    # Render form on GET, authenticate on POST
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            messages.success(request, "Login successful :)")
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password :( ")
    return render(request, 'events/login.html')


# -----------------------------
# Register / Unregister Event
# -----------------------------
@login_required
def register_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)

    registration = event.registrations.filter(user=request.user).first()

    if registration:
        # If already registered → Unregister
        registration.delete()
        messages.success(request, f"You have unregistered from {event.title}.")
    else:
        # Register if not full
        if event.is_full:
            messages.error(request, "Sorry, this event is full!")
        else:
            event.registrations.get_or_create(user=request.user)
            messages.success(request, f"You successfully registered for {event.title}!")

    # After registering/unregistering, go back to the event listing so user sees the change
    return redirect('events')

@login_required
def logout_view(request):
    auth_logout(request)
    messages.success(request, "You have been logged out.")
    return redirect('home')
