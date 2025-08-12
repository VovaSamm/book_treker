from lib2to3.fixes.fix_input import context

from django.shortcuts import render
from .models import Book
# Create your views here.
def index(request):
    books = Book.objects.all()  # Извлекаем все книги
    return render(request, 'book/index.html', {'books': books})
