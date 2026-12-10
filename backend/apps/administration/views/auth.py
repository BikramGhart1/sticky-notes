from django.contrib.auth import authenticate, login, logout
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import ensure_csrf_cookie
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import AuthenticationFailed, Throttled

from config.throttles import LoginThrottle
from apps.administration.services import lockout

def user_data(user):
    return {"id": user.id, "username": user.username}

@method_decorator(ensure_csrf_cookie, name="dispatch")
class SessionView(APIView):
    permission_classes = []

    def get(self, request):
        if request.user.is_authenticated:
            return Response({"user":user_data(request.user)})
        return Response({"user":None})

class LoginView(APIView):
    permission_classes = []
    throttle_classes = [LoginThrottle]

    def post(self, request):
        username = str(request.data.get("username", "")).strip().lower()
        password = str(request.data.get("password", ""))

        wait = lockout.retry_after(username)
        if wait:
            raise Throttled(wait=wait)

        user = authenticate(request, username=username, password=password)
        if user is None:
            lockout.register_failure(username)
            raise AuthenticationFailed("Wrong username or password.")

        lockout.clear_failures(username)
        login(request, user)
        return Response(user_data(user))
    
class LogoutView(APIView):
    permission_classes = []

    def post(self, request):
        logout(request)
        return Response({"detail": "Logged out."})