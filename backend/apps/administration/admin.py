from django.contrib import admin, messages

from apps.administration.models.register_request import RegisterRequest
from apps.administration.services.register_approval import review_request

@admin.register(RegisterRequest)
class RegisterRequestAdmin(admin.ModelAdmin):
    list_display = ["username", "message", "status", "created"]
    list_filter = ["status"]
    fields = ["username", "message","status", "created"]
    readonly_fields = fields
    actions = ["approve", "reject"]

    def has_add_permission(self, request):
        return False

    def _review(self, request, queryset, approve):
        done = sum(review_request(r.pk, approve) for r in queryset)
        skipped = len(queryset) - done
        self.message_user(request, f"{done} updated, {skipped} skipped.", messages.INFO)

    @admin.action(description="Approve selected requests")
    def approve(self, request, queryset):
        self._review(request, list(queryset), True)

    @admin.action(description="Reject Selected requests")
    def reject(self, request, queryset):
        self._review(request, list(queryset), False)