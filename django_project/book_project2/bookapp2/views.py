from django.shortcuts import render, redirect
from .forms import AuthorForm,BookForm
from .models import Book


# def createBook(request):
#     books = Book.objects.all()
#     if request.method == "POST":
#         title = request.POST['title']
#         price = request.POST['price']
#         book = Book(title=title, price=price)
#         book.save()
#         message = "Book added successfully!"
#
#     # Always render 'book.html', whether GET or POST
#     return render(request, 'book.html',{'books': books})

def listBook(request):
    books = Book.objects.all()
    return render(request, 'listbook.html', {'books': books})

def detailsView(request, book_id):
    book = Book.objects.get(id=book_id)
    return render(request, 'detailsview.html', {'book': book})

from django.shortcuts import render, get_object_or_404
from .models import Book,Author


def updateBook(request, book_id):
    book = Book.objects.get(id=book_id)

    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = BookForm(instance=book)

    return render(request, 'updateview.html', {'form': form})

def deleteView(request, book_id):
    book = Book.objects.get(id=book_id)
    if request.method == "POST":
        book.delete()
        return redirect('/')
    return render(request, 'deleteview.html',{'book': book})


def createBook(request):
    books = Book.objects.all()
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')  # Optional: Redirect after successful POST
    else:
        form = BookForm()

    return render(request, 'book.html', {'form': form, 'books': books})


def create_Author(request):
    if request.method == "POST":
        form = AuthorForm(request.POST)
        if form.is_valid():
            form.save()

            return redirect('/')
    else:
        form = AuthorForm()

    return render(request, 'author.html', {'form': form})

def delete_author_by_id(request, author_id):
    author = get_object_or_404(Author, id=author_id)

    if request.method == "POST":
        author.delete()
        return redirect('list_authors')

    return render(request, 'delete_author.html', {
        'author_name': author.name,
        'author_id': author.id
    })

def list_authors(request):
    authors = Author.objects.all()
    return render(request, 'list_authors.html', {'authors': authors})
def update_author_by_id(request, author_id):
    author = get_object_or_404(Author, id=author_id)
    if request.method == "POST":
        form = AuthorForm(request.POST, instance=author)
        if form.is_valid():
            form.save()
            return redirect('list_authors')
    else:
        form = AuthorForm(instance=author)
    return render(request, 'update_author.html', {'form': form})

def index(request):
    return render(request, 'base.html')
def search(request):
    return render(request,'search.html')



