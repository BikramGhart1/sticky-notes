from django.shortcuts import get_object_or_404
from rest_framework.exceptions import NotFound
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.notes.models.notes import Note
from apps.notes.models.answers import Answer
from apps.notes.serializers.answers_serializer import AnswerSerializer


class NoteAnswerView(APIView):
    def get_note(self, request, pk):
        return get_object_or_404(Note, pk=pk, owner=request.user)

    def put(self, request, pk):
        note = self.get_note(request, pk)
        answer = Answer.objects.filter(note=note).first()
        serializer = AnswerSerializer(
            answer, data=request.data, partial=answer is not None, context={"request": request}
        )
        serializer.is_valid(raise_exception=True)
        serializer.save(note=note)
        return Response(serializer.data, status=200 if answer else 201)

    def delete(self, request, pk):
        note = self.get_note(request, pk)
        answer = Answer.objects.filter(note=note).first()
        if answer is None:
            raise NotFound("This note has no answer.")
        answer.delete()
        return Response({"detail": "Answer deleted."})