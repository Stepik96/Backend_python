from django import forms

from .models import Comment, Post, User


class ProfileForm(forms.ModelForm):   #Редактирование профиля
    birth_date = forms.DateField(
        label='Дата рождения',
        required=False,
        widget=forms.DateInput(
            format='%Y-%m-%d',
            attrs={'type': 'date'}
        )
    )

    class Meta:
        model = User

        fields = (
            'first_name',
            'last_name',
            'username',
            'email',
            'birth_date'
        )


class PostForm(forms.ModelForm):  #Создание и редактирование поста
    class Meta:
        model = Post
        fields = ('title', 'text', 'image', 'pub_date', 'location', 'category')
        widgets = {
            'pub_date': forms.DateTimeInput(
                format='%Y-%m-%dT%H:%M',
                attrs={'type': 'datetime-local'},
            ),
        }


class CommentForm(forms.ModelForm):  #Создание и редактирование комментария
    class Meta:
        model = Comment
        fields = ('text',)















