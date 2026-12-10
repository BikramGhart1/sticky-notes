from rest_framework.throttling import SimpleRateThrottle

TRUSTED_PROXIES = {"127.0.0.1","::1"}

def client_ip(request):
    remote = request.META.get("REMOTE_ADDR", "")
    if remote in TRUSTED_PROXIES:
        real = request.META.get("HTTP_CF_CONNECTING_IP")
        if real:
            return real.strip()
    return remote or "unkown"

class IPThrottle(SimpleRateThrottle):
    """Limits per visitor IP. For views anyone can reach."""
    
    def get_cache_key(self, request, view):
        return self.cache_format % {"scope": self.scope, "ident": client_ip(request)}

class UserThrottle(SimpleRateThrottle):
    """Limits per logged-in user. For actions after login."""

    def get_cache_key(self, request, view):
        if not request.user.is_authenticated:
            return None  # not throttled here; the view rejects anonymous users anyway
        return self.cache_format % {"scope": self.scope, "ident": request.user.pk}


class RegisterThrottle(IPThrottle):
    scope = "register"


class LoginThrottle(IPThrottle):
    scope = "login"


class NoteCreateThrottle(UserThrottle):
    scope = "note_create"


class UploadThrottle(UserThrottle):
    scope = "upload"
    
    
class GroupCreateThrottle(UserThrottle):
    scope = "group_create"
    
    
class AnswerCreateThrottle(UserThrottle):
    scope = "answer_create"
         
    
class RegisterStatusThrottle(IPThrottle):
    scope = "register_status"