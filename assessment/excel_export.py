"""
Excel export module — handles all submissions in one clean workbook.
Uses openpyxl directly (no pandas) so appending never breaks across domains.
Columns are always: student info | MCQ 1-10 | Reasoning 1-5 | Coding 1-2 | totals
"""
from pathlib import Path
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter


# ── Fixed column layout (same for ALL domains) ────────────────────────────────
STUDENT_COLS = [
    'Submission ID', 'Name', 'Staff', 'Course', 'Time Slot', 'Domain', 'Submitted At',
]

MCQ_COLS = []
for i in range(1, 11):
    MCQ_COLS += [f'MCQ {i} Question', f'MCQ {i} Student Answer',
                 f'MCQ {i} Correct Answer', f'MCQ {i} Score']

REASONING_COLS = []
for i in range(1, 6):
    REASONING_COLS += [f'Reasoning {i} Question', f'Reasoning {i} Answer',
                       f'Reasoning {i} Score /5']

CODING_COLS = []
for i in range(1, 3):
    CODING_COLS += [f'Coding {i} Question', f'Coding {i} Answer',
                    f'Coding {i} Score /10']

TOTAL_COLS = [
    'MCQ Total /10', 'Reasoning Total /25', 'Coding Total /20',
    'Grand Total /55', 'Grade', 'Remarks',
]

ALL_HEADERS = STUDENT_COLS + MCQ_COLS + REASONING_COLS + CODING_COLS + TOTAL_COLS


# ── Styles ────────────────────────────────────────────────────────────────────
def _fill(hex_color):
    return PatternFill("solid", fgColor=hex_color)

def _font(bold=False, color="000000", size=10):
    return Font(name="Calibri", bold=bold, color=color, size=size)

_thin  = Side(style='thin', color='D0D7DE')
_border = Border(left=_thin, right=_thin, top=_thin, bottom=_thin)
_wrap   = Alignment(wrap_text=True, vertical='top',    horizontal='left')
_center = Alignment(wrap_text=True, vertical='center', horizontal='center')

# Header colours keyed by column name prefix
def _header_style(h):
    """Return (fill_hex, font_color, bold) for a header cell."""
    if h in STUDENT_COLS:
        return ("1F6FEB", "FFFFFF", True)
    if 'MCQ' in h and 'Question'       in h: return ("0550AE", "FFFFFF", True)
    if 'MCQ' in h and 'Student Answer' in h: return ("388BFD", "FFFFFF", True)
    if 'MCQ' in h and 'Correct Answer' in h: return ("1A7F37", "FFFFFF", True)
    if 'MCQ' in h and 'Score'          in h: return ("2EA043", "FFFFFF", True)
    if 'Reasoning' in h and 'Question' in h: return ("6E40C9", "FFFFFF", True)
    if 'Reasoning' in h and 'Answer'   in h: return ("8957E5", "FFFFFF", True)
    if 'Reasoning' in h and 'Score'    in h: return ("A371F7", "FFFFFF", True)
    if 'Coding'    in h and 'Question' in h: return ("116329", "FFFFFF", True)
    if 'Coding'    in h and 'Answer'   in h: return ("1A7F37", "FFFFFF", True)
    if 'Coding'    in h and 'Score'    in h: return ("2EA043", "FFFFFF", True)
    if h == 'MCQ Total /10':              return ("0969DA", "FFFFFF", True)
    if h == 'Reasoning Total /25':        return ("6E40C9", "FFFFFF", True)
    if h == 'Coding Total /20':           return ("116329", "FFFFFF", True)
    if h == 'Grand Total /55':            return ("9A0000", "FFFFFF", True)
    if h == 'Grade':                      return ("BF3989", "FFFFFF", True)
    if h == 'Remarks':                    return ("4D2D7A", "FFFFFF", True)
    return ("0D1117", "FFFFFF", True)


def _col_width(h):
    if h in ('Submission ID',):          return 13
    if h in ('Name', 'Staff', 'Course'): return 16
    if h in ('Time Slot',):              return 12
    if h in ('Domain',):                 return 22
    if h in ('Submitted At',):           return 20
    if 'Question' in h:                  return 40
    if 'Answer'   in h:                  return 46
    if 'Score'    in h:                  return 13
    if h in ('MCQ Total /10', 'Reasoning Total /25',
             'Coding Total /20'):        return 16
    if h == 'Grand Total /55':           return 15
    if h == 'Grade':                     return 10
    if h == 'Remarks':                   return 28
    return 18


