from django.contrib import admin
from .models import News

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('title', 'woreda', 'category', 'author', 'created_at')
    list_filter = ('woreda', 'category', 'author')
    search_fields = ('title', 'content')