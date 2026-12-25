from django import forms

from .models import BlogPost


class NewPostForm(forms.ModelForm):
    """Empty form for creating a new post; owner is set by the view, not the user."""

    class Meta:
        model = BlogPost
        fields = ["title", "text"]
        labels = {"title": "标题", "text": "正文"}
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "给文章起个标题"}),
            "text": forms.Textarea(attrs={"rows": 10, "placeholder": "写下文章内容..."}),
        }


class EditPostForm(forms.ModelForm):
    """Pre-filled form for updating an existing post (same record)."""

    class Meta:
        model = BlogPost
        fields = ["title", "text"]
        labels = {"title": "标题", "text": "正文"}
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "给文章起个标题"}),
            "text": forms.Textarea(attrs={"rows": 10, "placeholder": "写下文章内容..."}),
        }
