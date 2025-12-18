from django.urls import path
from . import api_views

urlpatterns = [
    path("guards/", api_views.guard_list, name="guard_list_api"),
    path("guards/<int:pk>/", api_views.guard_detail, name="guard_detail_api"),
]
