import json
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.utils import timezone
from courses.models import LessonProgress
from .models import Challenge, ChallengeSubmission
from .services import evaluate_challenge


@login_required
@require_POST
def submit_challenge_view(request, challenge_id):
    challenge = get_object_or_404(Challenge, id=challenge_id)

    try:
        payload = json.loads(request.body)
        code = payload.get("code", "")
    except json.JSONDecodeError:
        return JsonResponse({"error": "Format data tidak valid."}, status=400)

    if not code.strip():
        return JsonResponse({"error": "Kode tidak boleh kosong!"}, status=400)

    # Jalankan kode di sandbox & cek semua test case
    evaluation = evaluate_challenge(challenge, code)

    # Simpan riwayat percobaan ke database
    ChallengeSubmission.objects.create(
        user=request.user,
        challenge=challenge,
        submitted_code=code,
        passed=evaluation["all_passed"],
        output_log=evaluation["output_log"],
    )

    # Jika lulus semua test case, otomatis tandai materi ini selesai!
    if evaluation["all_passed"]:
        progress, _ = LessonProgress.objects.get_or_create(
            user=request.user,
            lesson=challenge.lesson,
        )
        progress.is_completed = True
        progress.completed_at = timezone.now()
        progress.save()

    return JsonResponse({
        "all_passed": evaluation["all_passed"],
        "results": evaluation["results"],
    })