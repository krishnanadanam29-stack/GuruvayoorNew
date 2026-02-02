from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'assigned_to', 'due_date', 'status']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'w-full border border-gray-300 rounded px-3 py-2'
            }),
            'description': forms.Textarea(attrs={
                'class': 'w-full border border-gray-300 rounded px-3 py-2'
            }),
            'assigned_to': forms.Select(attrs={
                'class': 'w-full border border-gray-300 rounded px-3 py-2'
            }),
            'due_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'w-full border border-gray-300 rounded px-3 py-2'
            }),
            'status': forms.Select(attrs={
                'class': 'w-full border border-gray-300 rounded px-3 py-2'
            }),
        }
