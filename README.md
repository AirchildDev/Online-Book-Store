ONLINE BOOK STORE WEBAPP
A modern Django‑powered online bookstore application that allows users to browse books, filter by categories, search titles, and manage their shopping cart with ease.

FEATURES
Home Page: Displays featured books and categories.
Book Detail: View detailed information about each book.
Categories: Browse books by category.
Search: Find books by title.
Shopping Cart: Add, update, and remove books from your cart.
Checkout: Simple checkout flow for completing purchases.

TECH STACK
Django – Backend framework
SQLite – Default database (can be swapped for PostgreSQL/MySQL)
HTML/CSS – Templates and styling
Python - Arguments

PROJECT STRUCTURE
Book Store/
│
├── onlinestore/         # Main Django app
│   ├── models.py        # Book, Category, CartItem models
│   ├── views.py         # Application views
│   ├── urls.py          # URL routing
│   ├── templates/       # HTML templates
│   └── static/          # CSS, JS, images
│
├── manage.py            # Django management script
└── requirements.txt     # Python dependencies

INSTALLATION AND SETUP
1. Clone the repository.
git clone https://github.com/yourusername/bookstore-app.git
cd bookstore-app

2. Create and activate a virtual environment.
python -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate

3. Install dependencies.
pip install -r requirements.txt

4. Run migrations
python manage.py makemigrations
python manage.py migrate

5. Start development server.
python manage.py runserver

6. Open your browser at http://127.0.0.1:8000/


USAGE
Browse books and categories from the home page.
Click on a book to view details.
Add books to your cart and manage quantities.
Proceed to checkout when ready.

SCREENSHOTS
### Home Page                                     
![Home Page](assets/bookstore_homepage.png), ![Book Detail](assets/bookstore_bookdetails.png), ![Cart Page](assets/bookstore_cart.png), ![Cart Page](assets/bookstore_cart.png)


<!-- ### Book Detail
![Book Detail](assets/bookstore_bookdetails.png)

### Cart Page
![Cart Page](assets/bookstore_cart.png)

### Category
![Category Page](assets/bookstore_bookcategories.png) -->

CONTRIBUTING
1. Contributions are welcome!
2. Fork the repo
3. Create a new branch (feature/your-feature)
4. Commit changes
5. Open a pull request

LICENSE: This project is licensed under the MIT License.