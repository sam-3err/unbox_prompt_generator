from django.db import models
from django.utils import timezone 
# Create your models here.
class user(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(unique=True, max_length=254)
    register_at=models.DateField(default=timezone.now)

class Prompt(models.Model):
    text=models.TextField(unique=True)

class userprompt(models.Model):
    user=models.ForeignKey(user,on_delete=models.CASCADE)
    prompt=models.ForeignKey(Prompt,on_delete=models.CASCADE)
    week_number=models.IntegerField()
    registered_at=models.DateField(default=timezone.now)