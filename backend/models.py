from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
from django.http import JsonResponse


# Event category model
class EventCategory(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name

# Event model
class Event(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    category = models.ForeignKey(EventCategory, on_delete=models.CASCADE)  # ForeignKey is fine
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    max_participants = models.PositiveIntegerField()
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.title

    @property
    def is_full(self):
        # Count registrations correctly
        return self.registrations.count() >= self.max_participants

    @property
    def popularity(self):
        # Returns percentage of seats filled
        if self.max_participants:
            return (self.registrations.count() / self.max_participants) * 100
        return 0

# Event registration model
class Registration(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='registrations')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    registered_at = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ('event', 'user')  # prevent duplicate registration

    def __str__(self):
        return f"{self.user.username} -> {self.event.title}"
    
    
class participants(models.Model):
    # Link participant to Django auth user (nullable for existing records)
    user = models.OneToOneField(User, null=True, blank=True, on_delete=models.CASCADE)
    fullname = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    college = models.CharField(max_length=100)
    # allow null event so participants can be created without selecting one
    event = models.ForeignKey(Event, on_delete=models.CASCADE, null=True, blank=True)
    department = models.CharField(max_length=100, default='General', blank=True, null=True)
    year = models.CharField(max_length=10)
    gender = models.CharField(max_length=10)
    # NOTE: we previously stored plaintext password here. We'll remove it via migration.
    Registratered_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        # fullname exists on this model; use it instead of non-existent `name`
        return f"{self.fullname} - {self.event.title}"
    
    def events_json(request):
        events = Event.objects.all()
        data = []
        for event in events:
            data.append({
                'id': event.id,
                'title': event.title,
                'start': event.start_time.isoformat(),
                'end': event.end_time.isoformat(),
                'category': event.category.name if event.category else '',
                'url': request.build_absolute_uri(reverse('event_detail', args=[event.id]))
            })
        return JsonResponse(data, safe=False)
    
class Gallery(models.Model):
    title = models.CharField(max_length=100, blank=True)
    image = models.ImageField(upload_to='gallery/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title if self.title else f"Image {self.id}"

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name} ({self.email})"
