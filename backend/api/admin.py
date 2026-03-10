from django.contrib import admin

from .models import Event, Profile, Registration, Role


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "role")
    search_fields = ("user__username", "user__email", "role__name")
    list_filter = ("role",)


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "start_datetime", "location", "capacity", "category")
    list_filter = ("category", "start_datetime")
    search_fields = ("title", "location")


@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ("user", "event", "created_at")
    list_filter = ("event",)
    search_fields = ("user__username", "user__email", "event__title")

