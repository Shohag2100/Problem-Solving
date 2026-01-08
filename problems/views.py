from django.shortcuts import render, get_object_or_404, redirect
from .models import Problem, Solution
from .forms import SolutionForm

def problem_list(request):
    problems = Problem.objects.all()
    return render(request, 'problem_list.html', {'problems': problems})

def problem_detail(request, problem_id):
    problem = get_object_or_404(Problem, id=problem_id)
    solutions = Solution.objects.filter(problem=problem)

    if request.method == 'POST':
        form = SolutionForm(request.POST)
        if form.is_valid():
            # Save solution to the database
            solution = form.save(commit=False)
            solution.problem = problem
            solution.save()
            problem.solved = True
            problem.save()
            return redirect('problem_detail', problem_id=problem.id)

    else:
        form = SolutionForm()

    return render(request, 'problem_detail.html', {'problem': problem, 'solutions': solutions, 'form': form})

