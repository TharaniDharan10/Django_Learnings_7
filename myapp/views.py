import re
from django.shortcuts import render,HttpResponse, redirect
# from django.http import HttpResponse
from .forms import HotelForm
from .models import Hotel

# Create your views here.
def home(req):
    return HttpResponse("Welcome Home")

def hotel_image_view(req):
    if req.method == "POST":
        form = HotelForm(req.POST, req.FILES)
        if form.is_valid():
            form.save()
            return redirect('success')
        
    else:
        form = HotelForm()
    return render(req, 'hotel_image_form.html', {'form': form})

def success(req):
    return HttpResponse("Successfully uploaded!")