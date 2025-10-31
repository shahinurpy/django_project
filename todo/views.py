from django.shortcuts import render , redirect
from django.http import HttpResponse
from .models import Todo
from django.shortcuts import render, get_object_or_404
# Create your views here.
from .form import TodoForm 
from django.contrib import messages

def home(request):
    return render (request, "home.html")

def about(request):
    return render (request, "about.html")


def get_all(request):
    print("request", request)
    
    todo_list = Todo.objects.all().order_by("-creat_at")
    if todo_list:
        context = {
            "data":todo_list,
            "html_title" : "Items page"
        }
        return render(request, "home.html", context)
    else:
        return HttpResponse(f"Not available data")



def create(request):
    
    if request.method == "POST":
        
        form = TodoForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Add Items successfully")
            return redirect("add-items")
        
        messages.error(request, "error adding items")
        return redirect("add-items")

    else:
        
        form = TodoForm()
        context = {
            "form": form
        }
    
        return render(request, "add_items.html", context)
    
def update(request, id):
    todo = Todo.objects.get(id=id)

    if request.method == "POST":
        title = request.POST.get("title")
        describtion = request.POST.get("describtion")

        todo.title = title
        todo.describtion = describtion
        todo.save()

        return redirect("get-all")

    context = {
        "id": todo.id,
        "title": todo.title,
        "describtion": todo.describtion
    }

    return render(request, "edit.html", context)



def delete(request, id):
    todo = Todo.objects.get(id=id)
    todo.delete()
    return HttpResponse(f"{id} was deleted successfully")


def about(request):
    return HttpResponse("This is a about page")


def get_data_by_id(request,id):
    print("request", request)
    
    todo_item = get_object_or_404(Todo, id=id)
    print("d", todo_item)
    
    context = {
            "items":todo_item,
            "html_title" : "Items page"
        }
    return render(request, "view_items.html", context)
   