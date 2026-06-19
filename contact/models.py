from django.db import models

# Create your models here.
class Contact(models.Model):
    firstName=models.CharField(max_length=150)
    lastName=models.CharField(max_length=150)
    email=models.EmailField()
    phone=models.TextField()
    message=models.TextField()

    def __str__(self):
        return self.firstName