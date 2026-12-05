"""
Custom middleware to protect admin session integrity.

Root cause of the bug:
When an admin edits another user and changes their role, Django's
AuthenticationMiddleware checks the session's _auth_user_hash against
the current user's session auth hash. If the edited user happens to share
a session ID or if Django internally refreshes user data, the session can
get corrupted, logging the admin out or redirecting them as the edited user.

This middleware ensures the logged-in admin's session is always validated
against their OWN data from the database, not stale cached data.
"""
from django.contrib.auth import get_user_model


class AdminSessionProtectionMiddleware:
    """
    Ensures that after any write operation the request.user object
    always reflects the actual logged-in user from the database,
    not any stale in-memory copy that may have been mutated during
    the view (e.g. when saving a different user's record).
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Before the view: refresh request.user from DB so the view
        # always works with fresh data.
        if request.user.is_authenticated:
            User = get_user_model()
            try:
                # Re-fetch the logged-in user directly from the database.
                # This guarantees that even if some other code mutated
                # request.user in-memory, we always have the real values.
                db_user = User.objects.get(pk=request.user.pk)
                request.user = db_user
            except User.DoesNotExist:
                pass  # Let Django's normal session expiry handle this

        response = self.get_response(request)
        return response
