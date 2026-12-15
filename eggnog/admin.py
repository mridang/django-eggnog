from django.contrib import admin

from eggnog.models import *

class UpdateAdmin(admin.ModelAdmin):
    """
    Administration interface for the package updates.
    """
    list_display = ('package', 'is_updateable', 'installed', 'available')
    ordering = ['-installed']
    list_per_page = 50
    search_fields = ['package']
    readonly_fields = ['package', 'installed', 'available']
    exclude = None
    max_num = 10

    def has_add_permission(self, request, obj):
        """
        Disable adding.
        """
        return False

    def has_delete_permission(self, request, obj=None):
        """
        Disable deleting.
        """
        return False

    def get_actions(self, request, include_hidden):
        """
        Removes all the bulk actions as there are none.
        """
        return []

admin.site.register(Update, UpdateAdmin)
