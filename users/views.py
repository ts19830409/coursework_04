from django.urls import reverse_lazy
from django.views.generic.edit import CreateView
from django.conf import settings
from django.core.mail import send_mail
from users.models import User
from users.forms import UserRegisterForm


class RegisterView(CreateView):
	model = User
	form_class = UserRegisterForm
	template_name = 'users/register.html'
	success_url = reverse_lazy('users:login')
	
	def form_valid(self, form):
		user = form.save()
		send_mail(
			'Добро пожаловать!',
			'Вы успешно зарегистрировались.',
			settings.DEFAULT_FROM_EMAIL,
			[user.email],
			fail_silently=False,
		)
		return super().form_valid(form)