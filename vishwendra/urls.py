from django.contrib import admin
from django.urls import path, include
from vishwendra import views

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.HomePage, name="home"),
    path("about/", views.about),
    path("guard/", views.guard),
    path("blog/", views.blog),
    path("service/", views.service),
    path("single/", views.single),
    path("contact/", views.contact, name="contact"),    
    path('tools/', include('tools.urls')),
    path('', include('ourservice.urls')),
    path("api/", include("ourservice.api_urls")),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
