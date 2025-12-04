from django.contrib import admin

from _user.models import User, UserProfile

admin.site.register(User)


@admin.register(UserProfile)
class AdminUserProfile(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "ward", "user")
