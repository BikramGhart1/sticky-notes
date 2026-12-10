from django.urls import path
from apps.administration.views.register_request import RegisterRequestView, RegisterStatusView
from apps.administration.views.auth import SessionView, LoginView, LogoutView

urlpatterns = [
    path("register-request/", RegisterRequestView.as_view(), name='register_request'),
    path("register-request/status/<str:username>/", RegisterStatusView.as_view(), name='register_status'),
    path("session/", SessionView.as_view(), name="session"),
    path("login/", LoginView.as_view(), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
]

