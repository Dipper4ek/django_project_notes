from django.views.generic import ListView, DetailView
from django.shortcuts import render, redirect
from .models import Note
from .forms import NoteForm

# Class-based view: список заміток
class NoteListView(ListView):
    model = Note
    template_name = 'notes/note_list.html'

# Class-based view: окрема замітка
class NoteDetailView(DetailView):
    model = Note
    template_name = 'notes/note_detail.html'

# Function-based view: створення замітки
def add_note(request):
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('note_list')
    else:
        form = NoteForm()
    return render(request, 'notes/add_note.html', {'form': form})
