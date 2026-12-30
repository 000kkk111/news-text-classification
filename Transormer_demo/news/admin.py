from django.contrib import admin
from .models import News, Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'author', 'source', 'publish_time')
    list_filter = ('category', 'publish_time')
    search_fields = ('title', 'content', 'author', 'source')
    date_hierarchy = 'publish_time'
    ordering = ('-publish_time',)
