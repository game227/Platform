from django import forms


class SubjectForm(forms.Form):
    """Base form placeholder for future subject management flows."""

    name = forms.CharField(max_length=150)
    slug = forms.SlugField(required=False)
    description = forms.CharField(required=False, widget=forms.Textarea)
    is_active = forms.BooleanField(required=False)
