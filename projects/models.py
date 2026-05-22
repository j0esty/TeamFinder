from django.db import models
from django.conf import settings

class Project(models.Model):
    """
    Модель карточки пет-проекта.
    Хранит информацию о проекте, его статусе и участниках.
    """
    
    # Доступные статусы для выпадающего списка
    STATUS_VARIANTS = [
        ("open", "Открыт для участников"),
        ("closed", "Проект завершен")
    ]

    # Основная информация
    name = models.CharField(
        max_length=200, 
        verbose_name="Название проекта"
    )
    description = models.TextField(
        blank=True, 
        null=True, 
        verbose_name="Описание проекта"
    )
    
    # Автор проекта (связь с кастомным юзером)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name='owned_projects',
        verbose_name="Автор"
    )
    
    # Технические поля
    created_at = models.DateTimeField(
        auto_now_add=True, 
        verbose_name="Дата публикации"
    )
    github_url = models.URLField(
        blank=True, 
        null=True, 
        verbose_name="Ссылка на GitHub"
    )
    status = models.CharField(
        max_length=6, 
        choices=STATUS_VARIANTS, 
        default='open',
        verbose_name="Текущий статус"
    )
    
    # Команда (участники проекта)
    participants = models.ManyToManyField(
        settings.AUTH_USER_MODEL, 
        blank=True, 
        related_name='participated_projects',
        verbose_name="Команда проекта"
    )

    class Meta:
        verbose_name = "Проект"
        verbose_name_plural = "Проекты"
        # Сортируем от новых к старым на уровне базы
        ordering = ['-created_at']

    def __str__(self):
        # В админке проект будет отображаться как "Название (Автор)"
        return f"{self.name} ({self.owner.email})"