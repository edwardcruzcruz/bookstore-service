from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Author, Book
from django.utils import timezone

class AuthorAPITest(APITestCase):
    def setUp(self):
        self.author_data = {'name': 'J.K. Rowling', 'bio': 'Author of Harry Potter'}
        self.author = Author.objects.create(**self.author_data)

    def test_list_authors(self):
        url = reverse('author-list')  # DRF router name
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)

    def test_create_author(self):
        url = reverse('author-list')
        data = {'name': 'George R.R. Martin', 'bio': 'Author of Game of Thrones'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Author.objects.count(), 2)


class BookAPITest(APITestCase):
    def setUp(self):
        # Crear instancia de autor
        self.author = Author.objects.create(name='J.R.R. Tolkien', bio='Author of LOTR')
        # Usar los nombres correctos de los campos
        self.book_data = {
            'tittle': 'The Hobbit',
            'bio': 'Fantasy novel',
            'author': self.author,  # PASAR instancia, no ID
            'published_date': timezone.now().date()
        }
        self.book = Book.objects.create(**self.book_data)

    def test_list_books(self):
        url = reverse('book-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)

    def test_create_book(self):
        url = reverse('book-list')
        data = {
            'tittle': 'The Lord of the Rings',
            'bio': 'Epic fantasy',
            'author': self.author.id,  # En la API sí puedes usar ID
            'published_date': timezone.now().date()
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Book.objects.count(), 2)