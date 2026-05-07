from django.db import models
from users.models import MyUser
from django.utils.text import slugify


class Category(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    parent = models.ForeignKey('self',on_delete=models.SET_NULL, blank=True, null=True, related_name='subcategories')
    
    
    @property
    def sub_count(self):
        return self.subcategories.count()
    
    
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        return super().save()
    
    def __str__(self):
        return self.title
    
    
    

class Post(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    content = models.TextField()
    author = models.ForeignKey(MyUser, on_delete=models.CASCADE, related_name='posts')
    is_public = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    
    def __str__(self):
        return self.title
    
    
    