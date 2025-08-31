from django.shortcuts import render, redirect
from .models import Entry
from .forms import EntryForm

def home(request):
    entries = Entry.objects.all().order_by('-created_at')
    return render(request, 'entries/home.html', {'entries': entries})

def add_entry(request):
    if request.method == 'POST':
        form = EntryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = EntryForm()
    return render(request, 'entries/entry_form.html', {'form': form})
