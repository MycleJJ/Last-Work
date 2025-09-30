from django.contrib import admin
from .models import Category, Topic, Post

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'order', 'description_short']
    list_editable = ['order']
    search_fields = ['name', 'description']
    ordering = ['order', 'name']
    
    def description_short(self, obj):
        return obj.description[:50] + '...' if len(obj.description) > 50 else obj.description
    description_short.short_description = 'Описание'

@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'created_at', 'is_pinned', 'is_closed', 'views']
    list_filter = ['category', 'is_pinned', 'is_closed', 'created_at']
    search_fields = ['title', 'content']
    list_editable = ['is_pinned', 'is_closed']
    readonly_fields = ['views', 'created_at', 'updated_at']
    date_hierarchy = 'created_at'

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['topic', 'author', 'created_at_short', 'content_short']
    list_filter = ['created_at', 'author']
    search_fields = ['content', 'topic__title']
    readonly_fields = ['created_at', 'updated_at']
    
    def created_at_short(self, obj):
        return obj.created_at.strftime('%d.%m.%Y %H:%M')
    created_at_short.short_description = 'Создано'
    
    def content_short(self, obj):
        return obj.content[:100] + '...' if len(obj.content) > 100 else obj.content
    content_short.short_description = 'Сообщение'
# Register your models here.
