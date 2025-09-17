
from django.shortcuts import render
from django.http import HttpResponse
from django.urls import reverse_lazy

# Create your views here.

from .models import Book
from django.views.generic import CreateView, ListView, DetailView,UpdateView,DeleteView


class BookCreateView(CreateView):
    model = Book
    fields = ['title','price']
    success_url = reverse_lazy('booklist')
    template_name = 'home.html'


class BookListView(ListView):
    model = Book
    template_name = 'listview.html'
    context_object_name = 'books'

class BookDetailView(DetailView):
    model = Book
    template_name = 'details.html'
    context_object_name = 'book'

class BookUpdateView(UpdateView):
    model = Book
    fields = ['title','price']
    success_url = reverse_lazy('booklist')
    template_name = 'update.html'

class BookDeleteView(DeleteView):
    model = Book
    success_url = reverse_lazy('booklist')
    template_name = 'delete.html'
    context_object_name = 'book'
