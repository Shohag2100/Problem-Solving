from django.db import models

class Problem(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    difficulty = models.CharField(max_length=50, choices=[('Easy', 'Easy'), ('Medium', 'Medium'), ('Hard', 'Hard')])
    problem_url = models.URLField()  # Link to the problem on LeetCode
    solved = models.BooleanField(default=False)  # Track if it's solved

    def __str__(self):
        return self.title

class Solution(models.Model):
    problem = models.ForeignKey(Problem, on_delete=models.CASCADE)
    code = models.TextField()  # Store the solution code
    time_complexity = models.CharField(max_length=50)
    space_complexity = models.CharField(max_length=50)
    submission_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Solution for {self.problem.title}"
