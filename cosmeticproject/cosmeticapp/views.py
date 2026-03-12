import razorpay
from django.conf import settings
from django.contrib.auth.decorators import login_required



from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
# from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Category, Product, Cart, CartItem, Order, OrderItem
import uuid


# Home page
def home(request):
    top_categories = Category.objects.filter(parent=None).order_by("position")[:4]

    featured_products = Product.objects.all()[:6]

    context = {
        "top_categories": top_categories,
        "featured_products": featured_products
    }

    return render(request, "cosmeticapp/home.html", context)










def product_detail(request, id):

    product = get_object_or_404(Product, id=id)

    return render(request, 'cosmeticapp/product_detail.html', {
        'product': product
    })




from django.db.models import QuerySet
def offer(request):

    bogo_products = Product.objects.order_by('?')[:3]

    return render(request, 'cosmeticapp/offer.html', {
        'bogo_products': bogo_products
    })


def about(request):
    return render(request,'cosmeticapp/about.html')

def contact(request):
    return render(request,'cosmeticapp/contact.html')











# def register(request):
#     if request.method=="POST":
#         form=UserCreationForm(request.POST)
#         if form.is_valid():
#             user=form.save()
#             login(request,user) # auto login after register
#             return redirect("home")
#     else:
#         form=UserCreationForm()
#     return render(request, "cosmeticapp/register.html", {"form": form})



from .forms import CustomRegisterForm, CustomLoginForm
from django.contrib.auth import login
from django.contrib.auth.views import LoginView
from django.contrib import messages
from django.contrib.auth import authenticate, login


# def register(request):
#     if request.method == "POST":
#         form = CustomRegisterForm(request.POST)
#         if form.is_valid():
#             user = form.save()
#             # login(request, user)
#             messages.success(request, "Registered successfully! Please login.")
#             return redirect("login")
#     else:
#         form = CustomRegisterForm()
#     return render(request, "cosmeticapp/register.html", {"form": form})



# def register(request):
#     if request.method == "POST":
#         form = CustomRegisterForm(request.POST)
#         if form.is_valid():
#             # Save the user but don't commit yet
#             user = form.save(commit=False)
            
#             # Set the password properly
#             user.set_password(form.cleaned_data['password1'])
#             user.save()

#             # Authenticate and log in the user
#             user = authenticate(username=user.username, password=form.cleaned_data['password1'])
#             if user:
#                 login(request, user)
#                 messages.success(request, "Registered successfully! You are now logged in.")
#                 return redirect("home")
#         else:
#             messages.error(request, "Please correct the errors below.")
#     else:
#         form = CustomRegisterForm()
#     return render(request, "cosmeticapp/register.html", {"form": form})



# def register(request):
#     if request.method == "POST":
#         form = CustomRegisterForm(request.POST)
#         if form.is_valid():
#             user = form.save(commit=False)
#             # Hash the password properly
#             user.set_password(form.cleaned_data['password1'])
#             user.save()

#             # Show success message and redirect to login
#             messages.success(request, "Registered successfully! Please login.")
#             return redirect('login')
#         else:
#             messages.error(request, "Please correct the errors below.")
#     else:
#         form = CustomRegisterForm()

#     return render(request, "cosmeticapp/register.html", {"form": form})







# class CustomLoginView(LoginView):
#     template_name = "cosmeticapp/login.html"
#     authentication_form = CustomLoginForm






# -------- Register View --------
def register(request):
    if request.method == "POST":
        form = CustomRegisterForm(request.POST)
        if form.is_valid():
            form.save()  # saves user with hashed password
            messages.success(request, "Registered successfully! Please login.")
            return redirect('login')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = CustomRegisterForm()
    return render(request, "cosmeticapp/register.html", {"form": form})


# -------- Custom Login View --------
class CustomLoginView(LoginView):
    template_name = "cosmeticapp/login.html"
    authentication_form = CustomLoginForm




from django.contrib.auth import logout

def logout_view(request):
    logout(request)   # clears the session
    return redirect('home')   # redirect wherever you want after logout


        














@login_required
# def add_to_cart(request, product_id):
#     product = get_object_or_404(Product, id=product_id)

#     cart, created = Cart.objects.get_or_create(user=request.user)

#     item, created = CartItem.objects.get_or_create(
#         cart=cart,
#         product=product,
#         defaults={"price": product.price}
#     )

#     if not created:
#         item.quantity += 1
#         item.save()

