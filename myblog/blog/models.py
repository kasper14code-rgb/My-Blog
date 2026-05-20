from django.db import models
from ckeditor.fields import RichTextField

# Create your models here.
class Blog(models.Model):
    title = models.CharField(max_length=200)
    image = models.CharField(max_length=2050)
    content = RichTextField()
    description = models.CharField(max_length=300)
    date = models.DateTimeField(auto_now_add=True)
    like = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title
    
class Comment(models.Model):
    post = models.ForeignKey(Blog,related_name='comments',on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)
    name = models.CharField(max_length=300)
    email = models.CharField()
    body = models.TextField()
    