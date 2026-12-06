from django.http import HttpResponse
from django.shortcuts import render, redirect
from .models import *
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate , login , logout


def receipes(request):
    if request.method == "POST":
    
        data = request.POST

        receipe_name = data.get('receipe_name')
        receipe_description = data.get('receipe_description')
        receipe_image = request.FILES.get('receipe_image')


    # this is how we transfer data from frontend to backend
        # print(receipe_name)
        # print(receipe_description)
        # print(receipe_image)

        Receipe.objects.create(
            receipe_name = receipe_name,
            receipe_description = receipe_description,
            receipe_image = receipe_image,
        )
        return redirect('/receipes')

    queryset = Receipe.objects.all()
    context = {'receipes' : queryset }
    
    return render(request, 'receipes.html', context)

def update_receipe(request, id):
        queryset = Receipe.objects.get(id = id)
        context = {'receipe' : queryset }

        if request.method == "POST":
            data = request.POST

            receipe_name = data.get('receipe_name')
            receipe_description = data.get('receipe_description')
            receipe_image = request.FILES.get('receipe_image')

            queryset.receipe_name = receipe_name
            queryset.receipe_description = receipe_description

            if receipe_image:
                  queryset.receipe_image = receipe_image

            queryset.save()
            return redirect('/receipes')


        return render(request, 'update_receipe.html', context)


def delete_receipe(request, id):
        queryset = Receipe.objects.get(id = id)
        queryset.delete()
        return redirect('/receipes/')



def login_page(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not User.objects.filter(username=username).exists():
            messages.error(request, "Invalid Username")
            return redirect('/login/')

        user = authenticate(username=username, password=password)

        if user is None:
            messages.error(request, 'Invalid password')
            return redirect('/login/')

        else:
            login(request, user)
            return redirect('/receipes/')

    return render(request, 'login.html')


def logout_page(request):
    logout(request)
    return  redirect('/login/')
     

def register(request):

    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = User.objects.filter(username = username)

        if user.exists():
            messages.success(request, "Username Already Exist")
            return redirect('/register')


        user = User.objects.create(
            first_name=first_name,
            last_name=last_name,
            username=username,
        )

        user.set_password(password)
        user.save()
        messages.success(request, "Account created successfully")

        return redirect('/register/')

    return render(request, 'register.html')
