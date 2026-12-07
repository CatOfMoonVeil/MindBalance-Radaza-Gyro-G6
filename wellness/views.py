import json
from datetime import timedelta
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError, transaction
from django.db.models import Avg, Count
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import WellnessLogForm
from .models import WellnessLog


def is_admin_user(user):
    return (
        user.is_superuser
        or user.is_staff
        or getattr(user, 'is_administrator', False)
        or getattr(user, 'role', '').lower() == 'admin'
    )


@login_required
def log_list(request):
    logs = WellnessLog.objects.filter(user=request.user).prefetch_related('triggers')
    stats = logs.aggregate(
        avg_stress=Avg('stress_level'),
        avg_sleep=Avg('sleep_hours'),
        total_logs=Count('id'),
    )
    return render(request, 'wellness/log_list.html', {'logs': logs, 'stats': stats})


@login_required
def log_create(request):
    if request.method == 'POST':
        form = WellnessLogForm(request.POST, user=request.user)
        if form.is_valid():
            try:
                with transaction.atomic():
                    log = form.save(commit=False)
                    log.user = request.user
                    log.save()
                    form.save_m2m()
                messages.success(request, f"Wellness log for {log.log_date} saved.")
                return redirect('wellness:log_list')
            except IntegrityError:
                messages.error(request, "You already have a wellness log for this date.")
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = WellnessLogForm(user=request.user)
    return render(request, 'wellness/log_form.html', {'form': form, 'action': 'New'})


@login_required
def log_update(request, pk):
    log = get_object_or_404(WellnessLog, pk=pk, user=request.user)
    if request.method == 'POST':
        form = WellnessLogForm(request.POST, instance=log, user=request.user)
        if form.is_valid():
            try:
                with transaction.atomic():
                    form.save()
                messages.success(request, f"Wellness log for {log.log_date} updated.")
                return redirect('wellness:log_list')
            except IntegrityError:
                messages.error(request, "A wellness log for that date already exists.")
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = WellnessLogForm(instance=log, user=request.user)
    return render(request, 'wellness/log_form.html', {'form': form, 'action': 'Edit'})


@login_required
def log_delete(request, pk):
    log = get_object_or_404(WellnessLog, pk=pk, user=request.user)
    if request.method == 'POST':
        date_str = str(log.log_date)
        log.delete()
        messages.success(request, f"Wellness log for {date_str} deleted.")
        return redirect('wellness:log_list')
    return render(request, 'wellness/log_confirm_delete.html', {'log': log})


@login_required
def weekly_trends(request):
    seven_days_ago = timezone.localdate() - timedelta(days=6)
    logs = list(
        WellnessLog.objects.filter(
            user=request.user,
            log_date__gte=seven_days_ago,
        ).order_by('log_date')
    )

    context = {
        'logs': logs,
        'log_count': len(logs),
        'needs_more_data': len(logs) < 2,
        'labels_json': json.dumps([str(log.log_date) for log in logs]),
        'stress_json': json.dumps([log.stress_level for log in logs]),
        'sleep_json': json.dumps([float(log.sleep_hours) for log in logs]),
        'workload_json': json.dumps([log.academic_workload for log in logs]),
    }
    return render(request, 'wellness/weekly_trends.html', context)


@login_required
def admin_analytics(request):
    if not is_admin_user(request.user):
        messages.error(request, "Access denied. Administrators only.")
        return redirect('wellness:log_list')

    all_logs = WellnessLog.objects.all()
    summary = all_logs.aggregate(
        total_logs=Count('id'),
        active_students=Count('user', distinct=True),
        avg_stress=Avg('stress_level'),
        avg_sleep=Avg('sleep_hours'),
    )
    high_stress_count = all_logs.filter(stress_level__gte=8).count()
    return render(request, 'wellness/admin_analytics.html', {
        'summary': summary,
        'high_stress_count': high_stress_count,
    })