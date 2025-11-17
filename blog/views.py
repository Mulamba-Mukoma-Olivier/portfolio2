from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from django.db.models import Q, Count
from .models import Post, Category, Tag

class PostListView(ListView):
    model = Post
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'
    paginate_by = 6

    def get_queryset(self):
        queryset = Post.objects.filter(status='published')

        # Filter by category
        category_slug = self.kwargs.get('category_slug')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)

        # Filter by tag
        tag_slug = self.kwargs.get('tag_slug')
        if tag_slug:
            queryset = queryset.filter(tags__slug=tag_slug)

        # Search functionality
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(title__icontains=query) |
                Q(content__icontains=query) |
                Q(excerpt__icontains=query)
            )

        return queryset.order_by('-published_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.annotate(
            post_count=Count('post', filter=Q(post__status='published'))
        )
        context['tags'] = Tag.objects.all()
        context['featured_posts'] = Post.objects.filter(
            status='published'
        ).order_by('-views')[:3]
        return context

class PostDetailView(DetailView):
    model = Post
    template_name = 'blog/post_detail.html'
    context_object_name = 'post'

    def get_queryset(self):
        return Post.objects.filter(status='published')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        post = self.get_object()

        # Increment view count
        post.views += 1
        post.save(update_fields=['views'])

        # Related posts
        context['related_posts'] = Post.objects.filter(
            status='published',
            category=post.category
        ).exclude(id=post.id)[:3]

        # Recent posts for sidebar
        context['recent_posts'] = Post.objects.filter(status='published').order_by('-published_at')[:5]

        # Categories and tags for sidebar
        context['categories'] = Category.objects.annotate(
            post_count=Count('post', filter=Q(post__status='published'))
        )
        context['tags'] = Tag.objects.all()

        return context

def category_posts(request, category_slug):
    category = get_object_or_404(Category, slug=category_slug)
    posts = Post.objects.filter(category=category, status='published').order_by('-published_at')
    categories = Category.objects.annotate(
        post_count=Count('post', filter=Q(post__status='published'))
    )
    tags = Tag.objects.all()

    context = {
        'category': category,
        'posts': posts,
        'categories': categories,
        'tags': tags,
    }
    return render(request, 'blog/category_posts.html', context)

def tag_posts(request, tag_slug):
    tag = get_object_or_404(Tag, slug=tag_slug)
    posts = Post.objects.filter(tags=tag, status='published').order_by('-published_at')
    categories = Category.objects.annotate(
        post_count=Count('post', filter=Q(post__status='published'))
    )
    tags = Tag.objects.all()

    context = {
        'tag': tag,
        'posts': posts,
        'categories': categories,
        'tags': tags,
    }
    return render(request, 'blog/tag_posts.html', context)
