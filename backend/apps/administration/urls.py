from django.urls import path
from apps.administration.views.register_request import RegisterRequestView, RegisterStatusView

urlpatterns = [
    path("register-request/", RegisterRequestView.as_view(), name='register_request'),
    path("register-request/status/<str:username>/", RegisterStatusView.as_view(), name='register_status'),
]

