from django.db import models
from library.models import Book
from uuid import uuid4



class Member(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    membership_date = models.DateField()

    def __str__(self):
        return self.name



class Cart(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)     
    member = models.OneToOneField(Member, on_delete=models.CASCADE, related_name="cart")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Cart of {self.member.name}"


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name="items")
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.book.title} (x{self.quantity}) in {self.cart.member.name}'s cart"


class Order(models.Model):
    PENDING = "Pending"
    APPROVED = "Approved"
    CANCELLED = "Cancelled"

    STATUS_CHOICES = [
        (PENDING, "Pending"),
        (APPROVED, "Approved"),
        (CANCELLED, "Cancelled"),
    ]

    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="orders")
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=PENDING)

    def __str__(self):
        return f"Order #{self.id} by {self.member.name} [{self.status}]"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.book.title} (x{self.quantity}) in Order #{self.order.id}"


class BorrowRecord(models.Model):
    PENDING = 'Pending'
    BORROWED = 'Borrowed'
    RETURNED = 'Returned'

    STATUS_CHOICES = [
        (PENDING, 'Pending'),
        (BORROWED, 'Borrowed'),
        (RETURNED, 'Returned'),
    ]

    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    borrow_date = models.DateField()
    return_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=PENDING)

    def __str__(self):
        return f"{self.member.name} borrowed {self.book.title} [{self.status}]"
