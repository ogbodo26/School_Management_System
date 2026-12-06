from functools import wraps
from django.contrib import messages
from django.shortcuts import redirect

def role_required(role):
    def decorator(view):
        @wraps(view)
        def wrapped(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return redirect("login")
            if request.user.is_superuser:
                return view(request, *args, **kwargs)
            if request.user.groups.filter(name=role).exists():
                return view(request, *args, **kwargs)
            messages.error(request, "You do not have permission to access that area.")
            return redirect("dashboard")
        return wrapped
    return decorator
