from django.urls import path

from apps.notes.views.groups import GroupListCreateView, GroupDetailView
from apps.notes.views.notes import NoteListCreateView, NoteDetailView
from apps.notes.views.answers import NoteAnswerView

urlpatterns = [
    path('groups/', GroupListCreateView.as_view(), name='groups'),
    path('groups/<int:pk>/', GroupDetailView.as_view(), name='group_detail'),
    path('notes/', NoteListCreateView.as_view(), name='notes'),
    path('notes/<int:pk>/', NoteDetailView.as_view(), name='notes_detail'),
    path('notes/<int:pk>/answer/', NoteAnswerView.as_view(), name='note_answer'),
]