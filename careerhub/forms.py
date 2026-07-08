from django import forms
from django.conf import settings

from .models import Application, ReferralCode

INPUT_CLASS = (
    "w-full rounded-lg border border-stone-300 bg-white px-4 py-2.5 text-stone-800 "
    "placeholder-stone-400 focus:border-rose-500 focus:outline-none focus:ring-2 "
    "focus:ring-rose-200 transition"
)
FILE_CLASS = (
    "w-full rounded-lg border border-stone-300 bg-white px-3 py-2 text-sm text-stone-600 "
    "file:mr-4 file:rounded-md file:border-0 file:bg-rose-600 file:px-4 file:py-2 "
    "file:text-white file:font-medium hover:file:bg-rose-700 cursor-pointer"
)

MAX_BYTES = settings.MAX_UPLOAD_SIZE_MB * 1024 * 1024


class ReferralForm(forms.Form):
    code = forms.CharField(
        label="Referral Code",
        max_length=40,
        widget=forms.TextInput(
            attrs={"class": INPUT_CLASS, "placeholder": "Masukkan kode akses kamu"}
        ),
    )

    def clean_code(self):
        raw = self.cleaned_data["code"].strip()
        try:
            referral = ReferralCode.objects.get(code__iexact=raw)
        except ReferralCode.DoesNotExist:
            raise forms.ValidationError("Kode referral tidak ditemukan.")
        if not referral.is_valid:
            raise forms.ValidationError("Kode referral sudah tidak berlaku.")
        # Stash the validated instance so the view can mark it used.
        self.referral = referral
        return raw


def _validate_pdf(uploaded):
    if uploaded.size > MAX_BYTES:
        raise forms.ValidationError(
            f"Ukuran file maksimal {settings.MAX_UPLOAD_SIZE_MB} MB."
        )
    if not uploaded.name.lower().endswith(".pdf"):
        raise forms.ValidationError("File harus berformat PDF.")
    return uploaded


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ("cv", "motivation_letter")
        widgets = {
            "cv": forms.ClearableFileInput(attrs={"class": FILE_CLASS, "accept": "application/pdf"}),
            "motivation_letter": forms.ClearableFileInput(
                attrs={"class": FILE_CLASS, "accept": "application/pdf"}
            ),
        }

    def clean_cv(self):
        return _validate_pdf(self.cleaned_data["cv"])

    def clean_motivation_letter(self):
        return _validate_pdf(self.cleaned_data["motivation_letter"])
