from django import forms

from .models import Profile


class ProfileForm(forms.ModelForm):
    """Form for creating a user profile."""

    class Meta:
        model = Profile
        fields = [
            'avatar',
            'first_name',
            'last_name',
            'phone',
            'birth_date',
            'gender',
            'bio',
            'region',
            'district',
            'school',
            'grade',
            'study_language',
            'target_university',
            'target_faculty',
            'preparation_direction',
        ]
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
        }


class ProfileUpdateForm(ProfileForm):
    """Form used when updating an existing profile."""

    pass
