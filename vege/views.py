from django.http import HttpResponse
from django.shortcuts import render, redirect
from .models import *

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
        return redirect('/receipes')
