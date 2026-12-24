
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('event/<int:event_id>/', views.event_detail, name='event_detail'),
    
    path('event/<int:event_id>/register/', views.register_event, name='register_event'),

    path('signup/', views.signup, name='signup'),

    path('login/', views.user_login, name='login'),

    path('logout/', views.user_logout, name='logout'),

    path('my-registrations/', views.my_registrations, name='my_registrations'),

    path(
    'registration/<int:registration_id>/cancel/',
    views.cancel_registration,
    name='cancel_registration'
),

    path('api/events/', views.events_api, name='events_api'),

    path(
    'api/events/<int:event_id>/',
    views.event_detail_api,
    name='event_detail_api'
),

    path(
    'api/events/<int:event_id>/register/',
    views.register_event_api,
    name='register_event_api'
),
]
