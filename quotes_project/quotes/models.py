from django.db import models


class Quote(models.Model):
    text = models.TextField(unique=True)  # запрет дубликатов
    source = models.CharField(max_length=100, help_text="Фильм, книга и т.д.")
    weight = models.PositiveIntegerField(default=1, help_text="Чем выше — тем чаще появляется")
    views = models.PositiveIntegerField(default=0)
    likes = models.PositiveIntegerField(default=0)
    dislikes = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Цитата"
        verbose_name_plural = "Цитаты"
        ordering = ['-likes']

    def __str__(self):
        return f'"{self.text[:30]}..." — {self.source}'


from django.db import models

# Create your models here.
