from django.db import models

# Create your models here.
class Author(models.Model):

    name = models.CharField(max_length=50)
    firtName = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.prenom} {self.nom}"


class Book(models.Model):

    title = models.CharField(max_length=50)
    publish_year = models.IntegerField(min=0)

    author = models.ForeignKey(
        Author,
        on_delete=models.CASCADE,
        related_name="livres"
    )

    def __str__(self):
        return "" + self.title

class Reader(models.Model):

    name = models.CharField(max_length=50)

    readBook = models.ManyToManyField(
        Book, 
        related_name="readers",
        blank=True)

    def __str__(self):
        return self.name