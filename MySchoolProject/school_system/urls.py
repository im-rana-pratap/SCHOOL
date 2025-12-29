from django.contrib import admin
from django.urls import path
from results.views import search_result

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', search_result, name='search_result'), # यह होमपेज बन जाएगा
]