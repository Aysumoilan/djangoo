from django.shortcuts import render 
from django.http import HttpResponse 

def check(request):
    return HttpResponse("Photo blog is online")

def home(request):
    return render(request, 'blogApp/home.html')

def gallery(request):
    return render(request, 'blogApp/gallery.html')

def equipment(request):
    return render(request, 'blogApp/equipment.html')