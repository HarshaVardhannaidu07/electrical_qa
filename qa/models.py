from django.db import models
from django.contrib.auth.models import User


class Question(models.Model):
    """Store user questions about electrical machines."""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    question_text = models.TextField()
    category = models.CharField(max_length=100, default='General')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}: {self.question_text[:50]}"


class Answer(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='answers') 
    answer_text = models.TextField()
    source = models.CharField(max_length=100, default='AI Assistant')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Answer to: {self.question.question_text[:50]}"

