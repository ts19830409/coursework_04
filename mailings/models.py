from django.db import models
from users.models import User


class Recipient(models.Model):
	"""Получатель рассылки"""
	email = models.EmailField(unique=True, verbose_name='Email')
	full_name = models.CharField(max_length=200, verbose_name='Ф.И.О.')
	comment = models.TextField(blank=True, null=True, verbose_name='Комментарий')
	owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='recipients', verbose_name='Владелец')
	
	class Meta:
		verbose_name = 'Получатель'
		verbose_name_plural = 'Получатели'
	
	def __str__(self):
		return f'{self.full_name} ({self.email})'


class Message(models.Model):
	"""Сообщение для рассылки"""
	subject = models.CharField(max_length=200, verbose_name='Тема письма')
	body = models.TextField(verbose_name='Тело письма')
	owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='messages', verbose_name='Владелец')
	
	class Meta:
		verbose_name = 'Сообщение'
		verbose_name_plural = 'Сообщения'
	
	def __str__(self):
		return self.subject


class Mailing(models.Model):
	"""Рассылка"""
	STATUS_CHOICES = [
		('created', 'Создана'),
		('started', 'Запущена'),
		('finished', 'Завершена'),
	]
	
	start_time = models.DateTimeField(verbose_name='Дата и время начала')
	end_time = models.DateTimeField(verbose_name='Дата и время окончания')
	status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='created', verbose_name='Статус')
	message = models.ForeignKey(Message, on_delete=models.CASCADE, verbose_name='Сообщение')
	recipients = models.ManyToManyField(Recipient, verbose_name='Получатели')
	owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='mailings', verbose_name='Владелец')
	
	class Meta:
		verbose_name = 'Рассылка'
		verbose_name_plural = 'Рассылки'
	
	def __str__(self):
		return f'Рассылка #{self.id}'
	
	def update_status(self):
		"""Динамическое обновление статуса"""
		from django.utils import timezone
		now = timezone.now()
		if now < self.start_time:
			new_status = 'created'
		elif self.start_time <= now <= self.end_time:
			new_status = 'started'
		else:
			new_status = 'finished'
		
		if self.status != new_status:
			self.status = new_status
			self.save()


class MailingAttempt(models.Model):
	"""Попытка отправки"""
	STATUS_CHOICES = [
		('success', 'Успешно'),
		('failure', 'Не успешно'),
	]
	
	attempt_time = models.DateTimeField(auto_now_add=True, verbose_name='Дата и время попытки')
	status = models.CharField(max_length=20, choices=STATUS_CHOICES, verbose_name='Статус')
	server_response = models.TextField(blank=True, null=True, verbose_name='Ответ почтового сервера')
	mailing = models.ForeignKey(Mailing, on_delete=models.CASCADE, related_name='attempts', verbose_name='Рассылка')
	
	class Meta:
		verbose_name = 'Попытка'
		verbose_name_plural = 'Попытки'
	
	def __str__(self):
		return f'Попытка #{self.id} ({self.status})'