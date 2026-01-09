from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from .models import User

def register(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        age = request.POST.get('age')

        User.objects.create(name=name, email=email, age=age)
        return redirect('list')

    return render(request, 'register.html')


def user_list(request):
    users = User.objects.all()
    search_query = request.GET.get('search', '')
    
    if search_query:
        users = users.filter(name__icontains=search_query) | users.filter(email__icontains=search_query)
    
    return render(request, 'list.html', {'users': users, 'search_query': search_query})


def edit_user(request, id):
    user = get_object_or_404(User, id=id)
    
    if request.method == "POST":
        user.name = request.POST.get('name')
        user.email = request.POST.get('email')
        user.age = request.POST.get('age')
        user.save()
        return redirect('list')
    
    return render(request, 'edit.html', {'user': user})


def delete_user(request, id):
    user = get_object_or_404(User, id=id)
    
    if request.method == "POST":
        user.delete()
        return redirect('list')
    
    return render(request, 'delete_confirm.html', {'user': user})
