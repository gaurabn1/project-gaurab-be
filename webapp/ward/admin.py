from django.contrib import admin
from ward.models import Ward


@admin.register(Ward)
class AdminWard(admin.ModelAdmin):
    list_display = ("name", "ward_number", "user")
