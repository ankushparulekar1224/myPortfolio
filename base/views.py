from django.shortcuts import render
from django.http import HttpResponse
from django.contrib import messages
from base import models
from base.models import contact

# def home(request):
#     return render(request,'home.html')

def contact(request):
    if request.method=="POST":
        print('post')
        name=request.POST.get('name')
        email=request.POST.get('email')
        content=request.POST.get('content')
        number=request.POST.get('number')
        print(name,email,number,content)

        if len(name)>1 and len(name)<30:
            pass
        else:
            messages.error(request,'Length of the name should be less than 30 and greater than 1')
            return render(request,'home.html')

        if len(email)>1 and len(email)<30:
            pass
        else:
            messages.error(request,'Invalid Email')
            return render(request,'home.html')
        
        if len(number)>=10 and len(number)<13:
            pass
        else:
            messages.error(request,'Invalid number,plz try again!')
            return render(request,'home.html')
        
        ins= models.contact(name=name,email=email,content=content,number=number)
        ins.save()
        messages.success(request,'Thank You Connecting me!!!!')
        print('data hasbeen saved to databases')
    return render(request,'home.html')

