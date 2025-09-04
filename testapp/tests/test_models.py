from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_model_creation(self):
        calculation = Calculation.objects.create(
            input1=5.0,
            input2=3.0,
            operation='+',
            result=8.0,
            user=self.user
        )
        self.assertEqual(calculation.input1, 5.0)
        self.assertEqual(calculation.input2, 3.0)
        self.assertEqual(calculation.operation, '+')
        self.assertEqual(calculation.result, 8.0)
        self.assertEqual(calculation.user, self.user)

    def test_operation_length_validation(self):
        with self.assertRaises(ValidationError):
            Calculation.objects.create(input1=5.0, input2=3.0, operation='++', user=self.user)

    def test_model_str_representation(self):
        calculation = Calculation.objects.create(
            input1=5.0,
            input2=3.0,
            operation='+',
            result=8.0,
            user=self.user
        )
        self.assertEqual(str(calculation), "5.0000000000 + 3.0000000000 = 8.0000000000")