"""Create demo accounts and the two starter posts (idempotent)."""

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from blogs.models import BlogPost

User = get_user_model()


class Command(BaseCommand):
    help = "Create demo users (admin, mina, kai) and two starter posts."

    def handle(self, *args, **options):
        admin, created = User.objects.get_or_create(
            username="admin",
            defaults={"is_staff": True, "is_superuser": True},
        )
        if created:
            admin.set_password("admin123456")
            admin.save()

        for name in ("mina", "kai"):
            user, created = User.objects.get_or_create(username=name)
            if created:
                user.set_password("demo123456")
                user.save()

        starters = [
            (
                "用 Django 搭建个人博客的第一步",
                "记录了创建项目、应用和数据模型的过程，也踩过迁移忘记执行的小坑。",
            ),
            (
                "我的校园观察：图书馆的傍晚",
                "期末周里，傍晚六点的图书馆总有一种安静又热闹的气氛，于是写下这点随笔。",
            ),
        ]
        for title, text in starters:
            BlogPost.objects.get_or_create(title=title, defaults={"text": text, "owner": admin})

        self.stdout.write(self.style.SUCCESS("演示数据已就绪：admin / admin123456，mina、kai / demo123456"))
