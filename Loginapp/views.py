from django.shortcuts import render,redirect

# Create your views here.
from django.contrib.auth.decorators import login_required

# Create your views here.
def home_view(request):
    return render(request,'html/home.html')

def java_view(request):
    return render(request,'html/java.html')

def apti_view(request):
    return render(request,'html/apti.html')

@login_required
def django_view(request):
    return render(request,'html/django.html') 
def logout_view(request):
    return render(request,'html/logout.html')

from django.contrib.auth.models import User 
def register_view(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        User.objects.create_user(username=username,password=password)
        return redirect('home')
        
    return render(request,'html/register.html')

