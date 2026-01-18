"""
Настройки административной панели для приложения projects.

Модуль регистрирует модели в Django-admin следующие модели:
    - ProductImageInLine - Табличное добавление/редактирование ProductImage
    - ProjectsAdmin - Конфигурация отображения модели Project в админке
"""
from django.contrib import admin
from django.utils.html import format_html

from .models import ProjectImage, Projects


class ProductImageInLine(admin.TabularInline):
    """
    Inline-класс для отображения и редактирования связанных изображений проекта
    в административной панели Django.

    Позволяет добавлять, изменять и сортировать изображения через поле `order`
    непосредственно на странице редактирования объекта Project.
    """
    model = ProjectImage
    extra = 1
    fields = ('image', 'order')


@admin.register(Projects)
class ProjectsAdmin(admin.ModelAdmin):
    """
    Класс наследуется от ModelAdmin и служит для
    отображения полей модели Projects.
    """
    list_display = (
        'title',
        'created_at',
        'is_published',
        'preview',
        'short_description'
    )
    list_filter = ('is_published',)
    search_fields = ('title', )
    list_editable = ('is_published',)
    ordering = ('-created_at', )

    readonly_fields = ('created_at', 'preview')

    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'description')
        }),
        ('Изображение', {
            'fields': ('image', 'preview')
        }),
        ('Публикация', {
            'fields': ('is_published', 'created_at')
        }
        )
    )
    inlines = [ProductImageInLine]

    @admin.display(description='Описание')
    def short_description(self, obj):
        return obj.description[:50] + "..." if obj.description else '_'

    @admin.display(description='Превью')
    def preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="height: 60px; border-radius: 6px;" />',
                obj.image.url
            )
        return '—'
