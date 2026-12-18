
from django.urls import path
from .views import home, profile, edit, test, bus, name, base, plane

urlpatterns = [
    path('', home),
    path('profile/<str:username>/', profile),
    path('edit/<int:ad>/', edit),
    path('test/', test),
    path('new-page/', test, name='new_page'),
    path('bus/', bus),
    path('name/', name),
    path('base/', base),
    path('plane/', plane),


]




