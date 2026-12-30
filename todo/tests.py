from django.test import TestCase
from django.urls import reverse

from todo.models import Tag, Task


class TodoTests(TestCase):
    def setUp(self) -> None:
        self.tag_home = Tag.objects.create(name="home")
        self.tag_work = Tag.objects.create(name="work")
        self.task_done = Task.objects.create(
            content="Old done task",
            is_done=True,
        )
        self.task_not_done = Task.objects.create(
            content="New active task",
            is_done=False,
        )
        self.task_not_done.tags.add(self.tag_home)

    def test_tag_str(self) -> None:
        self.assertEqual(str(self.tag_home), "home")

    def test_task_str(self) -> None:
        self.assertEqual(str(self.task_not_done), "New active task")

    def test_task_ordering_on_home_page(self) -> None:
        response = self.client.get(reverse("todo:index"))
        self.assertEqual(response.status_code, 200)
        tasks = list(response.context["task_list"])
        self.assertEqual(tasks[0], self.task_not_done)
        self.assertEqual(tasks[1], self.task_done)

    def test_toggle_task_status(self) -> None:
        url = reverse("todo:task-toggle", args=[self.task_not_done.id])
        response = self.client.post(url)
        self.assertRedirects(response, reverse("todo:index"))
        self.task_not_done.refresh_from_db()
        self.assertTrue(self.task_not_done.is_done)

    def test_create_task(self) -> None:
        url = reverse("todo:task-create")
        response = self.client.post(
            url,
            {
                "content": "Buy milk",
                "tags": [self.tag_home.id],
            },
        )
        self.assertRedirects(response, reverse("todo:index"))
        self.assertTrue(Task.objects.filter(content="Buy milk").exists())

    def test_tag_list_page(self) -> None:
        response = self.client.get(reverse("todo:tag-list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "home")
        self.assertContains(response, "work")

    def test_create_tag(self) -> None:
        url = reverse("todo:tag-create")
        response = self.client.post(url, {"name": "shop"})
        self.assertRedirects(response, reverse("todo:tag-list"))
        self.assertTrue(Tag.objects.filter(name="shop").exists())
