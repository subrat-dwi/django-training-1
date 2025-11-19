from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def homepage(request):
    return HttpResponse("Welcome")
def about(request):
    return HttpResponse("About Us")
def contact(request):
    return render(request, "contact.html")
