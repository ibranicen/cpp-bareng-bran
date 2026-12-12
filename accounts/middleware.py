from datetime import timedelta
from django.utils import timezone
from .models import MemberActivity


class TrackMemberActivityMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated and not request.path.startswith(('/static/', '/media/', '/admin/')):
            now = timezone.now()
            last_ping = request.session.get('last_activity_ping')

            # Update ke database maksimal tiap 5 menit (300 detik)
            if not last_ping or (now.timestamp() - last_ping) >= 300:
                today = timezone.localdate()
                activity, _ = MemberActivity.objects.get_or_create(user=request.user)

                if activity.last_active_date != today:
                    activity.active_days += 1
                    activity.activity_points += 10
                    activity.last_active_date = today
                else:
                    activity.activity_points += 1

                activity.last_active = now
                activity.save()
                request.session['last_activity_ping'] = now.timestamp()

        return self.get_response(request)