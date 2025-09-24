from rest_framework import serializers
from .models import Author, Category, Book,Review

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ['id', 'name', 'biography']

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description']

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'isbn', 'image', 'category']


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review     
        fields =['id','book','name','comment']   

