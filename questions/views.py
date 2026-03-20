from django.shortcuts import render
from questions.models import Question

def quiz_view(request):
    questions = Question.objects.all()
    if request.method == "POST":
        score = 0
        total = questions.count()

        for q in questions:
            selected = request.POST.get(str(q.id))
            if selected == q.correct_answer:
                score += 1

        wrong = total - score

        return render(request, "result.html", {
            "score": score,
            "total": total,
            "wrong": wrong,
        })
    return render(request, "quiz.html", {"questions": questions})
