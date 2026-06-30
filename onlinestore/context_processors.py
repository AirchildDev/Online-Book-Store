
def cart_count(request):
    if request.user.is_authenticated:
        return{"cart_count": request.user.cart_item.count()}
    return{"cart_count": 0}
