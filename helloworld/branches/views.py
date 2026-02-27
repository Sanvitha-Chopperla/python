from django.shortcuts import render
from django.http import HttpResponse
def welcome(request,bname):
    return HttpResponse(f"Dynamically:{bname}")

# Create your views here.
