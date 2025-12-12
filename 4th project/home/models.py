from django.db import models

# Create your models here.
class loginPage(models.Model):
    name=models.CharField(max_length=20)
    email=models.EmailField()
    address=models.TextField()
    phonenumber=models.IntegerField()
    password=models.IntegerField()
    
    def __str__(self)->str:
        return self.name