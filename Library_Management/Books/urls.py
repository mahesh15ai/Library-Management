from django.urls import path
from .views import *
urlpatterns =[
    path('',home,name='home'),
    path('create/',create,name='create'),
    path('display/',display,name='display'),
    path('update/<int:bid>',update,name='update'),
    path('delete/<int:bid>',delete,name='delete')
]