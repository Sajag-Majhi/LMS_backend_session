from django.shortcuts import render, redirect
from .models import User, Book, Borrow
from datetime import datetime
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required # protect against broken access control
from django.http import JsonResponse
import json
from django.views.decorators.csrf import csrf_exempt

def Root_view(request): #makes landing page dynamic
    if request.user.is_authenticated:
        return redirect(    'home')
    return redirect('login')

@csrf_exempt
def Login(request):
    if request.method == 'POST':
        data = json.loads(request.body)

        username = data.get('username')
        password = data.get('password')

        user = authenticate(request, username=username, password=password)
        print(username, password)

        if user is not None:
            login(request, user)
            # request.session.set_expiry(0)
            return JsonResponse({"success": True})
        else:
            return JsonResponse({"success": False})

@csrf_exempt  # Only for testing. Use CSRF properly in production.
def Logout(request):
    if request.method == "POST":
        logout(request)
        return JsonResponse({"success": True})
    return JsonResponse({"success": False})

def Error(request):
    return render(request, 'error.html')

def Home(request):
    return render(request, 'home.html')

@csrf_exempt
def CreateUser(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        name = data.get('Name')
        email = data.get('Email')
        phone = data.get('Phone')
        User.objects.create(name=name, email=email, phone=phone)

        return JsonResponse(
            {
                'message': 'Successfully created user',
                'name' : name,
                'email' : email,
                'phone' : phone,
            }
        )

@csrf_exempt
def CreateBook(request):
    if(request.method == 'POST'):
        data = json.loads(request.body)
        title = data.get('title')
        author = data.get('author')
        isbn = data.get('isbn')
        Book.objects.create(title=title, author=author, isbn=isbn)

        return JsonResponse(
            {
                'message' : 'Book successfully created',
                'Title' : title,
                'Author': author,
                'ISBN': isbn,
            }
        )

def Read(request):
    user = list(User.objects.values()) #JSON serialize, aka convert QuerySets to JSON
    book = list(Book.objects.values())
    borrow = list(Borrow.objects.values(
        'borrow_id',
        'borrow_date',
        'return_date',
        'user_id__name',
        'book_id__title',   #join operation
    ))
    return JsonResponse({
        'users': user,
        'books': book,
        'borrows': borrow,
    })

@csrf_exempt
def DeleteUser(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        user_id = data.get('user_id')

        if user_id:
            User.objects.filter(user_id=user_id).delete()
            return JsonResponse(
                {
                    'Message': 'User deleted successfully',
                    'user_id': user_id,
                }
            )

@csrf_exempt    #causes error if not disabled
def DeleteBook(request):

    if request.method == 'POST':
        data = json.loads(request.body)
        book_id = data.get("book_id")

        if book_id:
            Book.objects.filter(book_id=book_id).delete()
            return JsonResponse(
                {
                    'Message': 'Book deleted succesfully',
                    'book_id': book_id,
                }
            )

@csrf_exempt
def CreateUser(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        user_id = data.get('user_id')
        user = User.objects.get(user_id=user_id)
        data.save()

        return JsonResponse(
            {
                'message': 'Successfully created user',
                'name' : name,
                'email' : email,
                'phone' : phone,
            }
        )

def Update3(request):
    users = User.objects.all()
    books = Book.objects.all()

    if request.method == 'POST':
        if 'user_submit' in request.POST:
            user_id = request.POST.get('user_id')
            if user_id:
                return redirect('edit_user', user_id = user_id)
                
        if 'book_submit' in request.POST:
            book_id = request.POST.get('book_id')
            if book_id:
                return redirect('edit_book', book_id = book_id)

    return render(request,'Update.html', {'users': users, 'books': books})

def EditUser(request, user_id):
    user = User.objects.get(user_id=user_id)

    if request.method == 'POST':
        if 'user_submit' in request.POST:
            user.name = request.POST.get('name')
            user.email = request.POST.get('email')
            user.phone = request.POST.get('phone')
            user.save()

            return redirect('update')

    return render(request, 'edituser.html')

def EditBook(request, book_id):
    book = Book.objects.get(book_id=book_id)

    if request.method == 'POST':
        if 'book_submit' in request.POST:
            book.title = request.POST.get('title')
            book.author = request.POST.get('author')
            book.isbn = request.POST.get('isbn')
            book.save()

            return redirect('update')

    return render(request, 'editbook.html')