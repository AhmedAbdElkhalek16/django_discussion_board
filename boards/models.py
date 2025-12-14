from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Board(models.Model):
    name=models.CharField(max_length=40,unique=True)
    description= models.CharField(max_length=100)
    
    def __str__(self):
        return self.name
    
    
    
class Topic(models.Model):
    subject=models.CharField(max_length=200)
    board= models.ForeignKey(Board,related_name='topics',on_delete=models.CASCADE)
    created_by=models.ForeignKey(User,related_name='topics',on_delete=models.CASCADE)
    created_dt=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.subject
    

class Post(models.Model):
    message=models.TextField(max_length=2000)
    topic= models.ForeignKey(Topic,related_name='posts',on_delete=models.CASCADE)
    created_by=models.ForeignKey(User,related_name='posts',on_delete=models.CASCADE)
    created_dt=models.DateTimeField(auto_now_add=True)
    