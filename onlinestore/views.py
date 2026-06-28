from django.shortcuts import render, get_object_or_404
from .models import Book, Category


# Create your views here.
def home(request):
    books = Book.objects.all()  # Fetch all books from the database
    categories = Category.objects.all()  # Fetch all categories from the database
    return render(request, 'onlinestore/home.html', {"books": books, "categories": categories})  # Pass the books and categories to the template context

def book_detail(request,id):
    book = get_object_or_404(Book, id = id)
    return render(request, 'onlinestore/book_detail.html', {"book": book})

def books(request):
    books = Book.objects.all()
    
    return render(request, 'onlinestore/book.html', {"books":books})

def categories(request):
    categories = Category.objects.all()
    return render(request, 'onlinestore/category.html', {"categories":categories})

def category_detail(request, id):
    category = get_object_or_404(Category, id=id)
    books = Book.objects.filter(category=category)
    return render(request, 'onlinestore/category_detail.html', {
        "category": category,
        "books": books
    })

def cart(request):
    return render(request, 'onlinestore/cart.html')

def search(request):
    query = request.GET.get("q")
    result = []
    if query:
        results = Book.objects.filter(title__icontains = query )
    return render(request, "onlinestore/search.html", {"results": results, "query": query})
