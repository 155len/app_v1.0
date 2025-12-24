from rest_framework import serializers
from .models import Dish

class DishSerializer(serializers.ModelSerializer):
    image_url = serializers.ReadOnlyField()
    
    class Meta:
        model = Dish
        fields = ['id', 'name', 'category', 'price', 'image', 'image_url', 'add_by', 'is_custom', 'create_time']
        read_only_fields = ['id', 'add_by', 'create_time']

class DishUploadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dish
        fields = ['name', 'category', 'price', 'image']
    
    def create(self, validated_data):
        validated_data['add_by'] = self.context['request'].user
        return super().create(validated_data)
