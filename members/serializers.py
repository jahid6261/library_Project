from rest_framework import serializers
from .models import Member, Cart, CartItem, Order, OrderItem, BorrowRecord

class MemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = Member
        fields = ['id', 'name', 'email', 'membership_date']

class CartItemSerializer(serializers.ModelSerializer):
   
    class Meta:
        model = CartItem
        fields = ['id', 'cart', 'book', 'quantity', 'added_at']
class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True,) 
    class Meta:
        model = Cart
        fields = ['id', 'member', 'created_at','items']



class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['id', 'member', 'created_at', 'status']

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['id', 'order', 'book', 'quantity', 'added_at']

class BorrowRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = BorrowRecord
        fields = ['id', 'book', 'member', 'borrow_date', 'return_date', 'status']
