from django.db import models

# Create your models here.

class Todo(models.Model):
    title = models.CharField(max_length=200, blank=True, null= True)
    describtion = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to="images",blank=True,null=True)
    creat_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title