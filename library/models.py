from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=100)
    biography = models.TextField()

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)  

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    isbn = models.CharField(max_length=20)
    image = models.ImageField(upload_to="products/images/", blank=True, null=True)  
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
   
    

    def __str__(self):
        return self.title


class Review(models.Model):

    book= models.ForeignKey(Book,on_delete=models.CASCADE)
    name=models.CharField(max_length=255)
    comment = models.TextField()      