# ── Build a data row from submission data ──────────────────────────────────────
def build_row(student, answers, submitted_at, mcq_score, mcq_total):
    mcq_items       = sorted([(k,v) for k,v in answers.items() if v['type']=='mcq'],       key=lambda x:x[0])
    reasoning_items = sorted([(k,v) for k,v in answers.items() if v['type']=='reasoning'], key=lambda x:x[0])
    coding_items    = sorted([(k,v) for k,v in answers.items() if v['type']=='coding'],    key=lambda x:x[0])

    row = {
        'Submission ID': student.id,
        'Name':          student.name,
        'Staff':         student.staff,
        'Course':        student.course,
        'Time Slot':     student.time_slot,
        'Domain':        student.domain,
        'Submitted At':  submitted_at.strftime('%Y-%m-%d %H:%M:%S'),
    }

    # MCQ 1-10
    for i in range(1, 11):
        if i <= len(mcq_items):
            qid, d = mcq_items[i-1]
            is_correct = d['answer'].strip() == str(d.get('correct','')).strip()
            row[f'MCQ {i} Question']       = d['question']
            row[f'MCQ {i} Student Answer'] = d['answer']
            row[f'MCQ {i} Correct Answer'] = d.get('correct', '')
            row[f'MCQ {i} Score']          = 1 if is_correct else 0
        else:
            row[f'MCQ {i} Question']       = ''
            row[f'MCQ {i} Student Answer'] = ''
            row[f'MCQ {i} Correct Answer'] = ''
            row[f'MCQ {i} Score']          = ''

    # Reasoning 1-5
    for i in range(1, 6):
        if i <= len(reasoning_items):
            qid, d = reasoning_items[i-1]
            row[f'Reasoning {i} Question'] = d['question']
            row[f'Reasoning {i} Answer']   = d['answer']
        else:
            row[f'Reasoning {i} Question'] = ''
            row[f'Reasoning {i} Answer']   = ''
        row[f'Reasoning {i} Score /5'] = ''   # staff fills

    # Coding 1-2
    for i in range(1, 3):
        if i <= len(coding_items):
            qid, d = coding_items[i-1]
            row[f'Coding {i} Question'] = d['question']
            row[f'Coding {i} Answer']   = d['answer']
        else:
            row[f'Coding {i} Question'] = ''
            row[f'Coding {i} Answer']   = ''
        row[f'Coding {i} Score /10'] = ''   # staff fills

    row['MCQ Total /10']      = mcq_score
    row['Reasoning Total /25'] = ''
    row['Coding Total /20']   = ''
    row['Grand Total /55']    = ''
    row['Grade']              = ''
    row['Remarks']            = ''

    return row


