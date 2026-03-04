from django.shortcuts import render
from django.shortcuts import render, redirect
from .models import Message
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
# Create your views here.



@login_required
def home(request):
    users = User.objects.exclude(username=request.user.username)
    return render(request, "index.html", {"users": users})

def register_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password1 = request.POST["password1"]
        password2 = request.POST["password2"]

        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect("register")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("register")

        User.objects.create_user(username=username, password=password1)
        messages.success(request, "Account created successfully")
        return redirect("login")

    return render(request, "register.html")

def logout_view(request):
    logout(request)
    return redirect("login")

def login_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("")  # change to chat list later
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")


# chat/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.models import User
from django.db.models import Q
from .models import Message

@login_required
def chat_view(request, username):
    receiver = get_object_or_404(User, username=username)

    # Get messages BOTH directions
    messages = Message.objects.filter(
        Q(sender=request.user, receiver=receiver) |
        Q(sender=receiver, receiver=request.user)
    ).order_by('timestamp')

    # 🔹 CREATE DUMMY MESSAGES (ONLY ONCE)
    if not messages.exists():
        Message.objects.create(
            sender=receiver,
            receiver=request.user,
            text="👋 Hey! This is a dummy starter message."
        )
        Message.objects.create(
            sender=request.user,
            receiver=receiver,
            text="Oh nice — the chat system works!"
        )

        # Reload messages after creating dummies
        messages = Message.objects.filter(
            Q(sender=request.user, receiver=receiver) |
            Q(sender=receiver, receiver=request.user)
        ).order_by('timestamp')

    # 🔹 HANDLE MESSAGE SEND
    if request.method == "POST":
        Message.objects.create(
            sender=request.user,
            receiver=receiver,
            text=request.POST.get("text"),
            image=request.FILES.get("image")
        )
        return redirect("chat", username=receiver.username)

    return render(request, "chat.html", {
        "messages": messages,
        "receiver": receiver
    })


from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

@login_required
def delete_message(request, message_id):
    message = get_object_or_404(Message, id=message_id)

    # Only the sender can delete their message
    if message.sender == request.user:
        message.is_deleted = True
        message.content = "🚫 This message was deleted"
        message.save()

    return redirect(request.META.get("HTTP_REFERER", "/"))










