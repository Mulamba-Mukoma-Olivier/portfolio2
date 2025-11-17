# TODO: Add Professional Blog to Portfolio Site

## Plan
- Create a new Django app called 'blog' for professional blogging functionality
- Define models: Post, Category, Tag with rich text support
- Create views for listing and detailing blog posts
- Design templates extending the base template with professional styling
- Configure URLs and integrate with main site navigation
- Register models in admin for easy content management
- Run migrations and test the blog functionality

## Steps
- [ ] Create blog app using `python manage.py startapp blog`
- [ ] Add 'blog' to INSTALLED_APPS in portfolio/settings.py
- [ ] Define models in blog/models.py (Post, Category, Tag)
- [ ] Create views in blog/views.py (PostListView, PostDetailView)
- [ ] Create templates in templates/blog/ (post_list.html, post_detail.html)
- [ ] Configure URLs in blog/urls.py and include in portfolio/urls.py
- [ ] Register models in blog/admin.py
- [ ] Run migrations: `python manage.py makemigrations blog` and `python manage.py migrate`
- [ ] Add blog navigation link to base template
- [ ] Test blog pages and functionality
- [ ] Add rich text editor support (CKEditor) if needed
