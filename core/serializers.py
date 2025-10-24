from rest_framework import serializers
from .models import Document, ChatThread, Message
from django.contrib.auth import get_user_model
User = get_user_model()
class SignupSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)
class DocumentUploadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = ('id', 'filename', 'file', 'uploaded_at', 'text')
        read_only_fields = ('id', 'uploaded_at', 'text')
class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = ('id', 'role', 'content', 'created_at')
class ChatThreadSerializer(serializers.ModelSerializer):
    messages = MessageSerializer(many=True, read_only=True)
    class Meta:
        model = ChatThread
        fields = ('id', 'title', 'created_at', 'updated_at', 'messages')
