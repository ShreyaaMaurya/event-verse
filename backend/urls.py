from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('contact/', views.contact, name='contact'),
    path('events/', views.events, name='events'),
    path('competitions/', views.competitions, name='competitions'),
    path('team/', views.team, name='team'),
    path('register/', views.register_view, name='register'),
    path('calendar/', views.calendar_view, name='calendar'),
    path('events/<int:pk>/', views.event_detail, name='event_detail'),
    path('events/add/', views.event_create, name='event_create'),
    path('events/<int:pk>/edit/', views.event_edit, name='event_edit'),
    path('events/<int:pk>/delete/', views.event_delete, name='event_delete'),
    path('register_event/<int:event_id>/', views.register_event, name='register_event'),
    path('login/', views.login_view, name='login'),
    path('events/', views.events_page, name='events'),
    path('events/json/', views.events_json, name='events_json'),
    path('logout/', views.logout_view, name='logout'),
    path('gallery/', views.event_gallery, name='event_gallery'),

]