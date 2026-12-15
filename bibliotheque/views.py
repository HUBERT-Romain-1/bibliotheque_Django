from django.shortcuts import render, redirect

from .forms import AuthorForm, BookForm, ReaderForm
from .models import Author, Book, Reader

def author_list(request):
    authors = Author.objects.all()
    return render(request , 'bibliotheque/author_list.html', {'authors': authors})

def author_create(request):
    if request.method == "POST":
        form = AuthorForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("author_list")
    else:
        form = AuthorForm()

    return render(request, "bibilotheque/author_create.html")

def book_list(request):
    books = Book.objects.all()
    return render(request, 'bibliotheque/book_list.html', {'books': books})


def book_create(request):
    if request.method == "POST":
        form = BookForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("book_create")

    else:
        form = BookForm()

    return render(request, 'bibliotheque/book_create.html')

def reader_list(request):
    readers = Reader.objects.all()
    return render(request, 'bibliotheque/reader_list.html', {'readers': readers})


def reader_create(request):
    if request.method == "POST":
        form = ReaderForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("reader_create")

    else:
        form = ReaderForm()

    return render(render, 'bibliotheque/reader_create.html')
