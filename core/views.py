from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from .serializers import SignupSerializer, DocumentUploadSerializer, ChatThreadSerializer, MessageSerializer
from .models import Document, ChatThread, Message
from rest_framework.parsers import MultiPartParser, FormParser
from .services import extract_text_from_file, simple_retriever_answer
User = get_user_model()
@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def signup(request):
    serializer = SignupSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    username = serializer.validated_data['username']
    password = serializer.validated_data['password']
    if User.objects.filter(username=username).exists():
        return Response({'detail': 'username exists'}, status=status.HTTP_400_BAD_REQUEST)
    user = User.objects.create_user(username=username, password=password)
    return Response({'detail': 'user created'}, status=status.HTTP_201_CREATED)
class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.all()
    serializer_class = DocumentUploadSerializer
    permission_classes = [permissions.IsAuthenticated]
    parser_classes = (MultiPartParser, FormParser)
    def get_queryset(self):
        return Document.objects.filter(owner=self.request.user)
    def perform_create(self, serializer):
        doc = serializer.save(owner=self.request.user)
        text = extract_text_from_file(doc.file.path)
        doc.text = text
        doc.save()
class ChatThreadViewSet(viewsets.ModelViewSet):
    serializer_class = ChatThreadSerializer
    permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self):
        return ChatThread.objects.filter(owner=self.request.user).order_by('-updated_at')
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def chat(self, request, pk=None):
        thread = self.get_object()
        user_message = request.data.get('message')
        if not user_message:
            return Response({'detail': 'message is required'}, status=status.HTTP_400_BAD_REQUEST)
        Message.objects.create(thread=thread, role='user', content=user_message)
        answer = simple_retriever_answer(user_message, request.user)
        Message.objects.create(thread=thread, role='assistant', content=answer)
        return Response({'answer': answer})
