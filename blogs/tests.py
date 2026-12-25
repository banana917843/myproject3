from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import BlogPost

User = get_user_model()


class BlogAccessTests(TestCase):
    def setUp(self):
        self.mina = User.objects.create_user(username="mina", password="pass12345")
        self.kai = User.objects.create_user(username="kai", password="pass12345")
        self.post = BlogPost.objects.create(
            title="第一篇短文", text="这是公开可见的正文。", owner=self.mina
        )

    # 第 4 页：访客可以打开首页并阅读文章
    def test_guest_can_read_homepage_and_post(self):
        response = self.client.get(reverse("blogs:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "第一篇短文")
        self.assertContains(response, "这是公开可见的正文。")
        self.assertContains(response, self.post.date_added.strftime("%Y-%m-%d"))
        detail = self.client.get(reverse("blogs:post_detail", args=[self.post.id]))
        self.assertEqual(detail.status_code, 200)
        self.assertContains(detail, "这是公开可见的正文。")

    # 第 4 页：访客新增/编辑必须要求登录
    def test_guest_must_sign_in_to_add_or_edit(self):
        for url in (
            reverse("blogs:new_post"),
            reverse("blogs:edit_post", args=[self.post.id]),
        ):
            response = self.client.get(url)
            self.assertEqual(response.status_code, 302)
            self.assertIn("/accounts/login/", response.url)

    # 第 3 页：新增表单保存后多一篇文章，owner 为当前登录用户
    def test_author_can_create_post_with_session_owner(self):
        self.client.force_login(self.mina)
        before = BlogPost.objects.count()
        response = self.client.post(
            reverse("blogs:new_post"),
            {"title": "新文章标题", "text": "新文章正文"},
        )
        self.assertRedirects(response, reverse("blogs:index"))
        self.assertEqual(BlogPost.objects.count(), before + 1)
        created = BlogPost.objects.get(title="新文章标题")
        self.assertEqual(created.owner, self.mina)
        self.assertIsNotNone(created.date_added)
        # 刷新后仍在
        self.assertContains(self.client.get(reverse("blogs:index")), "新文章正文")

    # 第 3 页：编辑表单预填原值，保存后只更新同一条记录
    def test_author_can_edit_same_post(self):
        self.client.force_login(self.mina)
        url = reverse("blogs:edit_post", args=[self.post.id])
        get_response = self.client.get(url)
        self.assertEqual(get_response.status_code, 200)
        self.assertContains(get_response, "第一篇短文")

        before = BlogPost.objects.count()
        original_date = self.post.date_added
        response = self.client.post(
            url, {"title": "改过的标题", "text": "这是公开可见的正文。"}
        )
        self.assertRedirects(response, reverse("blogs:index"))
        self.assertEqual(BlogPost.objects.count(), before)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "改过的标题")
        self.assertEqual(self.post.owner, self.mina)
        self.assertEqual(self.post.date_added, original_date)
        self.assertContains(self.client.get(reverse("blogs:index")), "改过的标题")

    # 第 4 页：其他账号尝试编辑（GET 和伪造 POST）都被拒绝
    def test_other_user_cannot_edit_post(self):
        self.client.force_login(self.kai)
        url = reverse("blogs:edit_post", args=[self.post.id])
        self.assertEqual(self.client.get(url).status_code, 403)
        self.assertEqual(
            self.client.post(url, {"title": "被篡改", "text": "不应保存"}).status_code,
            403,
        )
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "第一篇短文")
