from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Note

# they handle validating data and creating/updating objects
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "password"]
        extra_kwargs = {"password": {"write_only": True}} # this makes it so that no one can read the password since we don't want them to :D

    def create(self, validated_data): # validated data is data that have already passed all checks of serializer that looks for valid username, id, and password
        user = User.objects.create_user(**validated_data) # that ** will split up key arguments and pass them from dictionary 
        return user
    
class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
        fields = ["id", "title", "content", "created_at", "author"]
        extra_kwargs = {"author": {"read_only": True}} # we should be able to read but not the author
        