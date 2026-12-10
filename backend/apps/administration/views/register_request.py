from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from rest_framework.exceptions import NotFound

from apps.administration.serializers.register_request import RegisterRequestCreateRequest, RegisterRequestSerializer
from apps.administration.models.register_request import RegisterRequest
from config.throttles import RegisterThrottle, RegisterStatusThrottle

class RegisterRequestView(APIView):
    permission_classes=[]
    throttle_classes=[RegisterThrottle]

    def post(self, request):
        data = request.data
        
        if hasattr(data, "get") and data.get("website"):
            return Response({"detail":"Request recieved."}, status=201)

        serializer = RegisterRequestCreateRequest(data=data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"detail":"Request recieved."}, status=201)
    
class RegisterStatusView(APIView):
    permission_classes=[]
    throttle_classes=[RegisterStatusThrottle]
        
    def get(self, request, username):
        req = (
            RegisterRequest.objects.filter(username=username.lower())
            .order_by("-created")
            .first()
        )
        if req is None:
            raise NotFound("No request found for this username.")
        data = {
            "username": req.username,
            "status": req.status,
            "created": req.created
        }
        return Response(data)
