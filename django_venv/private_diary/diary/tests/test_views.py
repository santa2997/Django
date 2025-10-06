from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse_lazy

from ..models import Diary


class LoggedInTestCase(TestCase):
    def setUp(self):
        # テストメソッド実行前の事前設定
        self.password = 'celeritas1'
        self.test_user = get_user_model().objects.create_user(
            username='test1user',
            email='test1user@example.com',
            password=self.password
        )

        self.client.login(email=self.test_user.email, password=self.password)


class TestDiaryCreateView(LoggedInTestCase):
    """ DiaryCreateView用のテストクラス """
    def test_create_diary_success(self):
        """ 日記作成処理が成功することを検証 """
        params = {'title': 'テストタイトル', 'content': '本文', 'photo1': '', 'photo2': '', 'photo3': ''}
        # 新規日記作成
        response = self.client.post(reverse_lazy('diary:diary_create'), params)
        # 日記一覧ページへのリダイレクト
        self.assertRedirects(response, reverse_lazy('diary:diary_list'))
        # 日記データがデータベースに登録されたか
        self.assertEqual(Diary.objects.filter(title='テストタイトル').count(), 1)

    def test_create_diary_failure(self):
        """ 日記作成処理が失敗することを検証 """
        response = self.client.post(reverse_lazy('diary:diary_create'))
        # 必須フォームフィールドが未入力なのでエラーになることを確認
        self.assertFormError(response, 'form', 'title', 'このフィールドは必須です。')


class TestDiaryUpdateView(LoggedInTestCase):
    """ DiaryUpdateView用のテストクラス """
    def test_update_diary_success(self):
        """ 日記編集処理が成功することを検証 """
        diary = Diary.objects.create(user=self.test_user, title='タイトル編集前')
        params = {'title': 'タイトル編集後'}
        response = self.client.post(reverse_lazy('diary:diary_update', kwargs={'pk': diary.pk}), params)
        # 日記詳細ページへのリダイレクトを確認
        self.assertRedirects(response, reverse_lazy('diary:diary_detail', kwargs={'pk': diary.pk}))
        # 日記データが編集されたか確認
        self.assertEqual(Diary.objects.get(pk=diary.pk).title, 'タイトル編集後')

    def test_update_diary_failure(self):
        """ 日記編集処理が失敗することを検証 """
        response = self.client.post(reverse_lazy('diary:diary_update', kwargs={'pk': 999}))
        # 存在しない日記データを編集しようとしてエラーになることを確認
        self.assertEqual(response.status_code, 404)


class TestDiaryDeleteView(LoggedInTestCase):
    """ DiaryDeleteView用のテストクラス """
    def test_delete_diary_success(self):
        """ 日記削除処理が成功することを検証 """
        diary = Diary.objects.create(user=self.test_user, title='タイトル')
        response = self.client.post(reverse_lazy('diary:diary_delete', kwargs={'pk': diary.pk}))
        # 日記一覧ページへのリダイレクトを確認
        self.assertRedirects(response, reverse_lazy('diary:diary_list'))
        # 日記データが削除されたか確認
        self.assertEqual(Diary.objects.filter(pk=diary.pk).count(), 0)

    def test_delete_diary_failure(self):
        """ 日記削除処理が失敗することを検証 """
        response = self.client.post(reverse_lazy('diary:diary_delete', kwargs={'pk': 999}))
        # 存在しない日記データを削除しようとしてエラーになることを確認
        self.assertEqual(response.status_code, 404)