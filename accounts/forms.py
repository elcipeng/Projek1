from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import User

# Shared Tailwind input styling so forms look consistent without per-field markup.
INPUT_CLASS = (
    "w-full rounded-lg border border-stone-300 bg-white px-4 py-2.5 text-stone-800 "
    "placeholder-stone-400 focus:border-rose-500 focus:outline-none focus:ring-2 "
    "focus:ring-rose-200 transition"
)


class MahasiswaRegisterForm(UserCreationForm):
    """Registration form for students. Always saves with role = MAHASISWA."""

    email = forms.EmailField(required=True)
    prodi = forms.CharField(label="Program Studi", max_length=120, required=True)

    class Meta:
        model = User
        fields = ("username", "email", "prodi", "password1", "password2")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.setdefault("class", INPUT_CLASS)
            field.help_text = ""

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = User.Role.MAHASISWA
        user.email = self.cleaned_data["email"]
        user.prodi = self.cleaned_data["prodi"]
        if commit:
            user.save()
        return user


class StyledAuthenticationForm(AuthenticationForm):
    """Login form with Tailwind-styled inputs."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.setdefault("class", INPUT_CLASS)
