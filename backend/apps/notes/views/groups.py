# views/group.py
from rest_framework.generics import ListCreateAPIView
from rest_framework.generics import RetrieveUpdateDestroyAPIView
from rest_framework.response import Response

from config.throttles import GroupCreateThrottle

from apps.notes.models.groups import Group
from apps.notes.serializers.groups_serializer import GroupSerializer

class GroupListCreateView(ListCreateAPIView):
    serializer_class = GroupSerializer

    def get_queryset(self):
        return Group.objects.filter(owner=self.request.user).order_by("title")

    def get_throttles(self):
        if self.request.method == "POST":
            return [GroupCreateThrottle()]
        return []

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
        
class GroupDetailView(RetrieveUpdateDestroyAPIView):
    serializer_class = GroupSerializer
    http_method_names = ["patch", "delete", "options"]

    def get_queryset(self):
        return Group.objects.filter(owner=self.request.user)

    def destroy(self, request, *args, **kwargs):
        self.get_object().delete()
        return Response({"detail": "Group deleted."})