from django import forms
from .models import Event

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'date', 'time', 'description']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'input'}),
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'input'}),
            'time': forms.TimeInput(attrs={'type': 'time', 'class': 'input'}),
            'description': forms.Textarea(attrs={'class': 'input', 'rows': 4}),
        }
