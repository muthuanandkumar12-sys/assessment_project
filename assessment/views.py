import json
import random
import copy
import traceback
from pathlib import Path
from django.shortcuts import render, redirect
from django.utils import timezone
from django.conf import settings
from django.contrib import messages

from .models import Student, Submission, DOMAIN_CHOICES
from .excel_export import export_submission
from .questions import QUESTION_BANK


def get_shuffled_questions(domain):
    """Return shuffled questions for a domain with MCQ options shuffled."""
    if domain not in QUESTION_BANK:
        return []
    bank = QUESTION_BANK[domain]
    questions = []
    mcq_list = copy.deepcopy(bank.get('mcq', []))
    random.shuffle(mcq_list)
    for q in mcq_list:
        random.shuffle(q['options'])
        q['type'] = 'mcq'
        questions.append(q)
    reasoning_list = copy.deepcopy(bank.get('reasoning', []))
    random.shuffle(reasoning_list)
    for q in reasoning_list:
        q['type'] = 'reasoning'
        questions.append(q)
    coding_list = copy.deepcopy(bank.get('coding', []))
    random.shuffle(coding_list)
    for q in coding_list:
        q['type'] = 'coding'
        questions.append(q)
    return questions


def get_all_questions_for_domain(domain):
    """Return all questions for a domain (unshuffled) as a dict keyed by id."""
    if domain not in QUESTION_BANK:
        return {}
    bank = QUESTION_BANK[domain]
    all_q = {}
    for q in bank.get('mcq', []):
        all_q[q['id']] = dict(q, type='mcq')
    for q in bank.get('reasoning', []):
        all_q[q['id']] = dict(q, type='reasoning')
    for q in bank.get('coding', []):
        all_q[q['id']] = dict(q, type='coding')
    return all_q


def student_form(request):
    domains = [choice[0] for choice in DOMAIN_CHOICES]
    return render(request, 'assessment/student_form.html', {'domains': domains})


def questions_page(request):
    if request.method != 'POST':
        return redirect('student_form')

    name      = request.POST.get('name', '').strip()
    staff     = request.POST.get('staff', '').strip()
    course    = request.POST.get('course', '').strip()
    time_slot = request.POST.get('time_slot', '').strip()
    domain    = request.POST.get('domain', '').strip()

    if not all([name, staff, course, time_slot, domain]):
        messages.error(request, 'All fields are required.')
        return redirect('student_form')

    valid_domains = [choice[0] for choice in DOMAIN_CHOICES]
    if domain not in valid_domains:
        messages.error(request, 'Invalid domain selected.')
        return redirect('student_form')

    questions = get_shuffled_questions(domain)
    student_info = {
        'name': name, 'staff': staff,
        'course': course, 'time_slot': time_slot, 'domain': domain,
    }

    return render(request, 'assessment/questions.html', {
        'student_info': student_info,
        'questions': questions,
        'questions_json': json.dumps(questions),
        'total_questions': len(questions),
        'mcq_count':       len([q for q in questions if q['type'] == 'mcq']),
        'reasoning_count': len([q for q in questions if q['type'] == 'reasoning']),
        'coding_count':    len([q for q in questions if q['type'] == 'coding']),
    })


