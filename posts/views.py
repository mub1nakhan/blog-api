from django.shortcuts import render
from rest_framework import viewsets
from posts.serializers import PostSeralizer, CategorySerializer
from posts.models import Post, Category
from rest_framework.permissions import IsAuthenticatedOrReadOnly


class PostViewset(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSeralizer
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
    
    
class CategoryViewset(viewsets.ModelViewSet):
    queryset = Category.objects.filter(parent__isnull=True)
    serializer_class = CategorySerializer
    # permission_classes = [IsAuthenticatedOrReadOnly]