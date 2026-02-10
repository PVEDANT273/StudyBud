from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Topic(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Room(models.Model):
    host = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    topic = models.ForeignKey(Topic, on_delete=models.SET_NULL, null=True) #what means that we delete the topic, this room that belongs to that particular topic will have no topic and for that we have to set the null parameter to be true
    name = models.CharField(max_length=200)
    description = models.TextField(null=True, blank=True)
    participants = models.ManyToManyField(User, related_name='participants', blank=True) # at 3:18:00
    updated = models.DateTimeField(auto_now = True)
    created = models.DateTimeField(auto_now_add=True) # Difference between them is this only saves the timestamps on created the instance and not on saving

    class Meta:
        ordering = ['-updated', '-created'] # this gonna display the recently updated and created as top, if you want that at bottom, just remove the dash

    def __str__(self):
        return self.name 
    
class Message(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE) #dELETE THE MESSAGE WHEN THE ROOM IS DELETED
    body = models.TextField()
    updated = models.DateTimeField(auto_now = True)
    created = models.DateTimeField(auto_now_add=True) # Difference between them is this only saves the timestamps on created the instance and not on saving

    class Meta:
        ordering = ['-updated', '-created'] # this gonna display the recently updated and created as top, if you want that at bottom, just remove the dash

    def __str__(self):
        return self.body[:50]

