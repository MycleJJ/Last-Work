from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Category, Topic, Post
from .forms import TopicForm, PostForm, CategoryForm
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.views.decorators.http import require_http_methods

def home(request):
    categories = Category.objects.all().prefetch_related('topic_set')
    return render(request, 'forum/home.html', {'categories': categories})

def category_topics(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    topics = category.topic_set.all().select_related('author')
    return render(request, 'forum/category_topics.html', {
        'category': category,
        'topics': topics
    })

def topic_detail(request, topic_id):
    topic = get_object_or_404(Topic, id=topic_id)
    posts = topic.posts.all().select_related('author')
    
    topic.views += 1
    topic.save()
    
    if request.method == 'POST' and request.user.is_authenticated:
        content = request.POST.get('content')
        if content:
            Post.objects.create(
                topic=topic,
                author=request.user,
                content=content
            )
            return redirect('topic_detail', pk=pk)
    
    return render(request, 'forum/topic_detail.html', {
        'topic': topic,
        'posts': posts
    })

@login_required
def create_topic(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        category_id = request.POST.get('category_id')  # получаем из формы
        if title and content and category_id:
            category = get_object_or_404(Category, id=category_id)
            topic = Topic.objects.create(
                title=title,
                content=content,
                author=request.user,
                category=category
            )
            return redirect('topic_detail', topic_id=topic.id)
    
    categories = Category.objects.all()
    return render(request, 'forum/create_topic.html', {'categories': categories})
@login_required
def edit_topic(request, topic_id):
    topic = get_object_or_404(Topic, id=topic_id)
    
    # Проверяем, что пользователь - автор темы
    if request.user != topic.author:
        return redirect('topic_detail', topic_id=topic.id)
    
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        if title and content:
            topic.title = title
            topic.content = content
            topic.save()
            return redirect('topic_detail', topic_id=topic.id)
    
    return render(request, 'forum/edit_topic.html', {'topic': topic})

@login_required
def delete_topic(request, topic_id):
    topic = get_object_or_404(Topic, id=topic_id)
    category_id = topic.category.id
    
    # Проверяем, что пользователь - автор темы
    if request.user != topic.author:
        return redirect('topic_detail', topic_id=topic.id)
    
    if request.method == 'POST':
        topic.delete()
        return redirect('category_topics', category_id=category_id)
    
    return render(request, 'forum/delete_topic.html', {'topic': topic})

@login_required
def create_post(request, topic_id):
    topic = get_object_or_404(Topic, id=topic_id)
    
    if request.method == 'POST':
        content = request.POST.get('content')
        if content:
            Post.objects.create(
                topic=topic,
                author=request.user,
                content=content
            )
            # ИСПРАВЬТЕ НА topic_id:
            return redirect('topic_detail', topic_id=topic.id)  # ← используйте topic_id
    
    return render(request, 'forum/create_post.html', {'topic': topic})

# forum/views.py
@login_required
def edit_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    
    # Проверяем, что пользователь - автор сообщения
    if request.user != post.author:
        return redirect('topic_detail', topic_id=post.topic.id)
    
    if request.method == 'POST':
        content = request.POST.get('content')
        if content:
            post.content = content
            post.is_modified = True
            post.save()
            return redirect('topic_detail', topic_id=post.topic.id)
    
    return render(request, 'forum/edit_post.html', {'post': post})

@login_required
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    topic_id = post.topic.id
    
    # Проверяем, что пользователь - автор сообщения
    if request.user != post.author:
        return redirect('topic_detail', topic_id=topic_id)
    
    if request.method == 'POST':
        post.delete()
        return redirect('topic_detail', topic_id=topic_id)
    
    return render(request, 'forum/delete_post.html', {'post': post})

@login_required
def create_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            category = form.save()
            messages.success(request, f'Категория "{category.name}" успешно создана!')
            return redirect('home')
    else:
        form = CategoryForm()
    
    return render(request, 'forum/create_category.html', {'form': form})

@login_required
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'forum/category_list.html', {'categories': categories})

@login_required
def delete_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    if request.method == 'POST':
        category_name = category.name
        category.delete()
        messages.success(request, f'Категория "{category_name}" удалена!')
        return redirect('category_list')
    return render(request, 'forum/confirm_delete.html', {'category': category})

@require_http_methods(["GET", "POST"])
def custom_logout(request):
    logout(request)
    return redirect('/')
