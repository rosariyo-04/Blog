from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import user_passes_test
from django.core.paginator import Paginator
from .models import Post
from .forms import PostForm
from .models import Post, Category, Tag   # ← Category and Tag must be here

# ── Helper: only staff/admin can write ──
def is_admin(user):
    return user.is_staff or user.is_superuser

admin_required = user_passes_test(is_admin, login_url='/accounts/login/')

# ── Public views (anyone can read) ──
def post_list(request):
    all_posts = Post.objects.all().order_by('-created_at')
    paginator = Paginator(all_posts, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'posts/list.html', {'page_obj': page_obj})

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    return render(request, 'posts/detail.html', {'post': post})

# ── Admin-only views ──
@admin_required
def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)   # ← don't save yet
            post.save()                      # ← save post first
            form.save_m2m()                  # ← then save tags
            return redirect('post_list')
    else:
        form = PostForm()
    return render(request, 'posts/create.html', {'form': form})

@admin_required
def post_update(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            post = form.save(commit=False)
            post.slug = None
            post.save()
            return redirect('post_detail', slug=post.slug)
    else:
        form = PostForm(instance=post)
    return render(request, 'posts/update.html', {'form': form, 'post': post})

@admin_required
def post_delete(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.method == 'POST':
        post.delete()
        return redirect('post_list')
    return render(request, 'posts/delete.html', {'post': post})

# ── Filter views ── ADD THESE AT THE BOTTOM ──

def category_posts(request, slug):
    category = get_object_or_404(Category, slug=slug)
    all_posts = Post.objects.filter(category=category).order_by('-created_at')
    paginator = Paginator(all_posts, 5)
    page_obj = paginator.get_page(request.GET.get('page'))
    categories = Category.objects.all()
    tags = Tag.objects.all()
    return render(request, 'posts/list.html', {
        'page_obj': page_obj,
        'categories': categories,
        'tags': tags,
        'active_category': category,
    })

def tag_posts(request, slug):
    tag = get_object_or_404(Tag, slug=slug)
    all_posts = Post.objects.filter(tags=tag).order_by('-created_at')
    paginator = Paginator(all_posts, 5)
    page_obj = paginator.get_page(request.GET.get('page'))
    categories = Category.objects.all()
    tags = Tag.objects.all()
    return render(request, 'posts/list.html', {
        'page_obj': page_obj,
        'categories': categories,
        'tags': tags,
        'active_tag': tag,
    })