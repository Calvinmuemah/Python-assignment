from django.contrib import admin
from .models import HostOrganization, AttachmentApplication


@admin.register(HostOrganization)
class HostOrganizationAdmin(admin.ModelAdmin):
    list_display = ('organization_name', 'location', 'contact_email', 'industry')
    search_fields = ('organization_name', 'location', 'industry')
    list_filter = ('industry', 'location')


@admin.register(AttachmentApplication)
class AttachmentApplicationAdmin(admin.ModelAdmin):
    list_display = (
        'student_name',
        'admission_number',
        'course',
        'host_organization',
        'start_date',
        'status',
    )
    list_filter = ('status', 'host_organization', 'course')
    search_fields = ('student_name', 'admission_number', 'course')
    list_editable = ('status',)