#     return redirect("cart")
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart, _ = Cart.objects.get_or_create(user=request.user)

    quantity = int(request.POST.get("quantity", 1))  # get quantity from form

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={"quantity": quantity, "price": product.price}
    )

    if not created:
        # Update quantity to the posted value (not just add +1)
        cart_item.quantity = quantity
        cart_item.save()

    return redirect("cart")





@login_required
# def cart_view(request):
#     # Get the user's cart
#     cart, created = Cart.objects.get_or_create(user=request.user)

#     # Get all items inside that cart
#     cart_items = CartItem.objects.filter(cart=cart)

#     # Calculate totals
#     subtotal = sum(item.product.price * item.quantity for item in cart_items)
#     shipping = 50 if cart_items else 0
#     gst = 50 if cart_items else 0
#     total = subtotal + shipping + gst

#     return render(request, "cosmeticapp/cart.html", {
#         "cart_items": cart_items,
#         "subtotal": subtotal,
#         "shipping": shipping,
#         "gst": gst,
#         "total": total,
#     })



# final
# def cart_view(request):
#     cart, _ = Cart.objects.get_or_create(user=request.user)
#     cart_items = CartItem.objects.filter(cart=cart)

#     if request.method == "POST":
#         for item in cart_items:
#             qty = int(request.POST.get(f"quantity_{item.id}", item.quantity))
#             if qty != item.quantity:
#                 item.quantity = qty
#                 item.save()

#     subtotal = sum(item.product.price * item.quantity for item in cart_items)
#     shipping = 50 if cart_items else 0
#     gst = 50 if cart_items else 0
#     total = subtotal + shipping + gst

#     return render(request, "cosmeticapp/cart.html", {
#         "cart_items": cart_items,
#         "subtotal": subtotal,
#         "shipping": shipping,
#         "gst": gst,
#         "total": total,
#     })





# final
# def cart_view(request):
#     cart, _ = Cart.objects.get_or_create(user=request.user)
#     cart_items = CartItem.objects.filter(cart=cart)

#     if request.method == "POST":
#         # Loop through items and update quantity in DB
#         for item in cart_items:
#             qty_str = request.POST.get(f"quantity_{item.id}")
#             if qty_str:
#                 try:
#                     qty = int(qty_str)
#                     if qty > 0 and qty != item.quantity:
#                         item.quantity = qty
#                         item.save()
#                 except ValueError:
#                     pass
#         # After updating, reload the page
#         return redirect("cart")

#     subtotal = sum(item.product.price * item.quantity for item in cart_items)
#     shipping = 50 if cart_items else 0
#     gst = 50 if cart_items else 0
#     total = subtotal + shipping + gst

#     return render(request, "cosmeticapp/cart.html", {
#         "cart_items": cart_items,
#         "subtotal": subtotal,
#         "shipping": shipping,
#         "gst": gst,
#         "total": total,
#     })


def cart_view(request):
    cart, _ = Cart.objects.get_or_create(user=request.user)
    cart_items = CartItem.objects.filter(cart=cart)

    if request.method == "POST":
        # Update quantities in DB
        for item in cart_items:
            qty_str = request.POST.get(f"quantity_{item.id}")
            if qty_str:
                try:
                    qty = int(qty_str)
                    if qty > 0 and qty != item.quantity:
                        item.quantity = qty
                        item.save()
                except ValueError:
                    pass
        # Redirect to refresh page and reflect updated values
        return redirect("cart")

    subtotal = sum(item.product.price * item.quantity for item in cart_items)
    shipping = 50 if cart_items else 0
    gst = 50 if cart_items else 0
    total = subtotal + shipping + gst

    return render(request, "cosmeticapp/cart.html", {
        "cart_items": cart_items,
        "subtotal": subtotal,
        "shipping": shipping,
        "gst": gst,
        "total": total,
    })


# @login_required

@login_required
# def checkout_view(request):
#     cart, created = Cart.objects.get_or_create(user=request.user)

#     if request.method == "POST":
#         selected_ids = request.POST.getlist("selected_items")
#         if not selected_ids:
#             # No product selected
#             return redirect("cart")  # You can also add a message here
#         cart_items = CartItem.objects.filter(cart=cart, id__in=selected_ids)
#     else:
#         cart_items = CartItem.objects.filter(cart=cart)

#     subtotal = sum(item.product.price * item.quantity for item in cart_items)
#     shipping = 50 if cart_items else 0
#     gst = 50 if cart_items else 0
#     total = subtotal + shipping + gst

#     return render(request, "cosmeticapp/checkout.html", {
#         "cart_items": cart_items,
#         "subtotal": subtotal,
#         "shipping": shipping,
#         "gst": gst,
#         "total": total,
#     })



