from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, UserProfile
from django.contrib.auth import authenticate


class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    phone = forms.CharField(max_length=15, required=False)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'phone', 'password1', 'password2']
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.phone = self.cleaned_data['phone']
        if commit:
            user.save()
            # Create profile
            UserProfile.objects.create(user=user)
        return user

class UserUpdateForm(forms.ModelForm):
    email = forms.EmailField()
    
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'phone']

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['bio', 'website', 'location',]
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
        }
        
#///////////////////////////////////

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter your email address'
    }))
    
    first_name = forms.CharField(max_length=30, required=True, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter your first name'
    }))
    
    last_name = forms.CharField(max_length=30, required=True, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter your last name'
    }))
    
    phone = forms.CharField(max_length=15, required=True, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter your phone number'
    }))
    
    class Meta:
        model = User
        fields = ('email', 'first_name', 'last_name', 'phone', 'password1', 'password2')
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Remove username field since we're using email
        self.fields.pop('username', None)
    
    def save(self, commit=True):
        user = super().save(commit=False)
        # Set username as email (since we're using email as username field)
        user.username = self.cleaned_data['email']
        if commit:
            user.save()
        return user

class LoginForm(forms.Form):
    username = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter your email'
    }))
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter your password'
    }))
    
    def clean(self):
        username = self.cleaned_data.get('username')
        password = self.cleaned_data.get('password')
        
        if username and password:
            # Try to authenticate with email
            user = authenticate(username=username, password=password)
            if user is None:
                # Try with email if username doesn't work
                try:
                    user_obj = User.objects.get(email=username)
                    user = authenticate(username=user_obj.username, password=password)
                except User.DoesNotExist:
                    user = None
            
            if user is None:
                raise forms.ValidationError("Invalid email or password")
            if not user.is_active:
                raise forms.ValidationError("This account is inactive")
            
            self.cleaned_data['user'] = user
        
        return self.cleaned_data
    
    
    
    
    
#     from django import forms
# from django.contrib.auth.forms import UserCreationForm
# from django.contrib.auth import authenticate
# from .models import User, UserProfile


# # ============================
# # REGISTRATION FORM
# # ============================

# class CustomUserCreationForm(UserCreationForm):
#     email = forms.EmailField(
#         required=True,
#         widget=forms.EmailInput(attrs={
#             'class': 'form-control',
#             'placeholder': 'Enter your email'
#         })
#     )

#     first_name = forms.CharField(
#         max_length=30,
#         required=True,
#         widget=forms.TextInput(attrs={
#             'class': 'form-control',
#             'placeholder': 'First name'
#         })
#     )

#     last_name = forms.CharField(
#         max_length=30,
#         required=True,
#         widget=forms.TextInput(attrs={
#             'class': 'form-control',
#             'placeholder': 'Last name'
#         })
#     )

#     phone = forms.CharField(
#         max_length=15,
#         required=True,
#         widget=forms.TextInput(attrs={
#             'class': 'form-control',
#             'placeholder': 'Phone number'
#         })
#     )

#     class Meta:
#         model = User
#         fields = ('email', 'first_name', 'last_name', 'phone', 'password1', 'password2')

#     def save(self, commit=True):
#         user = super().save(commit=False)

#         # IMPORTANT: set username as email
#         user.username = self.cleaned_data['email']
#         user.email = self.cleaned_data['email']
#         user.first_name = self.cleaned_data['first_name']
#         user.last_name = self.cleaned_data['last_name']
#         user.phone = self.cleaned_data['phone']

#         if commit:
#             user.save()
#             UserProfile.objects.create(user=user)

#         return user


# # ============================
# # LOGIN FORM (EMAIL + PASSWORD)
# # ============================

# class LoginForm(forms.Form):
#     email = forms.EmailField(
#         widget=forms.EmailInput(attrs={
#             'class': 'form-control',
#             'placeholder': 'Enter your email'
#         })
#     )

#     password = forms.CharField(
#         widget=forms.PasswordInput(attrs={
#             'class': 'form-control',
#             'placeholder': 'Enter your password'
#         })
#     )

#     def clean(self):
#         cleaned_data = super().clean()
#         email = cleaned_data.get('email')
#         password = cleaned_data.get('password')

#         if email and password:
#             user = authenticate(username=email, password=password)

#             if user is None:
#                 raise forms.ValidationError("Invalid email or password")

#             if not user.is_active:
#                 raise forms.ValidationError("This account is inactive")

#             cleaned_data['user'] = user

#         return cleaned_data


# # ============================
# # USER UPDATE FORM
# # ============================

# class UserUpdateForm(forms.ModelForm):
#     class Meta:
#         model = User
#         fields = ['first_name', 'last_name', 'email', 'phone']


# # ============================
# # PROFILE UPDATE FORM
# # ============================

# class ProfileUpdateForm(forms.ModelForm):
#     class Meta:
#         model = UserProfile
#         fields = ['bio', 'website', 'location']
#         widgets = {
#             'bio': forms.Textarea(attrs={'rows': 4}),
#         }
