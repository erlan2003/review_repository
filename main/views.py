from django.shortcuts import redirect, get_object_or_404, render
from .forms import ReviewForm
from .models import Terminal

def leave_review(request, terminal_id):
    terminal = get_object_or_404(Terminal, terminal_id=terminal_id)

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.terminal = terminal
            review.save()
            # Установим флаг в сессию
            request.session['show_modal'] = True
            return redirect('leave_review', terminal_id=terminal_id)  # редирект для PRG
    else:
        form = ReviewForm()

    show_modal = request.session.pop('show_modal', False)

    return render(request, 'main/leave_review.html', {
        'form': form,
        'terminal': terminal,
        'show_modal': show_modal,
    })
