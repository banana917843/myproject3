# Project 3 · 个人博客（Django）

一位作者的个人博客：首页做自我介绍并按日期列出全部博文，所有内容公开可读；作者登录后可以发布和编辑文章，且只能编辑自己写的文章。

## 1. 环境与依赖

- Python 3.10+（已在 Python 3.13 验证）
- Django 5.2（`requirements.txt`）

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows；macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## 2. 本地运行

```bash
python manage.py migrate
python manage.py createsuperuser      # 按提示创建超级用户，用于 /admin/ 录入两篇初始文章
python manage.py runserver
```

浏览器打开 http://127.0.0.1:8000/ 查看首页，http://127.0.0.1:8000/admin/ 进入管理后台。

**快速准备演示数据**（可选，一次创建超级用户、两个普通账号和两篇初始文章，可重复执行不重复创建）：

```bash
python manage.py seed_demo
```

演示账号（仅用于本地演示，提交前可自行修改密码）：

| 账号 | 密码 | 用途 |
|---|---|---|
| `admin` | `admin123456` | 超级用户，在管理后台录入两篇初始短文 |
| `mina` | `demo123456` | 演示作者：发布文章并修改自己的标题 |
| `kai` | `demo123456` | 演示另一账号：尝试修改 Mina 的文章应被拒绝 |

若要改首页的自我介绍，编辑 `blogs/views.py` 顶部的 `AUTHOR_NAME` 和 `AUTHOR_BIO`。

运行测试：

```bash
python manage.py test
```

## 3. 页面与数据流

| 页面 / URL | 视图 | 模板 | 权限 |
|---|---|---|---|
| `/` | `blogs.views.index` | `blogs/index.html` | 公开，按 `date_added` 倒序列出全部博文 |
| `/posts/<id>/` | `blogs.views.post_detail` | `blogs/post_detail.html` | 公开，阅读全文 |
| `/posts/new/` | `blogs.views.new_post` | `blogs/new_post.html` | 需登录；`NewPostForm` + `commit=False` 设置 `owner=request.user` |
| `/posts/<id>/edit/` | `blogs.views.edit_post` | `blogs/edit_post.html` | 需登录且 `post.owner == request.user`；先校验再处理 `EditPostForm(instance=post)` |
| `/accounts/login/`、`/accounts/logout/` | Django 内置认证视图 | `registration/login.html` | 登录/退出 |

数据模型 `blogs.models.BlogPost`：`title`（标题）、`text`（全文）、`date_added`（`auto_now_add=True` 创建时间）、`owner`（外键关联 `AUTH_USER_MODEL`）。

## 4. 作业要求对照与演示步骤

1. **访客读文章**：用无痕窗口打开首页，可见作者自我介绍、全部带日期的文章和全文；点击标题可打开正文。
2. **访客写/改文章**：在未登录状态访问 `/posts/new/` 或任一 `/posts/<id>/edit/`，会跳转到登录页。
3. **作者新增并编辑**：登录 `mina`，用"写新文章"发布一篇，再点"编辑"修改标题并刷新——文章总数不变，同一篇显示新标题，`owner` 与 `date_added` 不变（可在 `/admin/` 核对）。
4. **跨账号拒绝**：换无痕窗口登录 `kai`，直接访问 Mina 文章的 `/posts/<id>/edit/` 或伪造 POST 提交，服务器返回 403，标题未被改动。

## 5. PDF 报告写作提纲（报告占 70 分）

- 目标与需求对照、提交版本号
- 页面与数据关系（上表可直接改成流程图）
- 关键实现说明：新增与更新的区别、`owner` 由登录会话赋值、编辑视图先校验所有权再处理表单、前端按钮与后端权限一致
- 个人改动与参考资料、素材来源
- 验证证据截图，按"谁登录 → 做了什么 → 结果怎样"排列：①公开首页与带日期文章列表 ②作者保存后的编辑结果 ③另一账号尝试同样编辑被拒

计分：项目得分 =（代码 30 分 + 报告 70 分）× 面试系数（0.6–1.0）；本作业不要求公网部署，本地可运行验收。
