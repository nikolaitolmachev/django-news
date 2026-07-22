from django import forms

from .models import News, Category, Comment


class AddPostForm(forms.ModelForm):
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        label='Категории',
        empty_label='Категория не выбрана',
        widget=forms.Select(attrs={'class': 'form-select'}),
    )

    class Meta:
        model = News
        fields = ['title', 'content', 'photo', 'is_published', 'category', 'tags']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
            'photo': forms.FileInput(attrs={'class': 'form-control'}),
            'is_published': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'tags': forms.SelectMultiple(attrs={'class': 'form-select'}),
        }


class AddCommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content_com']
        widgets = {
            'content_com': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Написать комментарий...'}
            )
        }
