from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import AllowedEmail

class WhitelistRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, label="Email Terdaftar")

    class Meta:
        model = User
        fields = ['username', 'email']

    def clean_email(self):
        email = self.cleaned_data.get('email').strip().lower()

        # 1. Cek apakah email ada di daftar AllowedEmail dan aktif
        if not AllowedEmail.objects.filter(email__iexact=email, is_active=True).exists():
            raise forms.ValidationError(
                "Akses ditolak. Email ini belum terdaftar dalam daftar peserta yang diizinkan."
            )

        # 2. Cek apakah email sudah dipakai membuat akun sebelumnya
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "Email ini sudah memiliki akun. Silakan langsung login."
            )

        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user