# ── Write / append to workbook ────────────────────────────────────────────────
def export_submission(student, answers, submitted_at, mcq_score, mcq_total, excel_path):
    excel_path = Path(excel_path)
    # Auto-create parent directory if it does not exist
    excel_path.parent.mkdir(parents=True, exist_ok=True)
    row_data   = build_row(student, answers, submitted_at, mcq_score, mcq_total)

    if excel_path.exists():
        wb = load_workbook(excel_path)
        ws = wb["Submissions"] if "Submissions" in wb.sheetnames else wb.active
        # Find next empty row
        next_row = ws.max_row + 1
    else:
        wb = Workbook()
        ws = wb.active
        ws.title = "Submissions"
        next_row = 2   # row 1 = headers

        # Write headers
        for col_idx, h in enumerate(ALL_HEADERS, 1):
            cell = ws.cell(row=1, column=col_idx, value=h)
            fg, fc, bold = _header_style(h)
            cell.fill      = _fill(fg)
            cell.font      = _font(bold, fc, 10)
            cell.alignment = _center
            cell.border    = _border
            ws.column_dimensions[get_column_letter(col_idx)].width = _col_width(h)

        ws.row_dimensions[1].height = 32
        ws.freeze_panes = "H2"   # freeze student info columns

        # Add evaluation guide sheet
        _write_guide(wb)

    # Write data row
    alt = (next_row % 2 == 0)
    for col_idx, h in enumerate(ALL_HEADERS, 1):
        cell = ws.cell(row=next_row, column=col_idx, value=row_data.get(h, ''))
        cell.border    = _border
        cell.font      = _font(size=10)
        cell.alignment = _wrap

        # Cell styling based on column type
        if h in STUDENT_COLS:
            cell.fill = _fill("C8E6FF") if alt else _fill("DDF4FF")
            if h == 'Name':
                cell.font = _font(True, size=10)

        elif 'MCQ' in h and 'Question' in h:
            cell.fill = _fill("EEEEFF") if alt else _fill("F6F8FF")
            cell.font = Font(name="Calibri", size=9, italic=True, color="444488")

        elif 'MCQ' in h and 'Student Answer' in h:
            # Check if correct by looking at Score column (same index group)
            num = int(h.split()[1])
            correct_val = row_data.get(f'MCQ {num} Correct Answer', '')
            student_val = str(row_data.get(f'MCQ {num} Student Answer', '')).strip()
            if student_val == str(correct_val).strip():
                cell.fill = _fill("DAFBE1") if not alt else _fill("C8F0D0")
            else:
                cell.fill = _fill("FFEBE9") if not alt else _fill("FFC8C5")

        elif 'MCQ' in h and 'Correct Answer' in h:
            cell.fill = _fill("DAFBE1") if not alt else _fill("C8F0D0")
            cell.font = _font(True, "116329", 10)

        elif 'MCQ' in h and 'Score' in h and 'Total' not in h:
            val = row_data.get(h, '')
            if str(val) == '1':
                cell.fill = _fill("DAFBE1"); cell.font = _font(True, "1A7F37", 11)
            else:
                cell.fill = _fill("FFEBE9"); cell.font = _font(True, "CF222E", 11)
            cell.alignment = _center

        elif 'Reasoning' in h and 'Question' in h:
            cell.fill = _fill("F0E8FF") if not alt else _fill("E8D8FF")
            cell.font = Font(name="Calibri", size=9, italic=True, color="6E40C9")

        elif 'Reasoning' in h and 'Answer' in h:
            cell.fill = _fill("FBEFFF") if not alt else _fill("F3E0FF")

        elif 'Reasoning' in h and 'Score' in h:
            cell.fill = _fill("FFF8C5") if not alt else _fill("FFF0A0")
            cell.alignment = _center
            cell.font = _font(True, "9A6700", 12)

        elif 'Coding' in h and 'Question' in h:
            cell.fill = _fill("E8F5E9") if not alt else _fill("D8EDD8")
            cell.font = Font(name="Calibri", size=9, italic=True, color="116329")

        elif 'Coding' in h and 'Answer' in h:
            cell.fill = _fill("DAFBE1") if not alt else _fill("C8F0D0")
            cell.font = Font(name="Courier New", size=10)

        elif 'Coding' in h and 'Score' in h:
            cell.fill = _fill("FFF8C5") if not alt else _fill("FFF0A0")
            cell.alignment = _center
            cell.font = _font(True, "9A6700", 12)

        elif h == 'MCQ Total /10':
            cell.fill = _fill("DAFBE1") if not alt else _fill("ACEEBB")
            cell.font = _font(True, "1A7F37", 12)
            cell.alignment = _center

        elif h in ('Reasoning Total /25', 'Coding Total /20'):
            cell.fill = _fill("FFF8C5") if not alt else _fill("FFF0A0")
            cell.alignment = _center
            cell.font = _font(True, "9A6700", 12)

        elif h == 'Grand Total /55':
            cell.fill = _fill("FFD7D5") if not alt else _fill("FFC8C5")
            cell.alignment = _center
            cell.font = _font(True, "9A0000", 14)

        elif h == 'Grade':
            cell.fill = _fill("FBEFFF") if not alt else _fill("F0D8FF")
            cell.alignment = _center
            cell.font = _font(True, "6E40C9", 13)

        elif h == 'Remarks':
            cell.fill = _fill("FFF0EE") if not alt else _fill("FFE8E5")

    ws.row_dimensions[next_row].height = 100

    wb.save(excel_path)
    print(f"[Excel] Appended row {next_row} for {student.name} → {excel_path}")


