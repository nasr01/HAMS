"""
Forms for admin dashboard management
"""
from django import forms
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError

from apps.doctors.models import Doctor
from apps.specialties.models import Specialty

User = get_user_model()


class DoctorForm(forms.ModelForm):
    """Form for creating/editing doctors"""
    
    # User fields
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'class': 'form-control'})
    )
    first_name = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    last_name = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    password = forms.CharField(
        required=False,
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Leave blank to keep current'}),
        help_text="Leave blank when editing to keep current password"
    )
    
    class Meta:
        model = Doctor
        fields = ['specialty', 'license_number', 'phone_number', 'qualification', 
                  'experience_years', 'consultation_fee', 'is_available', 'bio']
        widgets = {
            'specialty': forms.Select(attrs={'class': 'form-control'}),
            'license_number': forms.TextInput(attrs={'class': 'form-control'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
            'qualification': forms.TextInput(attrs={'class': 'form-control'}),
            'experience_years': forms.NumberInput(attrs={'class': 'form-control'}),
            'consultation_fee': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'is_available': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
    
    def __init__(self, *args, **kwargs):
        self.instance_user = kwargs.pop('instance_user', None)
        super().__init__(*args, **kwargs)
        
        if self.instance and self.instance.pk:
            # Editing existing doctor
            self.fields['username'].initial = self.instance.user.username
            self.fields['email'].initial = self.instance.user.email
            self.fields['first_name'].initial = self.instance.user.first_name
            self.fields['last_name'].initial = self.instance.user.last_name
            self.fields['password'].required = False
        else:
            # Creating new doctor
            self.fields['password'].required = True
    
    def clean_username(self):
        """Validate username uniqueness"""
        username = self.cleaned_data.get('username')
        if self.instance and self.instance.pk:
            # Editing: check if username changed and if new username exists
            if username != self.instance.user.username:
                if User.objects.filter(username=username).exists():
                    raise ValidationError("A user with this username already exists.")
        else:
            # Creating: check if username exists
            if User.objects.filter(username=username).exists():
                raise ValidationError("A user with this username already exists.")
        return username
    
    def clean_email(self):
        """Validate email uniqueness"""
        email = self.cleaned_data.get('email')
        if self.instance and self.instance.pk:
            # Editing: check if email changed and if new email exists
            if email != self.instance.user.email:
                if User.objects.filter(email=email).exists():
                    raise ValidationError("A user with this email already exists.")
        else:
            # Creating: check if email exists
            if User.objects.filter(email=email).exists():
                raise ValidationError("A user with this email already exists.")
        return email
    
    def save(self, commit=True):
        """Save doctor and associated user"""
        doctor = super().save(commit=False)
        
        if self.instance and self.instance.pk:
            # Update existing user
            user = self.instance.user
            user.username = self.cleaned_data['username']
            user.email = self.cleaned_data['email']
            user.first_name = self.cleaned_data['first_name']
            user.last_name = self.cleaned_data['last_name']
            
            # Update password if provided
            password = self.cleaned_data.get('password')
            if password:
                user.set_password(password)
            
            if commit:
                user.save()
                doctor.save()
        else:
            # Create new user
            user = User.objects.create_user(
                username=self.cleaned_data['username'],
                email=self.cleaned_data['email'],
                first_name=self.cleaned_data['first_name'],
                last_name=self.cleaned_data['last_name'],
                password=self.cleaned_data['password'],
                role=User.Role.DOCTOR
            )
            doctor.user = user
            
            if commit:
                doctor.save()
        
        return doctor


class SpecialtyForm(forms.ModelForm):
    """Form for creating/editing specialties"""
    
    class Meta:
        model = Specialty
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
    
    def clean_name(self):
        """Validate specialty name uniqueness"""
        name = self.cleaned_data.get('name')
        if self.instance and self.instance.pk:
            # Editing: check if name changed and if new name exists
            if name != self.instance.name:
                if Specialty.objects.filter(name__iexact=name).exists():
                    raise ValidationError("A specialty with this name already exists.")
        else:
            # Creating: check if name exists
            if Specialty.objects.filter(name__iexact=name).exists():
                raise ValidationError("A specialty with this name already exists.")
        return name


class UserCreateForm(forms.ModelForm):
    """Form for creating new user"""
    password1 = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
        help_text="Password must be at least 8 characters"
    )
    password2 = forms.CharField(
        label='Confirm Password',
        widget=forms.PasswordInput(attrs={'class': 'form-control'})
    )
    
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'role', 'phone_number']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter username'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter email'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter first name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter last name'}),
            'role': forms.Select(attrs={'class': 'form-control'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter phone number'}),
        }
    
    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise ValidationError("Username already exists.")
        return username
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise ValidationError("Email already exists.")
        return email
    
    def clean_password2(self):
        password1 = self.cleaned_data.get('password1')
        password2 = self.cleaned_data.get('password2')
        if password1 and password2 and password1 != password2:
            raise ValidationError("Passwords don't match.")
        return password2
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        if commit:
            user.save()
        return user


class UserEditForm(forms.ModelForm):
    """Form for editing existing user"""
    
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'role', 'is_active', 'phone_number']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'role': forms.Select(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        self.request_user = kwargs.pop('request_user', None)
        super().__init__(*args, **kwargs)
        
        # Prevent admin from changing their own role or deactivating themselves
        if self.instance and self.request_user and self.instance.pk == self.request_user.pk:
            self.fields['role'].disabled = True
            self.fields['is_active'].disabled = True
            self.fields['role'].help_text = "You cannot change your own role"
            self.fields['is_active'].help_text = "You cannot deactivate your own account"
    
    def clean_username(self):
        """Validate username uniqueness"""
        username = self.cleaned_data.get('username')
        if username != self.instance.username:
            if User.objects.filter(username=username).exists():
                raise ValidationError("A user with this username already exists.")
        return username
    
    def clean_email(self):
        """Validate email uniqueness"""
        email = self.cleaned_data.get('email')
        if email != self.instance.email:
            if User.objects.filter(email=email).exists():
                raise ValidationError("A user with this email already exists.")
        return email
