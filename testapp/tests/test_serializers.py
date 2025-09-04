from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer
from rest_framework.exceptions import ValidationError

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.valid_data = {
            'input1': 5.0,
            'input2': 3.0,
            'operation': '+'
        }
        self.invalid_data = {
            'input1': 5.0,
            'input2': 0.0,
            'operation': '/'
        }

    def test_serializer_valid_data(self):
        serializer = CalculationSerializer(data=self.valid_data, context={'request': type('Request', (object,), {'user': self.user})()})
        self.assertTrue(serializer.is_valid())
        calculation = serializer.create(serializer.validated_data)
        self.assertEqual(calculation.result, 8.0)
        self.assertEqual(calculation.user, self.user)


    def test_serializer_invalid_operation(self):
        invalid_data = {'input1': 5.0, 'input2': 3.0, 'operation': '$'}
        serializer = CalculationSerializer(data=invalid_data, context={'request': type('Request', (object,), {'user': self.user})()})
        self.assertFalse(serializer.is_valid())
        self.assertIn('operation', serializer.errors)

    def test_serializer_division_by_zero(self):
        invalid_data = {'input1': 5.0, 'input2': 0.0, 'operation': '/'}
        serializer = CalculationSerializer(data=invalid_data, context={'request': type('Request', (object,), {'user': self.user})()})
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)

    def test_serializer_decimal_precision(self):
        valid_data = {'input1': 2.5, 'input2': 4.2, 'operation': '*'}
        serializer = CalculationSerializer(data=valid_data, context={'request': type('Request', (object,), {'user': self.user})()})
        self.assertTrue(serializer.is_valid())
        calculation = serializer.create(serializer.validated_data)
        self.assertEqual(calculation.result, 10.5)

    def test_serializer_large_number_multiplication(self):
        valid_data = {'input1': 999999999.0, 'input2': 999999999.0, 'operation': '*'}
        serializer = CalculationSerializer(data=valid_data, context={'request': type('Request', (object,), {'user': self.user})()})
        self.assertTrue(serializer.is_valid())
        calculation = serializer.create(serializer.validated_data)
        self.assertEqual(calculation.result, 999999998000000001.0)