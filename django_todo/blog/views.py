from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Blog
from .forms import BlogCreateForm
from django.contrib import messages

# ブログ記事一覧ビュー
class BlogListView(LoginRequiredMixin, ListView):
    model = Blog
    template_name = 'blog/index.html'

    def get_queryset(self):
        blogs = Blog.objects.filter(user=self.request.user).order_by('-updated_at')
        return blogs

# 詳細ページビュー
class BlogDetailView(LoginRequiredMixin, DetailView):
    model = Blog
    template_name = 'blog/detail.html'

# 新規作成ビュー
class BlogCreateView(LoginRequiredMixin, CreateView):
    model = Blog
    template_name = 'blog/create.html'
    form_class = BlogCreateForm
    success_url = reverse_lazy('blog:index')

    def form_valid(self, form):
        blog = form.save(commit=False)
        blog.user = self.request.user
        blog.save()
        messages.success(self.request, '記事を作成しました。')
        return super().form_valid(form)
    
    def form_invalid(self, form):
        messages.error(self.request, '記事の作成に失敗しました。')
        return super().form_invalid(form)
    
# 更新ビュー
class BlogUpdateView(LoginRequiredMixin, UpdateView):
    model = Blog
    template_name = 'blog/update.html'
    form_class = BlogCreateForm

    def get_success_url(self):
        return reverse_lazy('blog:index')
    
    def form_valid(self, form):
        messages.success(self.request, '記事を更新しました。')
        return super().form_valid(form)
    
    def form_invalid(self, form):
        messages.error(self.request, '記事の更新に失敗しました。')
        return super().form_invalid(form)

# 削除ビュー
class BlogDeleteView(LoginRequiredMixin, DeleteView):
    model = Blog
    template_name = 'blog/delete.html'
    success_url = reverse_lazy('blog:index')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, '記事を削除しました。')
        return super().delete(request, *args, **kwargs)