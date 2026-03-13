from django.shortcuts import render, HttpResponse
from django.contrib import messages
from users.models import UserRegistrationModel

from django.shortcuts import render


def index(request):
    return render(request, 'index.html', {})

def AdminLogin(request):
    return render(request, 'adminLoginForm.html', {})

def UserLogin(request):
    return render(request, 'UserLogin.html', {})


def userRegistration(request):
    return render(request, 'userRegisterForm.html')

