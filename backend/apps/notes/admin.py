# настраивает админку под работу с нашими моделями

from django.contrib import admin
from .models import Note

# самый модный способ - регистрация через декораторы

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    # настройка админ-панели для модели Note
    list_display = ['title', 'created_at', 'updated_at']
    list_filter = ['created_at', 'updated_at']
    search_fields = ['title', 'content']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (   # группировка полей в админке
        ('Основная информация', {
            'fields': ('title', 'content')
        }),
        ('Временные метки', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
