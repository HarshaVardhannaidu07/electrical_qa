"""
Admin configuration for Q&A models.
"""
from django.contrib import admin
from .models import Question, Answer


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    """Admin interface for Question model."""
    list_display = ['id', 'user', 'question_text_short', 'category', 'created_at']
    list_filter = ['category', 'created_at']
    search_fields = ['question_text', 'user__username']
    date_hierarchy = 'created_at'
    
    def question_text_short(self, obj):
        """Display shortened question text."""
        return obj.question_text[:50] + '...' if len(obj.question_text) > 50 else obj.question_text
    question_text_short.short_description = 'Question'


@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    """Admin interface for Answer model."""
    list_display = ['id', 'question_short', 'source', 'created_at']
    list_filter = ['source', 'created_at']
    search_fields = ['answer_text', 'question__question_text']
    date_hierarchy = 'created_at'
    
    def question_short(self, obj):
        """Display shortened question text."""
        return obj.question.question_text[:40] + '...'
    question_short.short_description = 'Related Question'
