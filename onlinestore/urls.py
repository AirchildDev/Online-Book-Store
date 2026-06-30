from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name = 'home'),
    path("books/", views.books, name = "books"),
    path("books/<int:id>/", views.book_detail, name= "book_detail"),
    path("categories/", views.categories, name = "categories"),
    path("categories/<int:id>/", views.category_detail, name="category_detail"),
    path("cart/", views.cart, name= "cart"),
    path("cart/add/<int:book_id>/", views.add_to_cart, name= "add_to_cart"),
    path("search/", views.search, name = 'search'),
]