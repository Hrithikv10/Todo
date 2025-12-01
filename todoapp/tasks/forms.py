from django import forms
from django.forms import ModelForm
from .models import Task
class Taskform(forms.ModelForm):
    class Meta:
        model=Task
        fields=['taskname','description','due_date']

        widgets={
            'due_date':forms.DateInput(attrs={
                'type': 'date'
            }),
            'taskname':forms.TextInput(attrs={
                'placeholder':'Enter The Task Name'
            }),
            'description':forms.Textarea(attrs={
                'placeholder':'Enter The Task Description',
            }),
        }

class Editform(forms.ModelForm):
    class Meta:
        model=Task
        fields=['taskname','description','due_date','is_completed']

        widgets={
            'due_date':forms.DateInput(attrs={
                'type': 'date'
            }),
            'taskname':forms.TextInput(attrs={
                'placeholder':'Enter The Task Name'
            }),
            'description':forms.Textarea(attrs={
                'placeholder':'Enter The Task Description',
            }),
        }
