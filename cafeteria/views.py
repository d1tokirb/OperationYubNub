from django.shortcuts import render

# Create your views here.

from django.shortcuts import render
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request, 'cafeteria/home.html')

@login_required
def secret_menu(request):
    return render(request, 'cafeteria/menu.html')