# @login_required
# final
# def checkout_view(request):
#     cart, _ = Cart.objects.get_or_create(user=request.user)

#     if request.method == "POST":
#         # Get the selected items from the cart page
#         selected_ids = request.POST.getlist("selected_items")
#         if not selected_ids:
#             messages.error(request, "Please select at least one product to checkout.")
#             return redirect("cart")

#         # Get cart items with actual quantities
#         cart_items = CartItem.objects.filter(cart=cart, id__in=selected_ids)

#         # Add a new attribute for total per item
#         for item in cart_items:
#             item.total_price = item.quantity * item.product.price  # <--- key

#     else:
#         messages.info(request, "Please select products from your cart first.")
#         return redirect("cart")

#     # Calculate totals
#     subtotal = sum(item.total_price for item in cart_items)
#     shipping = 50 if cart_items else 0
#     gst = 50 if cart_items else 0
#     total = subtotal + shipping + gst

#     return render(request, "cosmeticapp/checkout.html", {
#         "cart_items": cart_items,
#         "subtotal": subtotal,
#         "shipping": shipping,
#         "gst": gst,
#         "total": total,
#     })




# final 
# @login_required
# def checkout_view(request):
#     # Get or create cart for current user
#     cart, _ = Cart.objects.get_or_create(user=request.user)
#     cart_items = CartItem.objects.filter(cart=cart)

#     # Optional: If you want to allow quantity update from checkout page
#     if request.method == "POST":
#         for item in cart_items:
#             qty_str = request.POST.get(f"quantity_{item.id}")
#             if qty_str:
#                 try:
#                     qty = int(qty_str)
#                     if qty > 0 and qty != item.quantity:
#                         item.quantity = qty
#                         item.save()
#                 except ValueError:
#                     pass
#         # After updating quantities, reload page to reflect changes
#         return redirect("checkout")





#          # Calculate total per item for template display
#     for item in cart_items:
#         item.item_total = item.quantity * item.product.price
#     # Order summary totals
#     subtotal = sum(item.item_total for item in cart_items)
#     shipping = 50 if cart_items else 0
#     gst = 50 if cart_items else 0
#     total = subtotal + shipping + gst



#     # Pass all data to checkout template
#     return render(request, "cosmeticapp/checkout.html", {
#         "cart_items": cart_items,
#         "subtotal": subtotal,
#         "shipping": shipping,
#         "gst": gst,
#         "total": total,
#     })


# last final 
# @login_required
# def checkout_view(request):
#     cart, _ = Cart.objects.get_or_create(user=request.user)
#     cart_items = CartItem.objects.filter(cart=cart)

#     # Calculate totals
#     for item in cart_items:
#         item.item_total = item.quantity * item.product.price
#     subtotal = sum(item.item_total for item in cart_items)
#     shipping = 50 if cart_items else 0
#     gst = 50 if cart_items else 0
#     total = subtotal + shipping + gst

#     if request.method == "POST":
#         # Create order
#         order = Order.objects.create(
#             user=request.user,
#             first_name=request.POST.get("first_name"),
#             last_name=request.POST.get("last_name"),
#             mobile=request.POST.get("mobile"),
#             address=request.POST.get("address"),
#             city=request.POST.get("city"),
#             state=request.POST.get("state"),
#             pincode=request.POST.get("pincode"),
#             shipping_method=request.POST.get("shipping_method"),
#             payment_method=request.POST.get("paymentMethod") or request.POST.get("upiOption"),
#             subtotal=subtotal,
#             shipping=shipping,
#             gst=gst,
#             total=total,
#         )


#         # Save order items
#         for item in cart_items:
#             OrderItem.objects.create(
#             order=order,
#             product=item.product,
#             color=item.color,
#             quantity=item.quantity,
#             price=item.price
#         )

#         # Clear cart
#         cart_items.delete()

#         # Redirect to success page
#         return redirect("order_success", order_id=order.id)

#     return render(request, "cosmeticapp/checkout.html", {
#         "cart_items": cart_items,
#         "subtotal": subtotal,
#         "shipping": shipping,
#         "gst": gst,
#         "total": total,
#     })


