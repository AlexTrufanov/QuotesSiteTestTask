from django.contrib import admin
from .models import Quote


@admin.register(Quote)
class QuoteAdmin(admin.ModelAdmin):
    list_display = ('text_short', 'source', 'weight', 'views', 'likes', 'dislikes')
    list_editable = ('weight',)
    search_fields = ('text', 'source')

    def text_short(self, obj):
        return obj.text[:50] + "..."

    text_short.short_description = "Цитата"


from django.contrib import admin

# Register your models here.
