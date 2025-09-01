from django.shortcuts import render,redirect,get_object_or_404
from .models import Blog,Comment
from django.contrib.auth.models import User
from django.contrib.auth import login,logout,authenticate
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import BlogForm,UserRegistrationForm,CommentForm
from django.db.models import Q
# Create your views here.

def login_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not User.objects.filter(username = username).exists():
            messages.error(request,"Username doesn't exist")
            return redirect('login_page')
        
        user = authenticate(username = username,password = password)

        if user :
            login(request,user)
            messages.info(request,'Successfully logged in')
            return redirect('home')
        else:
            messages.error(request,'Incorrect password')
            return redirect('login_page')
    return render(request,'login.html')

def register_page(request):
    if request.method =='POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password1']
            if User.objects.filter(username = username).exists() or User.objects.filter(email = email).exists():
                messages.error(request,'Username or email already exist')
                return redirect('register_page')
            else:
                user = User.objects.create_user(
                    username = username,
                    email = email,
                    password = password
                )
                messages.info(request,"New User created")
                return redirect('login_page')
    else:
        form = UserRegistrationForm()
    return render(request,'register.html',{'form':form})

@login_required
def logout_page(request):
    logout(request)
    messages.info(request,'Logged out successfully')
    return redirect('login_page')


def home(request):
    blogs = Blog.objects.all()
    return render(request,'home.html',{'blogs':blogs})

@login_required
def createNewBlog(request):
    if request.method == 'POST':
        form = BlogForm(request.POST,request.FILES)
        if form.is_valid():
            new_blog = form.save(commit=False)
            new_blog.user = request.user
            new_blog.save()
            messages.info(request,'New Blog added')
            return redirect('home')
    else:
        form = BlogForm()
    return render(request,'createNewBlog.html',{'form':form})

@login_required
def updateBlog(request,id):
    blog = get_object_or_404(Blog,id=id)
    if blog.user == request.user or request.user.is_superuser:
        if request.method == 'POST':
            form = BlogForm(request.POST,request.FILES,instance=blog)
            if form.is_valid():
                form.save()
                messages.info(request,'Update successful')
                return redirect('home')
        else:
            form = BlogForm(instance=blog)
    else:
        messages.error(request, "You don't have permission to edit this blog.")
        return redirect('home')
    return render(request,'updateBlog.html',{'form':form,'blog':blog})

@login_required
def deleteBlog(request,id):
    blog = get_object_or_404(Blog,id = id)
    if blog.user == request.user or request.user.is_superuser:
        blog.delete()
        messages.info(request,'Deletion successful')
        return redirect('home')
    else:
        messages.error(request, "You don't have permission to edit this blog.")
        return redirect('home')

def searchBlog(request):
    if request.method == 'POST':
        search = request.POST.get('search')
        if search:
            blogs = Blog.objects.filter(
            Q(title__icontains=search) |
            Q(content__icontains=search) |
            Q(category__icontains=search)
            )
            if not blogs.exists():
                messages.error(request,"Couldn't find the blog you were looking for")
            else:
                return render(request,'home.html',{'blogs':blogs})
    return render(request,'home.html')

@login_required
def commentSection(request,id):
    blog = get_object_or_404(Blog,id = id)
    comments = Comment.objects.filter(blog = blog).order_by('-created_at')

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            new_comment = form.save(commit=False)
            new_comment.blog = blog
            new_comment.user = request.user
            new_comment.save()
            messages.info(request,'New comment Added')
            return redirect('commentSection',id = blog.id)
    else:
        form = CommentForm()
    return render(request,'commentSection.html',{'blog':blog,'comments':comments,'form':form})

