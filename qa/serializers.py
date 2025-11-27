"""
Serializers for Q&A API.
Handles serialization of User, Question, and Answer models.
"""
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Question, Answer


class UserSerializer(serializers.ModelSerializer):
    """Serializer for User model."""
    class Meta:
        model = User
        fields = ['id', 'username', 'email']


class RegisterSerializer(serializers.ModelSerializer):
    """Serializer for user registration."""
    password = serializers.CharField(write_only=True, min_length=8)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password']
    
    def create(self, validated_data):
        """Create a new user with encrypted password."""
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )
        return user


class AnswerSerializer(serializers.ModelSerializer):
    """Serializer for Answer model."""
    class Meta:
        model = Answer
        fields = ['id', 'answer_text', 'source', 'created_at']
        read_only_fields = ['created_at']


class QuestionSerializer(serializers.ModelSerializer):
    """Serializer for Question model with nested answer."""
    user = UserSerializer(read_only=True)
    answer = serializers.SerializerMethodField()
    
    class Meta:
        model = Question
        fields = ['id', 'user', 'question_text', 'category', 'created_at', 'answer']
        read_only_fields = ['user', 'created_at']
    
    def get_answer(self, obj):
        """Get the first answer for this question."""
        try:
            # Try using answers (related_name)
            answer = obj.answers.first()
            if answer:
                return AnswerSerializer(answer).data
            
            # Fallback: try direct query
            answer = Answer.objects.filter(question=obj).first()
            if answer:
                return AnswerSerializer(answer).data
            
            return None
        except Exception as e:
            print(f"Error getting answer: {str(e)}")  # DEBUG
            return None



class QuestionCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating questions (no nested data)."""
    class Meta:
        model = Question
        fields = ['question_text', 'category']
    
    def validate_question_text(self, value):
        """Validate question text is not empty."""
        if not value.strip():
            raise serializers.ValidationError("Question text cannot be empty.")
        return value.strip()
