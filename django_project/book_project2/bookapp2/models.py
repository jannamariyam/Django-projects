from django.db import models

# Create your models here.

class Author(models.Model):
    name = models.CharField(max_length=200,null=True)

    def __str__(self):
        return'{}'.format(self.name)


class Book(models.Model):
    title = models.CharField(max_length=200)
    price = models.IntegerField()
    author = models.ForeignKey(Author, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return'{}'.format(self.title)

