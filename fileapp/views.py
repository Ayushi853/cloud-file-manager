from django.shortcuts import render, redirect
from .models import FileMeta
from django.http import FileResponse

def delete_file(request, file_id):
    file = FileMeta.objects.get(id=file_id)
    file.delete()
    return redirect('/')

def download_file(request, file_id):
    file = FileMeta.objects.get(id=file_id)
    return FileResponse(file.file.open(), as_attachment=True)

def upload_file(request):
    if request.method == 'POST':
        file = request.FILES['file']
        
        FileMeta.objects.create(
            file=file,
            name=file.name,
            size=file.size,
            file_type=file.content_type
        )
        return redirect('/')
    
    files = FileMeta.objects.all()
    return render(request, 'index.html', {'files': files})