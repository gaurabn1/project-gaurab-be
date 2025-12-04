from django.contrib import admin

from .models import PotholeReport
from .models.image import PotholeImage


@admin.register(PotholeReport)
class ReportAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "ward",
        "profile",
    )

    search_fields = ("title",)


admin.site.register(PotholeImage)
