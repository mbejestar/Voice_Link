from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import render

def home(request):
    return render(request, "home.html")

urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('complaints/', include('complaints.urls')),
    path('accounts/', include('accounts.urls')),
    path('accounts/', include('django.contrib.auth.urls')),
] + static(settings.Media_URL if hasattr(settings,'Media_URL') else settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
