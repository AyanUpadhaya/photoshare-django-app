from django import forms
from .models import Post, Tag


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['image', 'caption', 'tags']
        widgets = {
            'caption': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Write a caption...'}),
            'tags': forms.CheckboxSelectMultiple(),
        }
        labels = {
            'image': 'Post image',
            'caption': 'Caption',
            'tags': 'Tags',
        }


class TagForm(forms.ModelForm):
    class Meta:
        model = Tag
        fields = ['name']
        labels = {
            'name': 'Tag name',
        }
