from django.test import TestCase
from rest_framework.test import APIClient

from post.models import Post
from users.models import UserAccount


class FeedPostsTests(TestCase):
    def test_anonymous_feed_includes_posts_not_applied(self):
        user = UserAccount.objects.create_user(
            email='author@example.com',
            password='test-password',
            username='author',
            first_name='Test',
            last_name='Author',
        )
        Post.objects.create(user=user, content='Sample feed post')

        response = APIClient().get('/api/post/feed/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data['posts']), 1)
        self.assertFalse(response.data['posts'][0]['is_applied'])
