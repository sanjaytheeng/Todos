from django.shortcuts import render, get_object_or_404
from .models import Todo
from django.http import HttpResponse


# Create your views here.

def home(request):
    todos = Todo.objects.all().order_by('-created_at')
    return render(request, 'todos/home.html', {'todos': todos})

def add_todo(request):
    title = request.POST.get('title')
    if title:
        Todo.objects.create(title=title)

    todos = Todo.objects.all().order_by('-created_at')
    return render(request, 'todos/todo_list.html', {'todos': todos})

def delete_todo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    todo.delete()

    todos = Todo.objects.all().order_by('-created_at')
    return render(request, 'todos/todo_list.html', {'todos': todos})