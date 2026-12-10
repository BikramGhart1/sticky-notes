from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.response import Response

from config.throttles import NoteCreateThrottle

from ..models import Note
from apps.notes.serializers.notes_serializer import NoteSerializer

class NoteListCreateView(ListCreateAPIView):
    serializer_class = NoteSerializer

    def get_queryset(self):
        return Note.objects.filter(owner=self.request.user).select_related("answer").order_by("id")

    def get_throttles(self):
        if self.request.method == "POST":
            return [NoteCreateThrottle()]
        return []

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class NoteDetailView(RetrieveUpdateDestroyAPIView):
    serializer_class = NoteSerializer
    http_method_names = ["patch", "delete", "options"]

    def get_queryset(self):
        return Note.objects.filter(owner=self.request.user).select_related("answer")

    def destroy(self, request, *args, **kwargs):
        self.get_object().delete()
        return Response({"detail": "Note deleted."})