from django.urls import path
from . import views

urlpatterns = [
    # /tools/ → show search page
    path("", views.search_places_local, name="search_places_local_home"),

    # additional route (optional)
    path("places/local/", views.search_places_local, name="search_places_local"),

    # JSON API
    path("api/places/local/", views.search_places_local_api, name="search_places_local_api"),
]
