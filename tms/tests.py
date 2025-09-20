from django.test import TestCase
from .models import Employee, Task
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import timedelta

class EmployeeTaskModelTest(TestCase):
    def setUp(self):
        self.emp = Employee.objects.create(
            name='John Doe',
            email='john@example.com',
            department='IT',
            joining_date=timezone.now().date()
        )

    def test_assign_max_pending_tasks(self):
        for i in range(5):
            Task.objects.create(
                title=f'Task {i}',
                description='Test',
                due_date=timezone.now().date() + timedelta(days=5),
                status='Pending',
                employee=self.emp
            )
        # 6th pending task should raise ValidationError
        task = Task(
            title='Task 6',
            description='Test',
            due_date=timezone.now().date() + timedelta(days=5),
            status='Pending',
            employee=self.emp
        )
        with self.assertRaises(ValidationError):
            task.clean()

    def test_days_left_calculation(self):
        task = Task.objects.create(
            title='Test Task',
            description='Test',
            due_date=timezone.now().date() + timedelta(days=3),
            status='Pending',
            employee=self.emp
        )
        self.assertEqual(task.days_left(), 3)

    def test_cascade_delete_tasks(self):
        task = Task.objects.create(
            title='Test Task',
            description='Test',
            due_date=timezone.now().date() + timedelta(days=3),
            status='Pending',
            employee=self.emp
        )
        self.emp.delete()
        self.assertFalse(Task.objects.filter(pk=task.pk).exists())
