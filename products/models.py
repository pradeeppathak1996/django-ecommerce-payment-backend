from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.FloatField() 
    stock = models.IntegerField()
    category = models.CharField(max_length=50)
    image = models.ImageField(upload_to='products/' , null=True, blank=True)

    def __str__(self):
        return self.name