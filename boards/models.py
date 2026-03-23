from django.db import models
from django.contrib.auth.models import User
from django.utils.text import Truncator


# Create your models here.
class Board(models.Model):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField()

    
    def __str__(self):
        return self.name
 
    def get_posts_count(self):
        return Post.objects.filter(topic__board = self).count()
    
    def get_last_post(self):
        return Post.objects.filter(topic__board = self).order_by('-created_at').first()
    
class Topic(models.Model):
    subject = models.CharField(max_length=255)
    board = models.ForeignKey(Board, on_delete=models.CASCADE, related_name='topics')
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='topics')
    created_at = models.DateTimeField(auto_now_add=True)
    views = models.PositiveIntegerField(default=0)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='updated_topics', null=True)
    updated_at = models.DateTimeField(null=True)
    
    def __str__(self):
        return self.subject
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['board', 'created_at']),
        ]
    
class Post(models.Model):
    message = models.TextField()
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='posts')
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    created_at = models.DateTimeField(auto_now_add=True)      
    
    def __str__(self):
        truncated_message = Truncator(self.message)
        return truncated_message.chars(30)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['topic', 'created_at']),
        ]
