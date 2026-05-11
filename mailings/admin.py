from django.contrib import admin
from mailings.models import Recipient, Message, Mailing, MailingAttempt

@admin.register(Recipient)
class RecipientAdmin(admin.ModelAdmin):
    list_display = ['email', 'full_name', 'owner']
    search_fields = ['email', 'full_name']

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ['subject', 'owner']

@admin.register(Mailing)
class MailingAdmin(admin.ModelAdmin):
    list_display = ['id', 'status', 'start_time', 'end_time', 'owner']

@admin.register(MailingAttempt)
class MailingAttemptAdmin(admin.ModelAdmin):
    list_display = ['id', 'mailing', 'status', 'attempt_time']