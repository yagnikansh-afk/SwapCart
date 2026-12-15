from django.db import models
from django.utils.safestring import mark_safe


class User(models.Model):
    name = models.CharField(max_length=60)
    email = models.EmailField()
    password = models.CharField(max_length=60)
    dateJoined = models.DateTimeField(auto_now=True)
    image = models.ImageField(upload_to="Users")
    timestamp = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    def UserImage(self):
        return mark_safe('<img src={} width="100px">'.format(self.image.url))


class Country(models.Model):
    name = models.CharField(max_length=60)

    def __str__(self):
        return self.name


class State(models.Model):
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    name = models.CharField(max_length=60)

    def __str__(self):
        return self.name


class City(models.Model):
    state = models.ForeignKey(State, on_delete=models.CASCADE)
    name = models.CharField(max_length=60)

    def __str__(self):
        return self.name


class UserProfile(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    dob = models.DateField()
    address = models.TextField()
    phoneNo = models.CharField(max_length=10)
    image = models.ImageField(upload_to="UserProfiles")

    def UserProfileImage(self):
        return mark_safe('<img src={} width="100px">'.format(self.image.url))

    def __str__(self):
        return self.user.name


class ItemCategory(models.Model):
    catName = models.CharField(max_length=60)

    def __str__(self):
        return self.catName


class Item(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField()
    category = models.ForeignKey(
        ItemCategory,
        on_delete=models.CASCADE
    )
    price = models.FloatField()
    condition = models.CharField(
        max_length=60,
        choices=[
            ("new", "New"),
            ("used", "Used"),
            ("refurbished", "Refurbished")
        ]
    )
    uploadDate = models.DateField()
    image = models.ImageField(upload_to="Items")
    timestamp = models.DateTimeField(auto_now=True)

    def ItemImage(self):
        return mark_safe('<img src={} width="100px">'.format(self.image.url))

    def __str__(self):
        return self.name


class ProductCart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    item = models.ForeignKey(
        Item,
        on_delete=models.CASCADE
    )
    price = models.FloatField()
    quantity = models.IntegerField()
    orderId = models.CharField(max_length=100)
    orderStatus = models.CharField(
        max_length=60,
        choices=[
            ("pending", "Pending"),
            ("confirmed", "Confirmed"),
            ("cancelled", "Cancelled")
        ]
    )
    timestamp = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.orderId


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    item = models.ForeignKey(
        Item,
        on_delete=models.CASCADE
    )
    quantity = models.IntegerField()
    totalPrice = models.FloatField()
    orderDate = models.DateField()
    shippingAddress = models.ForeignKey(
        UserProfile,
        on_delete=models.CASCADE
    )
    deliveryDate = models.DateField()
    status = models.CharField(
        max_length=60,
        choices=[
            ("pending", "Pending"),
            ("shipped", "Shipped"),
            ("delivered", "Delivered")
        ],
        default="pending"
    )
    timestamp = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Order #{self.id}"


class Payment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE
    )
    amount = models.FloatField()
    paymentMode = models.CharField(
        max_length=60,
        choices=[
            ("credit_card", "Credit Card"),
            ("debit_card", "Debit Card"),
            ("paypal", "PayPal"),
            ("other", "Other")
        ]
    )
    paymentStatus = models.CharField(
        max_length=60,
        choices=[
            ("pending", "Pending"),
            ("completed", "Completed"),
            ("failed", "Failed")
        ],
        default="pending"
    )
    paymentDate = models.DateField()
    timestamp = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.order.id}"


class Feedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    item = models.ForeignKey(
        Item,
        on_delete=models.CASCADE
    )
    rating = models.IntegerField()
    comment = models.TextField()
    reviewDate = models.DateField()
    timestamp = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.name} - {self.rating}"


class ContactUs(models.Model):
    name = models.CharField(max_length=60)
    email = models.EmailField()
    subject = models.CharField(max_length=100)
    message = models.TextField()
    phone = models.CharField(max_length=10)
    createdAt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name