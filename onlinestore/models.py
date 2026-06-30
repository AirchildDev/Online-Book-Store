from django.db import models
from django.contrib.auth.models import User

# Create your models here.

# CATEGORY MODEL
class Category(models.Model):  
    name = models.CharField(max_length=100) # stores category name
    description = models.TextField(blank=True) # Allows optional description

# Displays category name
    def __str__(self):
        return self.name
    
# BOOK MODEL
class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    description = models.TextField()
    cover_page = models.ImageField(upload_to="book_covers/", blank=True, null=True)
    stock = models.PositiveBigIntegerField(default=0)
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="books")

# Displays the book title in django admin
    def __str__(self):
        return self.title
    
class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="cart_item")
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def subtotal(self):
        return self.book.price * self.quantity
    
    def __str__(self):
        return f"{self.book.title} ({self.quantity})"


