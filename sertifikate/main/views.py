from django.shortcuts import render, redirect
from .models import Users, Phonenumber


def home(request):
    q = request.GET.get('q')
    if q:
        users = Users.objects.filter(name__icontains=q)
    else:
        users = Users.objects.all()
    return render(request, 'home.html', {'users': users})


def details(request, id):
    user = Users.objects.get(id=id)
    phones = Phonenumber.objects.filter(user=user)
    return render(request, 'details.html', {'user': user, 'phones': phones})


def add_user(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        surname = request.POST.get('surname')
        age = request.POST.get('age')
        Users.objects.create(name=name, surname=surname, age=age)
        return redirect('home')
    return render(request, 'add.html')


def edit_user(request, id):
    user = Users.objects.get(id=id)
    if request.method == 'POST':
        user.name = request.POST.get('name')
        user.surname = request.POST.get('surname')
        user.age = request.POST.get('age')
        user.save()
        return redirect('details', id=user.id)
    return render(request, 'edit.html', {'user': user})


def delete_user(request, id):
    user = Users.objects.get(id=id)
    if request.method == 'POST':
        user.delete()
        return redirect('home')
    return render(request, 'delete.html', {'user': user})


def add_phone(request, id):
    user = Users.objects.get(id=id)
    if request.method == 'POST':
        number = request.POST.get('number')
        Phonenumber.objects.create(user=user, number=number)
    return redirect('details', id=id)


def delete_phone(request, id):
    phone = Phonenumber.objects.get(id=id)
    user_id = phone.user.id
    phone.delete()
    return redirect('details', id=user_id)
