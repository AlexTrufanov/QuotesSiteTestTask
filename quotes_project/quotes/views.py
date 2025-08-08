import random
from django.shortcuts import render, get_object_or_404, redirect
from .models import Quote
from .forms import QuoteForm

def random_quote(request):
    quotes = list(Quote.objects.all())
    if not quotes:
        return render(request, 'quotes/random.html', {'quote': None})

    weights = [q.weight for q in quotes]
    quote = random.choices(quotes, weights=weights)[0]

    quote.views += 1
    quote.save()

    return render(request, 'quotes/random.html', {'quote': quote})

def add_quote(request):
    if request.method == 'POST':
        form = QuoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('random_quote')
    else:
        form = QuoteForm()
    return render(request, 'quotes/add.html', {'form': form})

def like_quote(request, quote_id):
    quote = get_object_or_404(Quote, id=quote_id)
    quote.likes += 1
    quote.save()
    return redirect('random_quote')

def dislike_quote(request, quote_id):
    quote = get_object_or_404(Quote, id=quote_id)
    quote.dislikes += 1
    quote.save()
    return redirect('random_quote')

def top_quotes(request):
    top = Quote.objects.all().order_by('-likes')[:10]
    return render(request, 'quotes/top.html', {'quotes': top})