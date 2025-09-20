from django.contrib import admin
from .models import Employee, Task

class TaskInline(admin.TabularInline):
    model = Task
    extra = 1
    fields = ('title', 'description', 'due_date', 'status')

class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'department', 'joining_date')
    inlines = [TaskInline]

class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'employee_name', 'status', 'due_date', 'days_left')
    search_fields = ['title']
    list_filter = ['status']

    def employee_name(self, obj):
        return obj.employee.name
    employee_name.short_description = 'Assigned Employee'

    def days_left(self, obj):
        return obj.days_left()
    days_left.short_description = 'Days Left'

admin.site.register(Employee, EmployeeAdmin)
admin.site.register(Task, TaskAdmin)
