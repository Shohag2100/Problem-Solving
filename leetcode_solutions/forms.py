from django import forms
from .models import SubmittedProblem


class SubmittedProblemForm(forms.ModelForm):
    class Meta:
        model = SubmittedProblem
        fields = [
            'title', 'description', 'input_format', 'output_format',
            'constraints', 'sample_input', 'sample_output', 'language'
        ]
