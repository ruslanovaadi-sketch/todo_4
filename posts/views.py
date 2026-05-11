from django.shortcuts import render
# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import Task


def task_list(request):

    if request.method == 'POST':
        title = request.POST.get('title')

        if title:
            Task.objects.create(title=title)

        return redirect('task_list')

    tasks = Task.objects.all()

    total_tasks = tasks.count()

    completed_count = tasks.filter(completed=True).count()

    if total_tasks > 0:
        progress = int((completed_count / total_tasks) * 100)
    else:
        progress = 0

    context = {
        'tasks': tasks,
        'progress': progress,
        'completed_count': completed_count,
        'pending_count': total_tasks - completed_count,
    }

    return render(request, 'tasks/task_list.html', context)


def completed_tasks(request):

    tasks = Task.objects.filter(completed=True)

    return render(request, 'tasks/completed_tasks.html', {
        'tasks': tasks
    })


def pending_tasks(request):

    tasks = Task.objects.filter(completed=False)

    return render(request, 'tasks/pending_tasks.html', {
        'tasks': tasks
    })


def complete_task(request, task_id):

    task = get_object_or_404(Task, id=task_id)

    task.complete_task()

    return redirect('task_list')


def delete_task(request, task_id):

    task = get_object_or_404(Task, id=task_id)

    task.delete()

    return redirect('task_list')


def update_task(request, task_id):

    task = get_object_or_404(Task, id=task_id)

    if request.method == 'POST':

        task.title = request.POST.get('title')

        task.save()

        return redirect('task_list')

    return render(request, 'tasks/update_task.html', {
        'task': task
    })