import json
import os

from django.conf import settings
from django.shortcuts import render
from django.http import JsonResponse


# ---------- Helper functions ----------

def _load_places():
    """
    Load data from data/guards.json.
    Returns a list of items, or [] if error.
    """
    json_path = os.path.join(settings.BASE_DIR, "data", "guards.json")
    try:
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
            return []
    except Exception as e:
        print("Error loading JSON:", e)
        return []


def _filter_places(items, q: str):
    """
    Filter list of items by query string q.
    Search is done on name + address + notes (case-insensitive).
    """
    q = (q or "").strip().lower()
    if not q:
        return items

    filtered = []
    for item in items:
        name = str(item.get("name", ""))
        address = str(item.get("address", ""))
        notes = str(item.get("notes", ""))

        text = f"{name} {address} {notes}".lower()
        if q in text:
            filtered.append(item)

    return filtered


# ---------- HTML view (template with map) ----------

def search_places_local(request):
    """
    Render an HTML page with search results + map.
    """
    q = request.GET.get("q", "").strip()
    items = _load_places()
    results = _filter_places(items, q)

    return render(request, "search_places_local.html", {
        "query": q,
        "results": results,
    })


# ---------- JSON API view ----------

def search_places_local_api(request):
    """
    Return JSON results for frontend apps (React, mobile, etc.).
    """
    q = request.GET.get("q", "").strip()
    items = _load_places()
    results = _filter_places(items, q)

    return JsonResponse({
        "query": q,
        "count": len(results),
        "results": results,
    })
