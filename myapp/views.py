from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request,"index.html")

def score(request):
    return render(request,"score.html")


def news(request):
    return render(request,"news.html")

def standing(request):
    return render(request,"standing.html")

def teams(request):
    return render(request,"teams.html")


def auth(request):
    return render(request,"auth.html")