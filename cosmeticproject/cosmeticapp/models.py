from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name=models.CharField(max_length=200)
    description=models.TextField()
    image = models.ImageField(upload_to="categories/", null=True, blank=True)
    parent=models.ForeignKey('self',on_delete=models.CASCADE,null=True,blank=True)
    position = models.PositiveIntegerField(default=0)


    def __str__(self):
        return self.name
    




from django.utils.text import slugify
class Product(models.Model):
    name=models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)  # SEO-friendly URL
    category=models.ForeignKey(Category,on_delete=models.CASCADE, related_name='products')
    description=models.TextField()
    image=models.ImageField(upload_to='products/')
    rating=models.DecimalField(max_digits=3,decimal_places=2,default=0.0) # average rating
    review_count = models.PositiveIntegerField(default=0)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    stock=models.PositiveIntegerField()
    create=models.DateTimeField(auto_now_add=True)
    update=models.DateTimeField(auto_now=True)
    def save(self, *args, **kwargs):

        if not self.slug:
            self.slug = slugify(self.name)

        super().save(*args, **kwargs)



    def __str__(self):
        return self.name





class ProductColor(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="colors")
    name = models.CharField(max_length=100)  # e.g., "Rose Pink"

    def __str__(self):
        return f"{self.product.name} - {self.name}"




class Cart(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,related_name="cart")
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Cart of {self.user.username}"
    


class CartItem(models.Model):
    cart=models.ForeignKey(Cart,on_delete=models.CASCADE,related_name="items")
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    color = models.ForeignKey(ProductColor, on_delete=models.SET_NULL, null=True, blank=True)
    quantity = models.PositiveIntegerField(default=1)    
    price = models.DecimalField(max_digits=10, decimal_places=2) 

    
    def __str__(self):
        return f"{self.product.name} ({self.color.name if self.color else ''}) x {self.quantity}"



# import uuid
class Order(models.Model):
    # order_id = models.CharField(max_length=20, unique=True, editable=False)  # new field
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=15)
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    shipping_method = models.CharField(max_length=50)
    payment_method = models.CharField(max_length=50)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    shipping = models.DecimalField(max_digits=10, decimal_places=2)
    gst = models.DecimalField(max_digits=10, decimal_places=2)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    razorpay_payment_id = models.CharField(max_length=200, blank=True, null=True)


    # def save(self, *args, **kwargs):
    #     if not self.order_id:
    #         # generate a short unique ID
    #         self.order_id = str(uuid.uuid4())[:8].upper()
    #     super().save(*args, **kwargs)

    def __str__(self):
        return f"Order #{self.id} by {self.user.username} - Total: ₹{self.total}"






class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    color = models.ForeignKey(ProductColor, on_delete=models.SET_NULL, null=True, blank=True)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)  # snapshot of product price

    def __str__(self):
        return f"{self.product.name} ({self.color.name if self.color else 'No color'}) x {self.quantity}"



# from .models import Product

# class Wishlist(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     product = models.ForeignKey(Product, on_delete=models.CASCADE)
#     added_at = models.DateTimeField(auto_now_add=True)

#     class Meta:
#         unique_together = ('user', 'product')

#     def __str__(self):
#         return f"{self.user.username} - {self.product.name}"