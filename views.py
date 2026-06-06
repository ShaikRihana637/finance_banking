from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.shortcuts import redirect, render


def home(request):
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request, 'index.html')


def fraud(request):
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request, 'fraud.html')


def expense(request):
    if not request.user.is_authenticated:
        return redirect('login')

    total_spending = 0
    total_savings = 0
    income_value = ''
    expense_value = ''
    warning = ''

    if request.method == 'POST':
        income_value = request.POST.get('income', '')
        expense_value = request.POST.get('expenses', '')
        try:
            income = float(income_value) if income_value else 0.0
            expenses = float(expense_value) if expense_value else 0.0
            total_spending = expenses
            total_savings = income - expenses
            if income < expenses:
                warning = 'Warning: Expenses exceed income. Review your budget or reduce spending.'
        except ValueError:
            warning = 'Please enter valid numbers for income and expenses.'

    return render(request, 'expense.html', {
        'total_spending': total_spending,
        'total_savings': total_savings,
        'income_value': income_value,
        'expense_value': expense_value,
        'warning': warning,
    })


def loan(request):
    return render(request, 'loan.html')


def signup(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            messages.success(request, 'Account created successfully. You are now logged in.')
            return redirect('home')
    else:
        form = UserCreationForm()

    return render(request, 'signup.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            messages.success(request, 'You have successfully logged in.')
            return redirect('home')
    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})


def logout_view(request):
    auth_logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('login')
