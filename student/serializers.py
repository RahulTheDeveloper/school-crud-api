from rest_framework import serializers
from .models import Student

class ListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['name']

class PostSerializers(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['name']  

class PatchSerializers(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'             

class DeleteSerializers(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'            