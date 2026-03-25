from django.db import models

# Create your models here.
class Author(models.Model):
    name =  models.CharField(max_length=100)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Book(models.Model):
    tittle = models.CharField(max_length=200)
    bio = models.TextField(blank=True)
    author = models.ForeignKey(Author, related_name='books', on_delete=models.CASCADE)
    published_date = models.DateField()

    def __str__(self):
        return self.title