from django import forms
from .models import Post, Category, Tag

class PostForm(forms.ModelForm):
    title = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={
            'placeholder': 'Enter post title',
        }),
        error_messages={
            'required': 'Title cannot be empty.',
            'max_length': 'Title cannot exceed 200 characters.',
        }
    )
    content = forms.CharField(
        widget=forms.Textarea(attrs={
            'placeholder': 'Write your post...',
            'rows': 6,
        }),
        error_messages={
            'required': 'Content cannot be empty.',
        }
    )
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        required=False,
        empty_label='-- Select Category --',
    )
    tags = forms.ModelMultipleChoiceField(
        queryset=Tag.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple,   # shows checkboxes
    )

    class Meta:
        model = Post
        fields = ['title', 'content', 'category', 'tags']