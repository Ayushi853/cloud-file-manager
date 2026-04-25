from django.urls import path
from .views import upload_file, download_file, delete_file

urlpatterns = [
    path('download/<int:file_id>/', download_file),
    path('', upload_file, name='upload'),
    path('delete/<int:file_id>/', delete_file),
]