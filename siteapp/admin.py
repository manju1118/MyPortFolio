from django.contrib import admin
from .models import Project, Service, ContactMessage





@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("title",)}

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')  # Example


admin.site.register(ContactMessage)
