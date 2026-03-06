from django.shortcuts import render


def index(request):
    return render(request, 'main/index.html')

def today(request):
    return render(request, 'main/today.html')

def about(request):
    return render(request, 'main/about.html')