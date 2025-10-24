from django.contrib import admin
from .models import Document, ChatThread, Message
admin.site.register(Document)
admin.site.register(ChatThread)
admin.site.register(Message)
