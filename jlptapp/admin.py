from django.contrib import admin
from .models import  MessagePost
# ----------------------------
# MessagePost Admin
# ----------------------------
# MessagePost admin
@admin.register(MessagePost)
class MessagePostAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'subject', 'created_at')
    list_display_links = ('id', 'title')
    search_fields = ('title', 'subject', 'message', 'name', 'email')
    list_filter = ('created_at',)
    ordering = ('-created_at',)
