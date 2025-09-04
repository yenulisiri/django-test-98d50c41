from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)
        self.calculation1 = Calculation.objects.create(input1=5.0, input2=3.0, operation='+', result=8.0, user=self.user)
        self.calculation2 = Calculation.objects.create(input1=2.5, input2=4.2, operation='*', result=10.5, user=self.user)

    def test_get_calculations(self):
        url = reverse('calculation-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    def test_post_calculation(self):
        url = reverse('calculation-list')
        data = {'input1': 10.0, 'input2': 2.0, 'operation': '-'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 3)
        self.assertEqual(Calculation.objects.last().result, 8.0)

    def test_post_calculation_division_by_zero(self):
        url = reverse('calculation-list')
        data = {'input1': 10.0, 'input2': 0.0, 'operation': '/'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data)

    def test_delete_calculation(self):
        url = reverse('calculation-detail', args=[self.calculation1.pk])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 1)

    def test_delete_calculation_not_found(self):
        url = reverse('calculation-detail', args=[999])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_reset_calculations(self):
        url = reverse('reset-calculation')
        response = self.client.post(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)