from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    return render(request, 'home.html')

def bus(request):
    return render(request, 'bus.html')

def profile(request, username):
    return HttpResponse(f'Bu profil egasi: {username}')

def edit(request, ad):
    return HttpResponse(f'{ad} ad dagimashina edit bolyapti ')

def test(request):
    context = {
        'name': 'Asadbek',
        'age': 20,
        'skills':['chess', 'foodball', 'music']
    }
    return render(request, 'test.html', context)

def home(request):
    return render(request, 'home.html')



    return render(request, 'new_page.html', data)

def name(request):
    return render(request, 'name.html')

def base(request):
    return render(request, 'base.html')
def plane(request):
    return render(request, 'plane.html')