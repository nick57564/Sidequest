from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def level_easy(request):
    return render(request, 'level.html', {'title': 'Easy', 'message': 'You picked the Easy button 🟢'})

def level_hard(request):
    return render(request, 'level.html', {'title': 'Hard', 'message': 'Spicy! You chose Hard 🔥'})

def level_very_hard(request):
    return render(request, 'level.html', {'title': 'Very Hard', 'message': 'Boss mode: Very Hard 💀'})