def submit_assessment(request):
    if request.method != 'POST':
        return redirect('student_form')

    # ── Student info from hidden fields ──────────────────────
    name      = request.POST.get('student_name',      'Unknown').strip()
    staff     = request.POST.get('student_staff',     'Unknown').strip()
    course    = request.POST.get('student_course',    'Unknown').strip()
    time_slot = request.POST.get('student_time_slot', 'Unknown').strip()
    domain    = request.POST.get('student_domain',    'Unknown').strip()

    print(f"[SUBMIT] Student: {name} | Domain: {domain}")
    print(f"[SUBMIT] POST keys count: {len(request.POST)}")

    # ── Get all questions for this domain from QUESTION_BANK ─
    # This is the key fix: we don't depend on questions_data JSON at all.
    # We look up every question directly from the bank using the domain.
    all_questions = get_all_questions_for_domain(domain)
    print(f"[SUBMIT] Questions in bank for domain: {len(all_questions)}")

    # ── Collect answers from POST ─────────────────────────────
    # Every answer field is named  answer_<question_id>
    # Find all answer_ keys in POST
    answers = {}
    answered_count = 0
    for key, value in request.POST.items():
        if key.startswith('answer_'):
            qid = key[len('answer_'):]
            if qid in all_questions:
                q = all_questions[qid]
                ans = value.strip()
                if ans:
                    answered_count += 1
                answers[qid] = {
                    'question': q['question'],
                    'type':     q['type'],
                    'answer':   ans if ans else '(No answer provided)',
                    'correct':  q.get('answer', ''),   # for MCQ auto-eval
                }

    print(f"[SUBMIT] Answers collected: {len(answers)} (answered: {answered_count})")

    # If nothing collected, something is wrong — log all POST keys
    if len(answers) == 0:
        print(f"[SUBMIT] WARNING: No answers found! POST keys: {list(request.POST.keys())}")

    # ── Auto-evaluate MCQ ─────────────────────────────────────
    mcq_score    = 0
    mcq_total    = 0
    for qid, d in answers.items():
        if d['type'] == 'mcq':
            mcq_total += 1
            if d['answer'].strip() == str(d['correct']).strip():
                mcq_score += 1
                d['mcq_correct'] = True
            else:
                d['mcq_correct'] = False

    print(f"[SUBMIT] MCQ score: {mcq_score}/{mcq_total}")

    # ── Save to database ──────────────────────────────────────
    try:
        student = Student.objects.create(
            name=name, staff=staff, course=course,
            time_slot=time_slot, domain=domain,
        )
        submission = Submission.objects.create(
            student=student,
            answers=answers,
            submitted_at=timezone.now(),
        )
        print(f"[SUBMIT] Saved to DB: submission id={submission.id}")
    except Exception as e:
        traceback.print_exc()
        return render(request, 'assessment/error.html', {'error': str(e)})

    # ── Export to Excel ───────────────────────────────────────
    try:
        export_submission(student, answers, submission.submitted_at,
                          mcq_score, mcq_total, settings.EXCEL_EXPORT_PATH)
        print(f"[SUBMIT] Excel export done")
    except Exception as e:
        print(f"[SUBMIT] Excel export warning (non-fatal): {e}")
        traceback.print_exc()

    # Build structured result lists for the template
    mcq_results = []
    reasoning_results = []
    coding_results = []

    for qid, d in sorted(answers.items()):
        if d['type'] == 'mcq':
            is_correct = d['answer'].strip() == str(d.get('correct', '')).strip()
            mcq_results.append({
                'question':       d['question'],
                'student_answer': d['answer'],
                'correct_answer': d.get('correct', ''),
                'is_correct':     is_correct,
            })
        elif d['type'] == 'reasoning':
            reasoning_results.append({
                'question': d['question'],
                'answer':   d['answer'],
            })
        elif d['type'] == 'coding':
            coding_results.append({
                'question': d['question'],
                'answer':   d['answer'],
            })

    # MCQ grade based on score out of 10
    pct = (mcq_score / mcq_total * 100) if mcq_total else 0
    if pct >= 90:   mcq_grade = 'A'
    elif pct >= 70: mcq_grade = 'B'
    elif pct >= 50: mcq_grade = 'C'
    else:           mcq_grade = 'D'

    return render(request, 'assessment/success.html', {
        'student':          student,
        'submission':       submission,
        'answer_count':     len(answers),
        'mcq_score':        mcq_score,
        'mcq_total':        mcq_total,
        'mcq_percent':      round(pct, 1),
        'mcq_grade':        mcq_grade,
        'mcq_results':      mcq_results,
        'reasoning_results': reasoning_results,
        'coding_results':   coding_results,
    })



def admin_submissions(request):
    subs = Submission.objects.select_related('student').order_by('-submitted_at')

    # Compute MCQ score for each submission from stored answers
    enriched = []
    total_mcq = 0
    count = 0
    for sub in subs:
        mcq_score = None
        mcq_correct = 0
        mcq_total = 0
        for qid, d in sub.answers.items():
            if d.get('type') == 'mcq':
                mcq_total += 1
                if d.get('answer','').strip() == str(d.get('correct','')).strip():
                    mcq_correct += 1
        if mcq_total > 0:
            mcq_score = mcq_correct
            total_mcq += mcq_score
            count += 1
        sub.mcq_score = mcq_score
        enriched.append(sub)

    avg_mcq = round(total_mcq / count, 1) if count else None
    return render(request, 'assessment/admin_submissions.html', {
        'submissions': enriched,
        'avg_mcq': avg_mcq,
    })


def view_submission(request, submission_id):
    from django.shortcuts import get_object_or_404
    sub = get_object_or_404(Submission.objects.select_related('student'), id=submission_id)
    answers = sub.answers

    mcq_results = []
    reasoning_results = []
    coding_results = []
    mcq_score = 0
    mcq_total = 0

    for qid, d in sorted(answers.items()):
        if d.get('type') == 'mcq':
            mcq_total += 1
            is_correct = d.get('answer','').strip() == str(d.get('correct','')).strip()
            if is_correct: mcq_score += 1
            mcq_results.append({
                'question': d['question'],
                'student_answer': d.get('answer',''),
                'correct_answer': d.get('correct',''),
                'is_correct': is_correct,
            })
        elif d.get('type') == 'reasoning':
            reasoning_results.append({'question': d['question'], 'answer': d.get('answer','')})
        elif d.get('type') == 'coding':
            coding_results.append({'question': d['question'], 'answer': d.get('answer','')})

    pct = (mcq_score / mcq_total * 100) if mcq_total else 0
    if pct >= 90:   mcq_grade = 'A'
    elif pct >= 70: mcq_grade = 'B'
    elif pct >= 50: mcq_grade = 'C'
    else:           mcq_grade = 'D'

    return render(request, 'assessment/success.html', {
        'student':           sub.student,
        'submission':        sub,
        'answer_count':      len(answers),
        'mcq_score':         mcq_score,
        'mcq_total':         mcq_total,
        'mcq_percent':       round(pct, 1),
        'mcq_grade':         mcq_grade,
        'mcq_results':       mcq_results,
        'reasoning_results': reasoning_results,
        'coding_results':    coding_results,
    })