# using razorpay 
@login_required
def checkout_view(request):

    cart, _ = Cart.objects.get_or_create(user=request.user)
    cart_items = CartItem.objects.filter(cart=cart)

    # Calculate totals
    for item in cart_items:
        item.item_total = item.quantity * item.product.price

    subtotal = sum(item.item_total for item in cart_items)
    shipping = 50 if cart_items else 0
    gst = 50 if cart_items else 0
    total = subtotal + shipping + gst

    if request.method == "POST":

        payment_id = request.POST.get("razorpay_payment_id")

        # Create Order
        order = Order.objects.create(
            user=request.user,
            first_name=request.POST.get("first_name"),
            last_name=request.POST.get("last_name"),
            mobile=request.POST.get("mobile"),
            address=request.POST.get("address"),
            city=request.POST.get("city"),
            state=request.POST.get("state"),
            pincode=request.POST.get("pincode"),
            shipping_method=request.POST.get("shipping_method"),
            payment_method=request.POST.get("paymentMethod") or request.POST.get("upiOption"),
            razorpay_payment_id=payment_id,
            subtotal=subtotal,
            shipping=shipping,
            gst=gst,
            total=total,
        )

        # Save order items
        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                color=item.color,
                quantity=item.quantity,
                price=item.product.price
            )

        # Clear cart
        cart_items.delete()

        return redirect("order_success", order_id=order.id)

    return render(request, "cosmeticapp/checkout.html", {
        "cart_items": cart_items,
        "subtotal": subtotal,
        "shipping": shipping,
        "gst": gst,
        "total": total,
        "razorpay_key": settings.RAZORPAY_KEY_ID
    })












# @login_required
# def checkout_view(request):
#     cart, created = Cart.objects.get_or_create(user=request.user)
#     cart_items = CartItem.objects.filter(cart=cart)

#     subtotal = sum(item.product.price * item.quantity for item in cart_items)
#     shipping = 50 if cart_items else 0
#     gst = 50 if cart_items else 0
#     total = subtotal + shipping + gst

#     if request.method == "POST":
#         # Collect shipping + payment info from form
#         name = request.POST.get("first_name") + " " + request.POST.get("last_name", "")
#         phone = request.POST.get("mobile")
#         address = request.POST.get("address")
#         city = request.POST.get("city")
#         state = request.POST.get("state")
#         pincode = request.POST.get("pincode")

#         # Generate order id
#         order_id = str(uuid.uuid4())[:8].upper()

#         # Save order
#         order = Order.objects.create(
#             order_id=order_id,
#             user=request.user,
#             name=name,
#             phone=phone,
#             address=f"{address}, {city}, {state} - {pincode}",
#             total=total,
#         )

#         # Save products (simplified: store names in text field)
#         products = []
#         for item in cart_items:
#             products.append(f"{item.product.name} (Qty: {item.quantity})")
#         order.products = ", ".join(products)
#         order.save()

#         # Clear cart if needed
#         cart_items.delete()

#         return redirect("order_success", order_id=order.order_id)

#     return render(request, "cosmeticapp/checkout.html", {
#         "cart_items": cart_items,
#         "subtotal": subtotal,
#         "shipping": shipping,
#         "gst": gst,
#         "total": total,
#     })










@login_required
# def order_success(request, order_id):
#     order = get_object_or_404(Order, order_id=order_id)
#     return render(request, "cosmeticapp/order_success.html", {"order": order})

def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, "cosmeticapp/order_success.html", {"order": order})








@login_required
def remove_from_cart(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    cart_item.delete()
    return redirect("cart")



def product_list(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    products = Product.objects.filter(category=category)

    return render(request, "cosmeticapp/product_list.html", {
        "category": category,
        "products": products
    })












@login_required
def update_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    if request.method == "POST":
        quantity = int(request.POST.get("quantity", 1))
        item.quantity = quantity
        item.save()
    return redirect("cart_view")


# @login_required
# def remove_from_cart(request, item_id):
#     item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
#     if request.method == "POST":
#         item.delete()
#     return redirect("cart_view")






@login_required
def track_orders(request):

    orders = Order.objects.filter(user=request.user).order_by('-created_at')

    return render(request, 'cosmeticapp/track_order.html', {
        'orders': orders
    })






from django.db.models import Q

def product_search(request):

    query = request.GET.get('q')

    products = Product.objects.all()

    if query:
        products = Product.objects.filter(
            Q(name__icontains=query) |
            Q(category__name__icontains=query)
        )

    return render(request, 'cosmeticapp/product_list.html', {
        'products': products,
        'query': query
    })    








# @login_required
# def add_to_wishlist(request, product_id):

#     product = Product.objects.get(id=product_id)

#     Wishlist.objects.get_or_create(
#         user=request.user,
#         product=product
#     )

#     return redirect(request.META.get('HTTP_REFERER'))


# @login_required
# def wishlist(request):

#     items = Wishlist.objects.filter(user=request.user)

#     return render(request,'cosmeticapp/wishlist.html',{
#         'items':items
#     })    