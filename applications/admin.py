from django.contrib import admin
from .models import GatepassApplication



# Register your models here.
@admin.register(GatepassApplication)
class GatepassApplicationAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'student',
        'destination',
        'departure_date',
        'return_date',
        'status',
    )

    search_fields = ('student__name', 'destination')

    list_filter = ('status', 'departure_date')
    actions = ['approve_applications', 'reject_applications']

    @admin.action(description='Approve selected applications')
    def approve_applications(self, request, queryset):
        queryset.update(status='Approved')

    @admin.action(description='Reject selected applications')
    def reject_applications(self, request, queryset):
        queryset.update(status='Rejected')
