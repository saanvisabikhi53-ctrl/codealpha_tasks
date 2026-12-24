

from django.contrib import admin
from .models import Event, Registration


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('name', 'date', 'venue', 'capacity', 'is_active')
    list_filter = ('is_active', 'date')
    search_fields = ('name', 'venue')


@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'full_name',
        'email',
        'phone_number',
        'event',
        'registered_at'
    )

    list_filter = ('event', 'registered_at')

    search_fields = (
        'full_name',
        'email',
        'phone_number',
        'event__name',
        'user__username'
    )

    ordering = ('-registered_at',)

