from .models import UserProfile
from courses.models import Lesson
from projects.models import FinalProject
from chat.models import ChatMessage 


def notification_badges(request):
    if not request.user.is_authenticated:
        return {}

    profile, _ = UserProfile.objects.get_or_create(user=request.user)

    latest_chat = ChatMessage.objects.order_by('-id').first()
    latest_lesson = Lesson.objects.order_by('-id').first()
    latest_project = FinalProject.objects.order_by('-id').first()

    return {
        'user_profile': profile,
        'has_new_chat': bool(
            latest_chat
            and latest_chat.id > profile.last_seen_chat_id
            and latest_chat.user_id != request.user.id
        ),
        'has_new_lesson': bool(latest_lesson and latest_lesson.id > profile.last_seen_lesson_id),
        'has_new_project': bool(latest_project and latest_project.id > profile.last_seen_project_id),
    }