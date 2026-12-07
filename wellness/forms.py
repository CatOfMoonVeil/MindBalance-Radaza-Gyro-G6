from django import forms
from django.utils import timezone
from .models import WellnessLog, StressTrigger


class WellnessLogForm(forms.ModelForm):
    triggers = forms.ModelMultipleChoiceField(
        queryset=StressTrigger.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
    )

    class Meta:
        model = WellnessLog
        fields = [
            'log_date',
            'sleep_hours',
            'mood',
            'stress_level',
            'academic_workload',
            'triggers',
            'notes',
        ]
        widgets = {
            'log_date': forms.DateInput(attrs={'type': 'date'}),
            'sleep_hours': forms.NumberInput(attrs={'step': '0.5', 'min': '0', 'max': '24'}),
            'stress_level': forms.NumberInput(attrs={'min': '1', 'max': '10'}),
            'academic_workload': forms.NumberInput(attrs={'min': '1', 'max': '10'}),
            'notes': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Optional reflection on today...'}),
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user

    def clean_log_date(self):
        log_date = self.cleaned_data.get('log_date')
        if not log_date:
            raise forms.ValidationError("Log date is required.")
        if log_date > timezone.localdate():
            raise forms.ValidationError("You cannot log a future date.")
        if self.user:
            qs = WellnessLog.objects.filter(user=self.user, log_date=log_date)
            if self.instance.pk:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise forms.ValidationError("You already have a wellness log for this date.")
        return log_date

    def clean_sleep_hours(self):
        hours = self.cleaned_data.get('sleep_hours')
        if hours is None or hours < 0 or hours > 24:
            raise forms.ValidationError("Sleep hours must be between 0 and 24.")
        return hours

    def clean_stress_level(self):
        stress = self.cleaned_data.get('stress_level')
        if stress is None or stress < 1 or stress > 10:
            raise forms.ValidationError("Stress level must be between 1 and 10.")
        return stress

    def clean_academic_workload(self):
        workload = self.cleaned_data.get('academic_workload')
        if workload is None or workload < 1 or workload > 10:
            raise forms.ValidationError("Academic workload must be between 1 and 10.")
        return workload

    def clean_notes(self):
        notes = self.cleaned_data.get('notes', '')
        return notes.strip()