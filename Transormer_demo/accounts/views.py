from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, '登录成功！')
            return redirect('/')
        else:
            messages.error(request, '用户名或密码错误！')
    
    return render(request, 'accounts/login.html')

def user_register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        
        if password != confirm_password:
            messages.error(request, '两次输入的密码不一致！')
            return render(request, 'accounts/register.html')
        
        if len(password) < 8:
            messages.error(request, '密码长度至少为8位！')
            return render(request, 'accounts/register.html')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, '用户名已存在！')
            return render(request, 'accounts/register.html')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, '邮箱已被注册！')
            return render(request, 'accounts/register.html')
        
        try:
            user = User.objects.create_user(username=username, email=email, password=password)
            user.save()
            messages.success(request, '注册成功！请登录。')
            return redirect('/accounts/login/')
        except Exception as e:
            messages.error(request, '注册失败，请稍后重试！')
            return render(request, 'accounts/register.html')
    
    return render(request, 'accounts/register.html')

def user_logout(request):
    logout(request)
    messages.success(request, '已成功退出登录！')
    return redirect('/')
