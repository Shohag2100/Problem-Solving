from django.shortcuts import render, get_object_or_404
from .models import LeetCodeProblem, Solution, SubmittedProblem
from .forms import SubmittedProblemForm
from .solver import solve_problem


def problem_list(request):
    problems = LeetCodeProblem.objects.all()
    return render(request, 'problem_list.html', {'problems': problems})


def problem_detail(request, problem_id):
    problem = get_object_or_404(LeetCodeProblem, id=problem_id)
    solutions = Solution.objects.filter(problem=problem)
    return render(request, 'problem_detail.html', {'problem': problem, 'solutions': solutions})


def submit_problem(request):
    submitted = None
    if request.method == 'POST':
        form = SubmittedProblemForm(request.POST)
        if form.is_valid():
            sp = form.save(commit=False)
            # try to find existing problem by title or description
            match = None
            if sp.title:
                match_qs = LeetCodeProblem.objects.filter(title__icontains=sp.title)
                if match_qs.exists():
                    match = match_qs.first()
            if not match and sp.title:
                match_qs = LeetCodeProblem.objects.filter(description__icontains=sp.title)
                if match_qs.exists():
                    match = match_qs.first()

            if match:
                sol = Solution.objects.filter(problem=match).first()
                if sol:
                    sp.solution_text = sol.code
                    sp.solved = True
            else:
                result = solve_problem(sp.title, sp.description, sample_input=sp.sample_input, language=sp.language)
                sp.solution_text = result.get('solution', '')
                sp.solved = result.get('solved', False)

            sp.save()
            submitted = sp
            form = SubmittedProblemForm()
    else:
        form = SubmittedProblemForm()

    return render(request, 'submit_problem.html', {'form': form, 'submitted': submitted})
