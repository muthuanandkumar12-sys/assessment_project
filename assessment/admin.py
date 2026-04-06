from django.contrib import admin
from .models import Student, Submission


class SubmissionInline(admin.StackedInline):
    model = Submission
    readonly_fields = ['submitted_at', 'answers']
    extra = 0


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['name', 'staff', 'course', 'time_slot', 'domain', 'created_at']
    list_filter = ['domain', 'staff', 'course']
    search_fields = ['name', 'staff', 'course']
    inlines = [SubmissionInline]


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ['student', 'submitted_at']
    list_filter = ['submitted_at', 'student__domain']
    search_fields = ['student__name', 'student__staff']
    readonly_fields = ['answers', 'submitted_at']
