# views.py
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login



def index(request):
    if request.method == 'POST':
        return redirect('home')  

    return render(request, 'index.html')

def submit(request):
    if request.method == 'POST':
        answer = request.POST.get ('')
        question_index = request.POST.get ('questions')
        total_score = request.POST.get ('')

        return render(request, 'index.html')

questions = [
    {"country": "France", "capital": "Paris"},
    {"country": "Canada", "capital": "Montreal"},
    {"country": "Brazil", "capital": "Brasilia"},
    {"country": "Monaco", "capital": "Monaco"},
    {"country": "Spain", "capital": "Madrid"},
    {"country": "Singapore", "capital": "Singapore"},
    {"country": "Japan", "capital": "Tokio"},
    {"country": "Israel", "capital": "Jerusalem"},
    {"country": "China", "capital": "Beijing"},
    {"country": "Australia", "capital": "Canberra"},
]