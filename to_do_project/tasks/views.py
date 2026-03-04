from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from .models import Task

# 2 и 3
def index(request):
    sort = request.GET.get('sort')

    if sort == 'new':
        task_list = Task.objects.order_by('-created_at')
    elif sort == 'old':
        task_list = Task.objects.order_by('created_at')
    else:
        task_list = Task.objects.all()

    paginator = Paginator(task_list, 5) 
    page_number = request.GET.get('page')
    tasks = paginator.get_page(page_number)

    return render(request, 'tasks/index.html', {'tasks': tasks})

def view_task(request, task_id):
    task = get_object_or_404(Task, pk = task_id)
    return render(request, 'tasks/view_task.html', {'task':task})

def create_task(request):
    if request.method == "POST":
        title = request.POST.get('title')
        description = request.POST.get("description")
        Task.objects.create(title = title, description = description)
        return redirect('index')
    return render(request, 'tasks/create_task.html')

def edit_task(request, task_id):
    task = get_object_or_404(Task, pk = task_id)
    if request.method == "POST":
        title = request.POST.get('title')
        description = request.POST.get("description")
        task.title = title
        task.description = description
        task.completed = 'completed' in request.POST
        task.save()
        return redirect('index')
    return render(request, 'tasks/edit_task.html', {'task':task})

def delete_task(request, task_id):
    task = get_object_or_404(Task, pk = task_id)
    if request.method == "POST":
        task.delete()
        return redirect('index')
    return render(request, 'tasks/delete_task.html', {'task': task})

#1
def toggle_task(request, task_id):
    task = get_object_or_404(Task, pk = task_id)
    task.completed = not task.completed
    task.save()
    return redirect('index')

