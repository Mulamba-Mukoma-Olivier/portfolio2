from blog.models import Post
from django.utils import timezone

post = Post.objects.filter(slug='introduction-django').first()
print('Post found:', post is not None)
if post:
    print('Status:', post.status)
    print('Published at before:', post.published_at)
    post.published_at = timezone.now()
    post.save()
    print('Published at after:', post.published_at)
