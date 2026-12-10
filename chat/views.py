import json
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.utils import timezone
from .models import ChatMessage

VALID_ROOMS = {
    'umum': {
        'name': 'Obrolan Umum',
        'desc': 'Diskusi santai, kenalan, dan info terbaru dari developer.',
    },
    'tanya-coding': {
        'name': 'Tanya Coding C++',
        'desc': 'Bingung error atau mentok di Code Challenge? Paste pertanyaanmu di sini.',
    },
}


def serialize_message(msg, current_user):
    local_time = timezone.localtime(msg.created_at)
    return {
        'id': msg.id,
        'username': msg.user.username,
        'is_dev': msg.user.is_superuser,
        'is_me': msg.user_id == current_user.id,
        'can_delete': current_user.is_superuser or msg.user_id == current_user.id,
        'message': msg.message,
        'time': local_time.strftime('%H:%M'),
        'date': local_time.strftime('%d %b'),
    }


@login_required
def chat_room_view(request, room_name='umum'):
    if room_name not in VALID_ROOMS:
        room_name = 'umum'

    # Ambil 60 pesan terakhir di room ini
    recent_msgs = list(
        ChatMessage.objects.select_related('user')
        .filter(room=room_name)
        .order_by('-created_at')[:60]
    )
    recent_msgs.reverse()

    context = {
        'room_name': room_name,
        'room_info': VALID_ROOMS[room_name],
        'rooms': VALID_ROOMS,
        'initial_messages': [serialize_message(m, request.user) for m in recent_msgs],
    }
    return render(request, 'chat/room.html', context)


@login_required
def fetch_messages_view(request, room_name):
    if room_name not in VALID_ROOMS:
        return JsonResponse({'messages': []})

    try:
        last_id = int(request.GET.get('last_id', 0))
    except ValueError:
        last_id = 0

    new_msgs = ChatMessage.objects.select_related('user').filter(
        room=room_name, id__gt=last_id
    )
    return JsonResponse({
        'messages': [serialize_message(m, request.user) for m in new_msgs]
    })


@login_required
@require_POST
def send_message_view(request, room_name):
    if room_name not in VALID_ROOMS:
        return JsonResponse({'error': 'Room tidak valid.'}, status=400)

    try:
        data = json.loads(request.body)
        text = data.get('message', '').strip()
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Format tidak valid.'}, status=400)

    if not text:
        return JsonResponse({'error': 'Pesan tidak boleh kosong.'}, status=400)

    if len(text) > 2000:
        return JsonResponse({'error': 'Pesan terlalu panjang (maksimal 2000 karakter).'}, status=400)

    msg = ChatMessage.objects.create(
        user=request.user,
        room=room_name,
        message=text,
    )
    return JsonResponse({'message': serialize_message(msg, request.user)})


@login_required
@require_POST
def delete_message_view(request, message_id):
    msg = get_object_or_404(ChatMessage, id=message_id)
    if not (request.user.is_superuser or msg.user_id == request.user.id):
        return JsonResponse({'error': 'Tidak punya izin menghapus pesan ini.'}, status=403)

    msg.delete()
    return JsonResponse({'ok': True, 'deleted_id': message_id})