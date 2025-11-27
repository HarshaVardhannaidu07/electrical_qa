"""
REST API views for Q&A application.
"""
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.models import User
from .models import Question, Answer
from .serializers import (
    RegisterSerializer, UserSerializer, 
    QuestionSerializer, QuestionCreateSerializer, AnswerSerializer
)
from .gemini_service import get_electrical_answer


@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    """Register a new user and return JWT tokens."""
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        refresh = RefreshToken.for_user(user)
        return Response({
            'user': UserSerializer(user).data,
            'tokens': {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def current_user(request):
    """Get current authenticated user."""
    serializer = UserSerializer(request.user)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_questions(request):
    """Get all questions for the current user."""
    questions = Question.objects.filter(user=request.user).order_by('-created_at')
    serializer = QuestionSerializer(questions, many=True)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_question(request):
    """Create a new question and generate AI answer."""
    serializer = QuestionCreateSerializer(data=request.data)
    
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    # Save question
    question = serializer.save(user=request.user)
    print(f"✅ Question created: ID={question.id}")
    
    try:
        # Generate AI answer
        print(f"🤖 Generating answer for: {question.question_text[:50]}...")
        answer_text = get_electrical_answer(question.question_text)
        print(f"✅ Answer generated: {len(answer_text)} characters")
        
        # Save answer
        answer = Answer.objects.create(
            question=question,
            answer_text=answer_text,
            source='Gemini 2.5 Flash'
        )
        print(f"✅ Answer saved: ID={answer.id}")
        
    except Exception as e:
        print(f"❌ Error generating/saving answer: {str(e)}")
        # Continue even if answer fails
    
    # Return question with answer
    response_serializer = QuestionSerializer(question)
    return Response(response_serializer.data, status=status.HTTP_201_CREATED)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def question_detail(request, question_id):
    """Get a specific question with its answer."""
    try:
        question = Question.objects.get(id=question_id, user=request.user)
        serializer = QuestionSerializer(question)
        return Response(serializer.data)
    except Question.DoesNotExist:
        return Response(
            {'error': 'Question not found'}, 
            status=status.HTTP_404_NOT_FOUND
        )
