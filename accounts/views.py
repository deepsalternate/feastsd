from django.shortcuts import render,redirect
from django.http import HttpResponse
from .forms import CustomUserForm  # Import the form you created
from django.contrib import messages
# Create your views here.


def registeruser(request):
    form=CustomUserForm()
    if request.method == 'POST':
        form = CustomUserForm(request.POST)
        if form.is_valid():

            # Don't save directly - need to hash password
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])  # Hash the password
            user.save()
            messages.success(request, "User registered successfully!")
            return redirect('registeruser')  # Redirect to a success page or home page
        # If form is not valid, it will fall through to render the form with errors
        else:
            print(form.errors)  # For debugging purposes, you can log the errors
      

    context={
        'form': form
    }
    return render(request, 'accounts/registeruser.html',context)

