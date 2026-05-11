import os

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class NoteUploadForm(forms.Form):
    ALLOWED_EXTENSIONS = {
        '.pdf',
        '.png',
        '.jpg',
        '.jpeg',
        '.gif',
        '.webp',
        '.doc',
        '.docx',
        '.ppt',
        '.pptx',
        '.xls',
        '.xlsx',
        '.txt',
        '.zip',
    }

    title = forms.CharField(
        max_length=150,
        widget=forms.TextInput(
            attrs={
                'placeholder': 'Note title',
                'required': True,
            }
        ),
    )
    description = forms.CharField(
        required=False,
        widget=forms.Textarea(
            attrs={
                'placeholder': 'Brief note description',
                'rows': 4,
            }
        ),
    )
    uploader_name = forms.CharField(
        max_length=120,
        required=False,
        widget=forms.TextInput(
            attrs={
                'placeholder': 'Your name',
            }
        ),
    )
    document = forms.FileField(
        widget=forms.ClearableFileInput(
            attrs={
                'accept': '.pdf,.png,.jpg,.jpeg,.gif,.webp,.doc,.docx,.ppt,.pptx,.xls,.xlsx,.txt,.zip',
                'required': True,
            }
        )
    )

    def clean_document(self):
        document = self.cleaned_data['document']
        extension = os.path.splitext(document.name)[1].lower()

        if extension not in self.ALLOWED_EXTENSIONS:
            raise forms.ValidationError('Upload a PDF, image, document, spreadsheet, presentation, text, or zip file.')

        max_size = 25 * 1024 * 1024
        if document.size > max_size:
            raise forms.ValidationError('File size must be 25 MB or less.')

        return document


class LoginForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'placeholder': 'Enter your email', 'required': True}),
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Enter your password', 'required': True}),
    )


class SignupForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'placeholder': 'Enter your email', 'required': True}),
    )
    first_name = forms.CharField(
        max_length=30,
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'First name', 'required': True}),
    )
    last_name = forms.CharField(
        max_length=30,
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'Last name', 'required': True}),
    )
    role = forms.ChoiceField(
        choices=[
            ('student', 'Student'),
            ('instructor', 'Instructor'),
        ],
        widget=forms.Select(attrs={'required': True}),
    )

    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'password1', 'password2', 'role')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        if commit:
            user.save()
            # Assign to group based on role
            from django.contrib.auth.models import Group
            role = self.cleaned_data['role']
            if role == 'student':
                group, _ = Group.objects.get_or_create(name='Students')
            elif role == 'instructor':
                group, _ = Group.objects.get_or_create(name='Instructors')
            user.groups.add(group)
        return user


class ContactForm(forms.Form):
    title = forms.CharField(
        max_length=150,
        widget=forms.TextInput(
            attrs={
                'placeholder': 'Note title',
                'required': True,
            }
        ),
    )
    description = forms.CharField(
        required=False,
        widget=forms.Textarea(
            attrs={
                'placeholder': 'Brief note description',
                'rows': 4,
            }
        ),
    )
    uploader_name = forms.CharField(
        max_length=120,
        required=False,
        widget=forms.TextInput(
            attrs={
                'placeholder': 'Your name',
            }
        ),
    )
    document = forms.FileField(
        widget=forms.ClearableFileInput(
            attrs={
                'accept': '.pdf,.doc,.docx,.ppt,.pptx,.txt',
                'required': True,
            }
        )
    )


class ContactForm(forms.Form):
    from_name = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={'placeholder': 'John Doe', 'required': True}),
    )
    reply_to = forms.EmailField(
        widget=forms.EmailInput(attrs={'placeholder': 'john@example.com', 'required': True}),
    )
    subject = forms.ChoiceField(
        choices=[
            ('support', 'General Support'),
            ('billing', 'Billing Inquiry'),
            ('partnership', 'Partnership'),
        ],
        widget=forms.Select(attrs={'required': True}),
    )
    message = forms.CharField(
        widget=forms.Textarea(attrs={'placeholder': 'How can we help you?', 'rows': 6, 'required': True}),
    )


class FeedbackForm(forms.Form):
    feedback_type = forms.ChoiceField(
        choices=[
            ('bug', 'Bug Report'),
            ('feature', 'Feature Request'),
            ('general', 'General Feedback'),
        ],
        widget=forms.RadioSelect,
        initial='feature',
    )
    message = forms.CharField(
        widget=forms.Textarea(attrs={'placeholder': 'Your feedback is most important to us...', 'rows': 6, 'required': True}),
    )
    urgent = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(),
    )


class DoubtForm(forms.Form):
    question = forms.CharField(
        max_length=1000,
        widget=forms.Textarea(
            attrs={
                'placeholder': 'Ask your question here...',
                'rows': 5,
                'required': True,
            }
        ),
    )
    subject = forms.ChoiceField(
        choices=[
            ('programming', 'Programming'),
            ('web_dev', 'Web Development'),
            ('database', 'Database'),
            ('dsa', 'Data Structures & Algorithms'),
            ('machine_learning', 'Machine Learning'),
            ('cloud', 'Cloud Computing'),
            ('devops', 'DevOps'),
            ('other', 'Other'),
        ],
        widget=forms.Select(
            attrs={
                'required': True,
            }
        ),
    )


class DoubtReplyForm(forms.Form):
    reply_text = forms.CharField(
        max_length=2000,
        widget=forms.Textarea(
            attrs={
                'placeholder': 'Write your reply here...',
                'rows': 3,
                'required': True,
            }
        ),
    )
