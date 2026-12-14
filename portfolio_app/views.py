from django.shortcuts import render
from .models import ShoppingItem

# Create your views here.

def portfolio(request):
    return render(request, 'portfolio.html', {'projects': []})

