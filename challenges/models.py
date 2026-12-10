from django.db import models
from django.contrib.auth.models import User
from courses.models import Lesson

DEFAULT_CPP_CODE = """#include <iostream>
using namespace std;

int main() {
    // Tulis kodemu di sini
    return 0;
}
"""

class Challenge(models.Model):
    lesson = models.OneToOneField(Lesson, on_delete=models.CASCADE, related_name='challenge')
    title = models.CharField(max_length=200)
    instructions = models.TextField()
    starter_code = models.TextField(default=DEFAULT_CPP_CODE)

    def __str__(self):
        return f"Challenge: {self.title}"


class TestCase(models.Model):
    challenge = models.ForeignKey(Challenge, on_delete=models.CASCADE, related_name='test_cases')
    input_data = models.TextField(blank=True, help_text="Input stdin untuk program C++ (kosongkan jika tidak ada)")
    expected_output = models.TextField(help_text="Output yang diharapkan")
    is_hidden = models.BooleanField(default=False, help_text="Sembunyikan test case ini dari user")

    def __str__(self):
        return f"TestCase untuk {self.challenge.title}"


class ChallengeSubmission(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    challenge = models.ForeignKey(Challenge, on_delete=models.CASCADE)
    submitted_code = models.TextField()
    passed = models.BooleanField(default=False)
    output_log = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        status = "LULUS" if self.passed else "GAGAL"
        return f"{self.user.username} - {self.challenge.title} ({status})"