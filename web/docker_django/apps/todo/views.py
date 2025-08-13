from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods
from .models import Item
from redis import Redis


try:
    redis = Redis(host='redis', port=6379)
    # lightweight ping to ensure availability at import time (optional)
    redis.ping()
except Exception:
    redis = None


@require_http_methods(["GET", "POST"])
def home(request):
    if request.method == "POST":
        item_text = request.POST.get("item_text", "").strip()
        if item_text:
            Item.objects.create(text=item_text)
        return redirect("todo:home")

    try:
        counter = redis.incr("page_views") if redis else 0
    except Exception:
        counter = 0
    items = Item.objects.all()
    context = {
        "counter": counter,
        "items": items,
    }
    return render(request, 'home.html', context)