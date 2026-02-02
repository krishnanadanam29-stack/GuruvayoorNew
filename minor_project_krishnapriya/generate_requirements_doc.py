import re
import os
from datetime import datetime
from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.shared import Inches, Pt

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
MODELS_PATH = os.path.join(BASE_DIR, 'login', 'models.py')
OUTPUT_DOCX = os.path.join(PROJECT_ROOT, 'Project_Requirements_Krishnapriya.docx')
DIAGRAM_PNG = os.path.join(PROJECT_ROOT, 'er_diagram.png')


def parse_models(models_path):
    with open(models_path, 'r', encoding='utf-8') as f:
        src = f.read()

    classes = {}
    class_pattern = re.compile(r'class\s+(\w+)\(.*?\):')
    fields_pattern = re.compile(r"\s*(\w+)\s*=\s*models\.(\w+)\((.*?)\)")

    current = None
    for line in src.splitlines():
        class_match = class_pattern.match(line)
        if class_match:
            current = class_match.group(1)
            classes[current] = []
            continue
        if current:
            field_match = fields_pattern.match(line)
            if field_match:
                fname = field_match.group(1)
                ftype = field_match.group(2)
                classes[current].append((fname, ftype))

    return classes


def create_er_diagram(classes, out_path):
    # Simple horizontal layout
    font = ImageFont.load_default()
    box_w = 300
    padding = 20
    box_h_list = []
    for cls, fields in classes.items():
        h = 40 + 16 * max(1, len(fields))
        box_h_list.append(h)
    width = max(800, box_w * len(classes))
    height = max(600, max(box_h_list) + 100)

    im = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(im)

    x = 20
    y = 20
    for i, (cls, fields) in enumerate(classes.items()):
        h = box_h_list[i]
        draw.rectangle([x, y, x + box_w, y + h], outline='black', width=2)
        draw.text((x + 10, y + 8), cls, fill='black', font=font)
        fy = y + 30
        for f in fields:
            draw.text((x + 10, fy), f[0] + ' : ' + f[1], fill='black', font=font)
            fy += 14
        x += box_w + 20

    im.save(out_path)


def build_docx(classes, diagram_path, out_path):
    doc = Document()

    # Title page
    doc.styles['Normal'].font.name = 'Calibri'
    doc.styles['Normal'].font.size = Pt(11)

    doc.add_heading('Minor Project - Requirements Document', level=0)
    doc.add_paragraph('Project: Guruvayoor Pooja Booking System')
    doc.add_paragraph('Student: Krishnapriya')
    doc.add_paragraph('Date: ' + datetime.today().strftime('%Y-%m-%d'))
    doc.add_page_break()

    # Table of Contents placeholder (Word can update it)
    doc.add_paragraph('Table of Contents', style='Heading 1')
    doc.add_paragraph('Please update TOC in Word (References → Update Table)')
    doc.add_page_break()

    # Introduction
    doc.add_heading('1. Introduction', level=1)
    doc.add_paragraph(
        'This document describes the functional and non-functional requirements for the Guruvayoor Pooja Booking System (Minor Project). '
        'The document is reconstructed from the project codebase and includes data models and diagrams embedded as images.'
    )

    # Purpose & Scope
    doc.add_heading('2. Purpose & Scope', level=1)
    doc.add_paragraph('Purpose: Enable devotees to book services (Vazhipaadu, Thozhuka, Kalabham) and enable staff to manage tasks and bookings.')
    doc.add_paragraph('Scope: User registration, employee registration/approval, booking flows, payments (simulated), feedback, and admin/employee task assignment.')

    # Functional Requirements
    doc.add_heading('3. Functional Requirements', level=1)
    fr = [
        'User registration and authentication for devotees (password rules enforced).',
        'Employee registration with approval workflow by admin.',
        'Devotee profile management and employee profile management.',
        'List and CRUD operations for services: Vazhipaadu, Star, Kalabham (add/view).',
        'Booking flow for Vazhipaadu with payment options (Card and GPay UPI simulated).',
        'Booking flow for Thozhuka with time-slot limits and daily capacity control.',
        'View bookings, order completion pages, and user booking history.',
        'Feedback submission and admin replies.',
        'Employee task assignment and task lifecycle (assign, complete, view).',
    ]
    for i, r in enumerate(fr, 1):
        doc.add_paragraph(f"{i}. {r}")

    # Non-functional Requirements
    doc.add_heading('4. Non-Functional Requirements', level=1)
    nfr = [
        'Security: Enforce strong password policies and protect user data.',
        'Usability: Responsive templates and informative messages for users.',
        'Performance: Reasonable response times under normal load.',
        'Maintainability: Modular Django app structure and unit tests where applicable.'
    ]
    for r in nfr:
        doc.add_paragraph('- ' + r)

    # Data Model
    doc.add_heading('5. Data Model', level=1)
    doc.add_paragraph('The following models were identified in the codebase:')
    for cls, fields in classes.items():
        doc.add_heading(cls, level=2)
        for f in fields:
            doc.add_paragraph(f'- {f[0]} ({f[1]})')

    doc.add_paragraph('Embedded ER Diagram:')
    if os.path.exists(diagram_path):
        doc.add_picture(diagram_path, width=Inches(6))

    # Pages & Endpoints
    doc.add_heading('6. Pages & Endpoints', level=1)
    pages = [
        ('Home', '/'),
        ('Devotee Registration', '/register/'),
        ('Employee Registration', '/employee/register/'),
        ('Login', '/login/'),
        ('Vazhipaadu List', '/vazhipaadu/'),
        ('Book Vazhipaadu', '/book/vazhipaadu/'),
        ('Payment Page', '/payment/'),
        ('Order Complete', '/order/complete/'),
        ('Book Thozhuka', '/book/thozhuka/'),
        ('My Bookings', '/my/bookings/'),
        ('Feedback', '/feedback/'),
        ('Employee Dashboard', '/employee/dashboard/'),
        ('Assign Task', '/task/assign/'),
    ]
    for p in pages:
        doc.add_paragraph(f'- {p[0]} ({p[1]})')

    # Acceptance Criteria
    doc.add_heading('7. Acceptance Criteria', level=1)
    ac = [
        'Registered devotees can successfully book services and view bookings.',
        'Employees can register and be approved by admin; approved employees can login.',
        'Payment simulation records a successful payment and booking entry.',
        'Thozhuka booking enforces slot and daily capacities.',
        'Feedback can be submitted by users and replied to by admin.',
    ]
    for a in ac:
        doc.add_paragraph('- ' + a)

    # Implementation Tasks & Milestones
    doc.add_heading('8. Implementation Tasks & Suggested Milestones', level=1)
    tasks = [
        'Finalize data model and add missing constraints.',
        'Add unit tests for critical flows (registration, booking, payments).',
        'Improve security (hash employee passwords, use Django auth for employees).',
        'Add integration for a real payment gateway (optional).',
        'Polish UI and provide responsive behavior.'
    ]
    for t in tasks:
        doc.add_paragraph('- ' + t)

    # Appendix
    doc.add_heading('9. Appendix', level=1)
    doc.add_paragraph('Generated from project repository: included models and views scanned from login app.')

    doc.save(out_path)


if __name__ == '__main__':
    classes = parse_models(MODELS_PATH)
    create_er_diagram(classes, DIAGRAM_PNG)
    build_docx(classes, DIAGRAM_PNG, OUTPUT_DOCX)
    print('Created', OUTPUT_DOCX)
