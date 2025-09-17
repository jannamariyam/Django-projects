from django.shortcuts import render, redirect
from .models import Book


def createBook(request):
    books = Book.objects.all()
    if request.method == "POST":
        title = request.POST['title']
        price = request.POST['price']
        book = Book(title=title, price=price)
        book.save()
        message = "Book added successfully!"

    # Always render 'book.html', whether GET or POST
    return render(request, 'book.html',{'books': books})

def listBook(request):
    books = Book.objects.all()
    return render(request, 'listbook.html', {'books': books})

def detailsView(request, book_id):
    book = Book.objects.get(id=book_id)
    return render(request, 'detailsview.html', {'book': book})

from django.shortcuts import render, get_object_or_404
from .models import Book

def updateBook(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    message = ""

    if request.method == "POST":
        title = request.POST['title']
        price = request.POST['price']

        book.title = title
        book.price = price
        book.save()

        message = "Book updated successfully!"
        return redirect('/')
    return render(request, 'updateview.html', {'book': book, 'message': message})

def deleteView(request, book_id):
    book = Book.objects.get(id=book_id)
    if request.method == "POST":
        book.delete()
        return redirect('/')
    return render(request, 'deleteview.html',{'book': book})
