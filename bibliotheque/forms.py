from django import forms
from .models import Author, Book, Reader

class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ["firtName", "name"]



class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["title", "publish_year", "author"]


class ReaderForm(forms.ModelForm):
    class Meta:
        model = Reader
        fields = ["name","read_books"]