def _write_guide(wb):
    ws = wb.create_sheet("Evaluation Guide")
    ws.column_dimensions['A'].width = 26
    ws.column_dimensions['B'].width = 65

    guide = [
        ("EVALUATION GUIDE",        "Assessment Portal — Staff Reference Sheet"),
        ("", ""),
        ("AUTO-EVALUATED (No action needed)", ""),
        ("MCQ (10 questions)",       "Automatically scored. Green = correct, Red = wrong."),
        ("MCQ Total /10",            "Filled automatically — sum of 10 MCQ scores."),
        ("", ""),
        ("STAFF EVALUATION REQUIRED", ""),
        ("Reasoning (5 questions)",  "Read the Answer. Enter your score (0–5) in Score /5 column."),
        ("Reasoning Total /25",      "Add all 5 reasoning scores. Max = 25."),
        ("Coding (2 questions)",     "Read the code. Enter your score (0–10) in Score /10 column."),
        ("Coding Total /20",         "Add both coding scores. Max = 20."),
        ("Grand Total /55",          "= MCQ Total + Reasoning Total + Coding Total"),
        ("", ""),
        ("GRADING SCALE",            "Based on Grand Total /55"),
        ("A+  Distinction",          "50 – 55   (91–100%)"),
        ("A   Excellent",            "45 – 49   (82–90%)"),
        ("B   Good",                 "35 – 44   (64–80%)"),
        ("C   Average",              "25 – 34   (46–63%)"),
        ("D   Below Average",        "Below 25  (< 46%)"),
        ("", ""),
        ("REASONING TIPS",           ""),
        ("5/5",  "Complete, accurate, well-explained"),
        ("4/5",  "Mostly correct, minor gaps"),
        ("3/5",  "Partially correct, key points present"),
        ("2/5",  "Some understanding, significant gaps"),
        ("1/5",  "Attempted but mostly incorrect"),
        ("0/5",  "No answer or completely wrong"),
        ("", ""),
        ("CODING TIPS",              ""),
        ("10/10", "Correct logic, clean syntax, edge cases handled"),
        ("7–9",   "Correct logic, minor syntax issues"),
        ("5–6",   "Partial solution, right approach"),
        ("3–4",   "Some correct code, wrong overall approach"),
        ("1–2",   "Attempted, mostly incorrect"),
        ("0/10",  "No answer or completely wrong"),
    ]

    SECTION_HEADERS = {
        "EVALUATION GUIDE", "AUTO-EVALUATED (No action needed)",
        "STAFF EVALUATION REQUIRED", "GRADING SCALE",
        "REASONING TIPS", "CODING TIPS",
    }
    GRADE_A = {"A+  Distinction", "A   Excellent"}
    GRADE_B = {"B   Good"}
    GRADE_C = {"C   Average"}
    GRADE_D = {"D   Below Average"}

    for r, (label, value) in enumerate(guide, 1):
        c1 = ws.cell(row=r, column=1, value=label)
        c2 = ws.cell(row=r, column=2, value=value)
        ws.row_dimensions[r].height = 20
        for c in (c1, c2):
            c.alignment = Alignment(wrap_text=True, vertical='center')
        if label in SECTION_HEADERS:
            for c in (c1, c2):
                c.fill = _fill("0D1117")
                c.font = Font(name="Calibri", bold=True, size=11, color="FFFFFF")
            ws.row_dimensions[r].height = 26
        elif label in GRADE_A:
            for c in (c1, c2):
                c.fill = _fill("DAFBE1")
                c.font = Font(name="Calibri", bold=True, size=10, color="116329")
        elif label in GRADE_B:
            for c in (c1, c2):
                c.fill = _fill("DDF4FF")
                c.font = Font(name="Calibri", bold=True, size=10, color="0550AE")
        elif label in GRADE_C:
            for c in (c1, c2):
                c.fill = _fill("FFF8C5")
                c.font = Font(name="Calibri", bold=True, size=10, color="9A6700")
        elif label in GRADE_D:
            for c in (c1, c2):
                c.fill = _fill("FFEBE9")
                c.font = Font(name="Calibri", bold=True, size=10, color="CF222E")
        else:
            for c in (c1, c2):
                c.font = Font(name="Calibri", size=10, color="24292F")
