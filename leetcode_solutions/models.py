from django.db import models

class LeetCodeProblem(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    difficulty = models.CharField(max_length=50, choices=[('Easy', 'Easy'), ('Medium', 'Medium'), ('Hard', 'Hard')])
    problem_url = models.URLField()  # Link to the problem on LeetCode

    def __str__(self):
        return self.title

class Solution(models.Model):
    problem = models.ForeignKey(LeetCodeProblem, on_delete=models.CASCADE)
    code = models.TextField()  # Store the solution code (or link to GitHub repo)
    time_complexity = models.CharField(max_length=50)
    space_complexity = models.CharField(max_length=50)

    def __str__(self):
        return f"Solution for {self.problem.title}"


class SubmittedProblem(models.Model):
    title = models.CharField(max_length=255, blank=True)
    description = models.TextField()
    input_format = models.TextField(blank=True)
    output_format = models.TextField(blank=True)
    constraints = models.TextField(blank=True)
    sample_input = models.TextField(blank=True)
    sample_output = models.TextField(blank=True)
    language = models.CharField(max_length=50, choices=[('python', 'Python'), ('cpp', 'C++'), ('java', 'Java')], default='python')
    solved = models.BooleanField(default=False)
    solution_text = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title or f"Submission {self.id}"
