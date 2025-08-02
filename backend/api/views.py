from django.shortcuts import render
from django.contrib.auth.models import User
from rest_framework import generics
from .serializers import UserSerializer, NoteSerializer
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import Note

# Create your views here.
# side note for me here: views are used to where we take in request and then output a response

class NoteListCreate(generics.ListCreateAPIView): # list all the notes user created or creates a note
    serializer_class = NoteSerializer
    permission_classes = [IsAuthenticated] # must be authenticated and must pass in JWT token (I think)

    def get_queryset(self):
        user = self.request.user # get user that is actually authenticated and is actually interacting with this route
        return Note.objects.filter(author=user)
    
    def perform_create(self, serializer): # override create
        if serializer.is_valid():
            serializer.save(author=self.request.user)
        else:
            print(serializer.errors)

class NoteDelete(generics.DestroyAPIView):
    serializer_class = NoteSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user # get user that is actually authenticated and is actually interacting with this route
        return Note.objects.filter(author=user)

class CreateUserView(generics.CreateAPIView): # generics handles POST requests to create new objects automatically
    queryset = User.objects.all() # looking at all User objects to make sure we don't create existing user
    serializer_class = UserSerializer # what kind of data
    permission_classes = [AllowAny] # allows anyone that can call this even if not authenticated to create new user
