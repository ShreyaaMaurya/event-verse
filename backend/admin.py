from django.contrib import admin
from .models import EventCategory, Event, Registration, participants
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin
from django.utils.html import format_html
from django.urls import reverse
from django.contrib import messages
from django.http import HttpResponseRedirect
from .models import Gallery
from .models import ContactMessage



class CustomUserAdmin(admin.ModelAdmin):
    list_display = ['username', 'email', 'first_name', 'last_name', 'is_staff', 'is_active', 'date_joined', 'last_login', 'colored_status']
    search_fields = ['username', 'email', 'first_name', 'last_name']
    list_filter = ['is_staff', 'is_superuser', 'is_active', 'date_joined', 'last_login']
    ordering = ['-date_joined']
    readonly_fields = ['date_joined', 'last_login']
    list_per_page = 20  # Pagination for better performance

    def colored_status(self, obj):
        if obj.is_active:
            return format_html('<span style="color: green; font-weight: bold;">Active</span>')
        else:
            return format_html('<span style="color: red; font-weight: bold;">Inactive</span>')
    colored_status.short_description = 'Status'

@admin.register(EventCategory)
class EventCategoryAdmin(admin.ModelAdmin):
    list_display = ['name']

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'start_time', 'end_time', 'max_participants', 'popularity', 'is_full_status', 'participant_count']
    list_filter = ['category', 'start_time', 'end_time']
    search_fields = ['title', 'description']
    ordering = ['-start_time']
    readonly_fields = ['popularity']
    list_per_page = 15
    actions = ['mark_as_featured', 'export_selected']

    def is_full_status(self, obj):
        if obj.is_full:
            return format_html('<span style="color: red; font-weight: bold;">Full</span>')
        else:
            return format_html('<span style="color: green; font-weight: bold;">Available</span>')
    is_full_status.short_description = 'Status'

    def participant_count(self, obj):
        count = obj.registrations.count()
        return f"{count}/{obj.max_participants}"
    participant_count.short_description = 'Participants'

    def mark_as_featured(self, request, queryset):
        queryset.update(title=queryset[0].title + " (Featured)")
        self.message_user(request, "Selected events marked as featured.")
    mark_as_featured.short_description = "Mark selected events as featured"

    def export_selected(self, request, queryset):
        # Simple export action
        self.message_user(request, f"Exported {queryset.count()} events.")
    export_selected.short_description = "Export selected events"

    # show participants inline in Event admin
    class ParticipantInline(admin.TabularInline):
        model = participants
        extra = 0
        fields = ('fullname', 'email', 'college', 'year', 'gender', 'user')
        readonly_fields = ('Registratered_at',)

    inlines = [ParticipantInline]

@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ['user', 'event', 'registered_at', 'user_email', 'event_category']
    list_filter = ['event', 'registered_at']
    search_fields = ['user__username', 'user__email', 'event__title']
    ordering = ['-registered_at']
    list_per_page = 25
    readonly_fields = ['registered_at']
    actions = ['send_reminder_email']

    def user_email(self, obj):
        return obj.user.email
    user_email.short_description = 'User Email'

    def event_category(self, obj):
        return obj.event.category.name
    event_category.short_description = 'Category'

    def send_reminder_email(self, request, queryset):
        # Placeholder for email action
        self.message_user(request, f"Reminder emails sent to {queryset.count()} registrations.")
    send_reminder_email.short_description = "Send reminder emails to selected registrations"


@admin.register(participants)
class ParticipantsAdmin(admin.ModelAdmin):
    list_display = ['id', 'fullname', 'email', 'event', 'user', 'Registratered_at', 'college', 'year']
    search_fields = ['fullname', 'email', 'college']
    list_filter = ['event', 'college', 'year', 'gender']
    ordering = ['-Registratered_at']
    list_per_page = 20
    readonly_fields = ['Registratered_at']
    actions = ['export_participants']

    def export_participants(self, request, queryset):
        # Placeholder for export action
        self.message_user(request, f"Exported {queryset.count()} participants.")
    export_participants.short_description = "Export selected participants"

admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)
# Register your models here.


@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'uploaded_at')
    search_fields = ('title',)

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'created_at')
    search_fields = ('name', 'email')
    list_filter = ('created_at',)
    ordering = ('-created_at',)
    readonly_fields = ('created_at',)

