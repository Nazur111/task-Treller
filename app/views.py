from django.shortcuts import render
from django.urls import reverse_lazy
from .models import *
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, View 
from .forms import TaskForm
from django.contrib.auth.mixins import LoginRequiredMixin
from app.mixins import UserIsOwnerMixin
from django.http import HttpResponseRedirect
from .forms import CommentForm
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404
from django.urls import reverse



# Create your views here.
class TaskListView(ListView):
    model = Task
    template_name = 'app/task_list.html'
    context_object_name = 'task_list'



class TaskDetailView(DetailView):
    model = Task
    conntext_object_name = "task"
    template_name = "app/task_detail.html"

    def get_context_data(self, **kwargs):
        context= super().get_context_data(**kwargs)
        context['comment_form'] = CommentForm()
        return  context

def post(self, request,*args,**kwargs):
    Comment = CommentForm(request.POST)
    if Comment.is_valid():
        comment = Comment.save(commit=False)
        comment.avtor = request.user
        comment.task = self.get_object()
        comment.save()
        return redirect('task_detail', pk=self.get_object().pk)
    


class TaskCreateView( LoginRequiredMixin,CreateView):
    model = Task
    template_name = 'app/task_form.html'
    form_class = TaskForm
    success_url = reverse_lazy("app:task_list")

    def form_valid(self, form):
        form.instance.creator = self.request.user
        form.instance.status = 'todo'
        return super().form_valid(form)
    
class TaskUpdateView(LoginRequiredMixin, UpdateView):
    model = Task
    fields = ['name','description','status', 'priority', 'tine_limit']
    template_name = 'app/task_form.html'
    success_url = reverse_lazy('task_list')

class TaskDeleteView(LoginRequiredMixin, DeleteView):
    model = Task
    template_name = 'app/task_confirm_delete.html'
    success_url = reverse_lazy('task_list')

    def change_task_status(request, pk, new_status):
        if request.method == 'POST':
            task = get_object_or_404(Task,pk=pk)
            task.status = new_status

class TaskCompleteView(LoginRequiredMixin, UserIsOwnerMixin, View):
    def post(self, request, *args, **kwargs):
        task = self.get_object()
        task.status = "done"
        task.save()
        return HttpResponseRedirect(reverse_lazy("app:task_list"))
    

def change_task_status(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()
    return HttpResponseRedirect(reverse('task_detail', args=[pk]))  
    #def get_object(self):
        #task_id = self.kwargs.get('pk')
        #return get_object_or_404(models.Task, pk=task_id)
