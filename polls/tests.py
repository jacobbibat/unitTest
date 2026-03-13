from django.test import TestCase, SimpleTestCase, TransactionTestCase, LiveServerTestCase
from django.utils import timezone
from .models import Question
import requests


class SimpleTests(SimpleTestCase):
    def test_basic_math(self):
        self.assertEqual(1 + 1, 2)


class QuestionModelTests(TestCase):
    def test_question_str(self):
        q = Question(question_text="What is new?", pub_date=timezone.now())
        self.assertEqual(str(q), "What is new?")

    def test_question_text_not_empty(self):
        q = Question(question_text="Sample question", pub_date=timezone.now())
        self.assertTrue(q.question_text != "")


class QuestionTransactionTests(TransactionTestCase):
    def test_create_question(self):
        Question.objects.create(
            question_text="Transaction test question",
            pub_date=timezone.now()
        )
        self.assertEqual(Question.objects.count(), 1)


class LiveServerTests(LiveServerTestCase):
    def test_live_server_response(self):
        response = requests.get(self.live_server_url)
        self.assertEqual(response.status_code, 404)