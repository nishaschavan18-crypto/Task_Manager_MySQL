from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import TaskForm
from .models import Task

def task_list(request):
    tasks = Task.objects.all()
    search = request.GET.get("search", "").strip()
    status = request.GET.get("status", "")
    priority = request.GET.get("priority", "")
    if search:
        tasks = tasks.filter(Q(title__icontains=search) | Q(description__icontains=search))
    if status:
        tasks = tasks.filter(status=status)
    if priority:
        tasks = tasks.filter(priority=priority)
    return render(request, "tasks/task_list.html", {
        "tasks": tasks, "search": search, "selected_status": status,
        "selected_priority": priority,
    })

def task_create(request):
    form = TaskForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Task created successfully.")
        return redirect("task_list")
    return render(request, "tasks/task_form.html", {"form": form, "heading": "Add Task"})

def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    form = TaskForm(request.POST or None, instance=task)
    if form.is_valid():
        form.save()
        messages.success(request, "Task updated successfully.")
        return redirect("task_list")
    return render(request, "tasks/task_form.html", {"form": form, "heading": "Edit Task"})

def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        task.delete()
        messages.success(request, "Task deleted successfully.")
        return redirect("task_list")
    return render(request, "tasks/task_confirm_delete.html", {"task": task})
