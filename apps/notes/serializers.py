# определяет сериализаторы для модели Note

from rest_framework import serializers
from django.utils.html import escape
from .models import Note    # .models - зничит с нынешней директории
                            # импортируем модель заметок

class NoteSerializer(serializers.ModelSerializer):
    # базовый сериализатор для модели Note

    class Meta:
        model = Note

        # поля, которые будут задействованы в сериализаторе
        fields = ['id', 'title', 'content', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_title(self, value): # value - то, что захотел ввести чел
        if not value.strip():
            raise serializers.ValidationError('Заголовок не может быть пустым')
        return escape(value.strip())
    
    def validate_content(self, value):
        if not value.strip():
            raise serializers.ValidationError('Содержание не может быть пустым')
        return escape(value.strip())
    

class NoteCreateSerializer(NoteSerializer):
    pass


class NoteUpdateSerializer(NoteSerializer):
    # этот сериализатор делает поля для обновления заметок необязательными
    title = serializers.CharField(required=False)
    content = serializers.CharField(required=False)

    # если человек хочет обновить заметку, то теперь
    # title и content необязательные.

    # то есть если в class Meta что-то в эти поля писать было обязательно,
    # теперь эти поля стали необязательными, и пользователь может изменить
    # например только title

    # для этого и нужен сериализатор - чтобы настроить возможности
    # взаимодействия с моделями



