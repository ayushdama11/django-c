from django.shortcuts import render, HttpResponse
from django.http import JsonResponse
from django.urls import path
# Create your views here.

def home(request):
    data = {
        'title': 'Home',
        'name': 'John',
        'age': 20,
        'items': ['item1', 'item2', 'item3'],
        'is_student': True,
    }
    return render(request, 'index.html', data)

def about(request):
    return render(request, 'about.html')

def contact(request):
    return HttpResponse("<script>alert('Contact page');</script>")

def css(request):
    return HttpResponse("<p style='color: red;'>this is css page</p>")

def data(request):
    data = {
        'name': 'John',
        'age': 20,
        'items': ['item1', 'item2', 'item3'],
        'is_student': True,
    }
    return JsonResponse(data)

def datalist(request):
    users = [
        {
            'id': 1,
            'name': 'John Doe',
            'age': 25,
            'email': 'john.doe@example.com',
            'is_active': True
        },
        {
            'id': 2,
            'name': 'Jane Smith',
            'age': 30,
            'email': 'jane.smith@example.com',
            'is_active': True
        },
        {
            'id': 3,
            'name': 'Bob Johnson',
            'age': 28,
            'email': 'bob.johnson@example.com',
            'is_active': False
        }
    ]
    return JsonResponse(users, safe=False)

def site_user(request, user):
    response_data = {
        'message': f'Welcome to the site, {user}!',
        'username': user,
        'url_accessed': f'/site/{user}/',
        'method': request.method,
    }
    return JsonResponse(response_data)

def search(req, value):
    data = {
        '123' : {'name': 'John', 'age': 20, 'is_student': True},
        '456' : {'name': 'Jane', 'age': 22, 'is_student': False},
        '789' : {'name': 'Bob', 'age': 25, 'is_student': True}
    }
    if value in data:
        return JsonResponse(data[value])
    else:
        return JsonResponse("valaue not found", safe=False)
