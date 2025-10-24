from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from .models import ChatThread
User = get_user_model()
class BasicTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='secret123')
        token_res = self.client.post('/api/token/', {'username': 'testuser', 'password': 'secret123'}, format='json')
        self.token = token_res.data.get('access')
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.token}')
    def test_create_thread_and_chat(self):
        res = self.client.post('/api/threads/', {'title': 'hello'}, format='json')
        self.assertEqual(res.status_code, 201)
        thread_id = res.data['id']
        res2 = self.client.post(f'/api/threads/{thread_id}/chat/', {'message': 'test'}, format='json')
        self.assertEqual(res2.status_code, 200)
        self.assertIn('answer', res2.data)
