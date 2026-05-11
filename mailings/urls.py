from django.urls import path
from mailings.views import RecipientListView, RecipientCreateView, RecipientUpdateView, RecipientDeleteView
from mailings.views import MessageListView, MessageCreateView, MessageUpdateView, MessageDeleteView
from mailings.views import MailingListView, MailingCreateView, MailingUpdateView, MailingDeleteView
from mailings.views import HomeView
from mailings.views import send_mailing

app_name = 'mailings'

urlpatterns = [
	path('', HomeView.as_view(), name='home'),
	path('recipients/', RecipientListView.as_view(), name='recipient_list'),
	path('recipients/create/', RecipientCreateView.as_view(), name='recipient_create'),
	path('recipients/<int:pk>/update/', RecipientUpdateView.as_view(), name='recipient_update'),
	path('recipients/<int:pk>/delete/', RecipientDeleteView.as_view(), name='recipient_delete'),
]

urlpatterns += [
	path('messages/', MessageListView.as_view(), name='message_list'),
	path('messages/create/', MessageCreateView.as_view(), name='message_create'),
	path('messages/<int:pk>/update/', MessageUpdateView.as_view(), name='message_update'),
	path('messages/<int:pk>/delete/', MessageDeleteView.as_view(), name='message_delete'),
]

urlpatterns += [
	path('mailings/', MailingListView.as_view(), name='mailing_list'),
	path('mailings/create/', MailingCreateView.as_view(), name='mailing_create'),
	path('mailings/<int:pk>/update/', MailingUpdateView.as_view(), name='mailing_update'),
	path('mailings/<int:pk>/delete/', MailingDeleteView.as_view(), name='mailing_delete'),
	path('mailings/<int:pk>/send/', send_mailing, name='mailing_send'),
]
