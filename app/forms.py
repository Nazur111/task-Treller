from django import forms
from .models import Task
from .models import Comment

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["name","description","status", "priority", "date_limit", 'creator']

class TaskFilterForm(forms.Form):
   STATUS_CHOICES =[
    ("","VCI") ,
    ("todo","To Do"),
    ("in_progress","In Progress"),
    ("done","Done"),

   ]
   status = forms.ChoiceField(choices=STATUS_CHOICES, required=False, label="Status")

   def __init__ (self, *args, **kwargs):
    super(TaskFilterForm,self).__init__(*args, **kwargs)
    self.fields["status"].widget.attrs.update({"class": "form-control"})



class CommentForm(forms.ModelForm):

  class Meta:
    model = Comment
    fields = ['content']
