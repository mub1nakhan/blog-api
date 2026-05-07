from rest_framework import serializers
from posts.models import Post, Category


class PostSeralizer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source='author.username')
    
    class Meta:
        model = Post
        fields = "__all__"
        



class SubCategorySerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Category
        fields = ['id', 'title', 'slug']




class CategorySerializer(serializers.ModelSerializer):
    
    subcategory = serializers.ReadOnlyField(source='title')
    
    class Meta:
        model = Category
        fields = '__all__'
        
        
    def get_subcategories(self, obj):
        subcategories = obj.subcategories.all()
        if subcategories.exists():
            return SubCategorySerializer(subcategories, many=True).data
        return[]