from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from .models import Category, Post

POSTS_ON_MAIN_PAGE = 5


def published_posts(queryset):
    return queryset.select_related('author', 'category', 'location').filter( # select_related - для оптимизации запросов к БД, чтобы сразу получить связанные объекты
        is_published=True,
        category__is_published=True,
        pub_date__lte=timezone.now(),
    )


def index(request):
    post_list = published_posts(Post.objects.all())[:POSTS_ON_MAIN_PAGE]
    return render(request, 'blog/index.html', {'post_list': post_list})


def post_detail(request, id):
    post = get_object_or_404(published_posts(Post.objects.all()), pk=id)
    return render(request, 'blog/detail.html', {'post': post})


def category_posts(request, category_slug):
    category = get_object_or_404(
        Category, slug=category_slug, is_published=True,
    )
    post_list = published_posts(category.posts.all())
    return render(request, 'blog/category.html', {
        'category': category,
        'post_list': post_list,
    })
