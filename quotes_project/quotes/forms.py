from django import forms
from .models import Quote

class QuoteForm(forms.ModelForm):
    class Meta:
        model = Quote
        fields = ['text', 'source', 'weight']
        widgets = {
            'text': forms.Textarea(attrs={'rows': 3}),
        }

    def clean_text(self):
        text = self.cleaned_data['text'].strip()
        if Quote.objects.filter(text=text).exists():
            raise forms.ValidationError("Цитата уже существует.")
        return text

    def clean_source(self):
        source = self.cleaned_data['source'].strip()
        if Quote.objects.filter(source=source).count() >= 3:
            raise forms.ValidationError(f"Нельзя добавить больше 3 цитат из '{source}'.")
        return source