from django.test import TestCase
from django.urls import reverse
from .forms import StudentForm
from .models import Student


class RegistrationTests(TestCase):
    def setUp(self):
        self.data = {'first_name': 'ანა', 'last_name': 'გიორგაძე',
                     'email': 'ana@example.com', 'age': 20, 'course': 'Python'}

    def test_get(self):
        response = self.client.get(reverse('students_app:register'))
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.context['form'].is_bound)

    def test_valid_post(self):
        response = self.client.post(reverse('students_app:register'), self.data)
        self.assertRedirects(response, reverse('students_app:success'))
        self.assertEqual(Student.objects.count(), 1)

    def test_age_limits(self):
        for age in [16, 60]:
            self.assertTrue(StudentForm({**self.data, 'age': age}).is_valid())
        for age in [15, 61]:
            form = StudentForm({**self.data, 'age': age})
            self.assertFalse(form.is_valid())
            self.assertIn('age', form.errors)

    def test_invalid_post(self):
        response = self.client.post(reverse('students_app:register'), {})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['form'].errors), 5)
        self.assertEqual(Student.objects.count(), 0)
