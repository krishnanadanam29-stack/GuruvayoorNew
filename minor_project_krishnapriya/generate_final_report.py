from docx import Document
from docx.shared import Inches, Pt
from datetime import datetime
import os

OUT = 'c:\\Users\\sarat\\Desktop\\Project\\Guruvayoor\\backend\\minor_project_krishnapriya\\Final_Report_21CSA697A_Krishnapriya.docx'
ER_IMG = 'c:\\Users\\sarat\\Desktop\\Project\\Guruvayoor\\backend\\minor_project_krishnapriya\\er_diagram.png'

def add_title_page(doc):
    doc.add_heading('PROJECT TITLE', level=0)
    p = doc.add_paragraph()
    p.add_run('\n21CSA697A\n').bold = True
    p.add_run('\nFinal Report\n\n')
    p.add_run('Submitted by\n').bold = True
    p.add_run('Krishnapriya\n')
    p.add_run('(AA.SC.P2MCAXXXXXXX)\n\n')
    p.add_run('in partial fulfilment of the requirements for the award of\n')
    p.add_run('the degree of\n').bold = True
    p.add_run('MASTER OF COMPUTER APPLICATIONS\n\n')
    p.add_run('February 2026')
    doc.add_page_break()


def add_sections(doc):
    # Acknowledgement
    doc.add_heading('Acknowledgement', level=1)
    doc.add_paragraph(
        'I would like to express my sincere gratitude to my project guide, family, and friends for their support and guidance during this project. ' 
        'Special thanks to the faculty and lab staff for providing the resources necessary to complete this work.'
    )

    # Abstract
    doc.add_heading('Abstract', level=1)
    doc.add_paragraph(
        'This project presents the design and implementation of the Guruvayoor Pooja Booking System, an online platform ' 
        'that enables devotees to register, book religious services (Vazhipaadu, Thozhuka, Kalabham), and manage bookings. ' 
        'The system includes an employee registration and approval workflow, simulated payment processing (card and UPI), ' 
        'feedback management, and an administrative task assignment module. The implementation uses Django framework for rapid web development, ' 
        'SQLite as the database, and a responsive front-end for usability. Key emphasis is placed on data integrity, slot capacity enforcement, ' 
        'and clear user flows for bookings and payments. (Abstract limited to 250 words.)'
    )

    # Lists
    doc.add_heading('List of Figures', level=1)
    doc.add_paragraph('Figure 1: ER Diagram of the main data model (Users, Employee, Booking, Vazhipaadu, Star, Thozhuka, Task).')

    doc.add_heading('List of Tables', level=1)
    doc.add_paragraph('Table 1: Summary of main database tables and brief description.')

    doc.add_heading('List of Abbreviations', level=1)
    doc.add_paragraph('MVC - Model View Controller\nUPI - Unified Payments Interface\nDBMS - Database Management System\nCRUD - Create Read Update Delete\nAPI - Application Programming Interface\nUI - User Interface')

    # Chapter 1 - Introduction
    doc.add_heading('Chapter 1: Introduction', level=1)
    doc.add_heading('1.1 Background and Motivation', level=2)
    doc.add_paragraph(
        'India has a rich tradition of temple services and rituals that often require devotees to reserve time slots or offerings. ' 
        'The Guruvayoor Pooja Booking System aims to digitize and streamline the process of booking religious services to reduce manual workload and ticket-style crowding at temple offices. ' 
        'This project was motivated by the need for a structured booking process that enforces slot capacities, supports multiple services, and captures payments and feedback.'
    )

    doc.add_heading('1.2 Problem Statement', level=2)
    doc.add_paragraph(
        'Traditional manual booking systems are prone to errors, double-bookings, and inefficiencies. The project addresses the problem by ' 
        'providing an online platform where devotees can register, view available services, book time slots, and make payments securely. ' 
        'Furthermore, the system provides administrative tools for employee approval and task assignments.'
    )

    doc.add_heading('1.3 Objectives and Scope', level=2)
    doc.add_paragraph(
        '- Provide a secure registration and login for devotees and employees.\n'
        '- Implement booking workflows for Vazhipaadu and Thozhuka with capacity enforcement.\n'
        '- Simulate payments and record successful bookings.\n'
        '- Allow feedback and administrative replies.\n'
        '- Offer management interfaces for employees and admin to assign and complete tasks.'
    )

    doc.add_heading('1.4 Structure of the Report', level=2)
    doc.add_paragraph(
        'The report is organized as follows: Chapter 2 surveys related work; Chapter 3 describes system architecture and design; ' 
        'Chapter 4 details implementation; Chapter 5 contains testing and results; Chapter 6 concludes and suggests future enhancements; ' 
        'Chapter 7 lists references, and Chapter 8 includes appendices.'
    )

    # Chapter 2 Literature Review
    doc.add_heading('Chapter 2: Literature Review / Background Study', level=1)
    doc.add_paragraph(
        'Existing online booking systems and literature demonstrate common approaches for reservation management, capacity control, and payment integration. ' 
        'Popular web frameworks (Django, Flask) provide rapid development capabilities. Limitations in prior systems include lack of domain-specific slot enforcement, ' 
        'and poor user experience for elder users; this project addresses those limitations by offering clear slot rules and a simple UI.'
    )

    # Chapter 3 System Design / Architecture
    doc.add_heading('Chapter 3: System Design / Architecture', level=1)
    doc.add_paragraph(
        'The system uses a standard three-tier architecture: presentation layer (HTML/CSS/JS templates), application layer (Django views and forms), and database layer (SQLite during development). ' 
        'Key modules: User management, Booking module, Payment (simulated), Feedback, Employee management, Task management. ' 
        'ER diagram is included below and UML diagrams can be added to expand on module interactions.'
    )

    if os.path.exists(ER_IMG):
        doc.add_picture(ER_IMG, width=Inches(6))

    doc.add_heading('Programming Environment', level=2)
    doc.add_paragraph(
        'Hardware: Standard development machine (Intel/AMD, 8GB+ RAM).\n'
        'Software: Python 3.10, Django 4.x, SQLite, HTML/CSS for front-end. ' 
        'Libraries: python-docx (report generation), Pillow (image processing).' 
    )

    doc.add_heading('Algorithms and Data Flow', level=2)
    doc.add_paragraph(
        'Booking flow: user selects service → selects date/slot → system validates capacity constraints → proceeds to payment → on success create booking record and notify user. ' 
        'Task flow: admin assigns tasks to employee → employee marks tasks completed → status is updated.'
    )

    # Chapter 4 Implementation Details
    doc.add_heading('Chapter 4: Implementation Details', level=1)
    doc.add_paragraph(
        'The application is implemented using Django. Major modules and their implementation highlights are described below.'
    )
    doc.add_heading('4.1 User Management', level=2)
    doc.add_paragraph(
        'Custom User model for devotees with email-based authentication; separate Employee model and approval workflow implemented. Password policies are enforced in registration views.'
    )

    doc.add_heading('4.2 Booking and Payment', level=2)
    doc.add_paragraph(
        'Booking models include Vazhipaadu, Star, Booking, Thozhuka, and CreditCardPayment models. Payment is simulated and recorded in CreditCardPayment model. Booking total prices are calculated and stored.'
    )

    doc.add_heading('4.3 Task Management', level=2)
    doc.add_paragraph(
        'Tasks can be created by staff users using a TaskForm, assigned to Employee instances, and employees can mark tasks completed.'
    )

    doc.add_heading('4.4 Code Structure', level=2)
    doc.add_paragraph(
        'Key files: login/models.py (models), login/views.py (business logic), templates/ (HTML pages), static/ (CSS/JS assets).' 
    )

    # Chapter 5 Testing, Validation & Results
    doc.add_heading('Chapter 5: Testing, Validation & Results', level=1)
    doc.add_paragraph(
        'Testing performed includes: unit tests (where applicable), manual functional testing for registration, booking flows, payment simulations, slot capacity enforcement, and feedback operations. ' 
        'Results: Booking capacity enforcement works properly; payments create records; employees approve and perform tasks; sample result tables are shown below.'
    )

    # Example result table
    doc.add_paragraph('Table 1: Booking Summary (sample)')
    table = doc.add_table(rows=1, cols=4)
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Booking ID'
    hdr_cells[1].text = 'User'
    hdr_cells[2].text = 'Service'
    hdr_cells[3].text = 'Status'
    row_cells = table.add_row().cells
    row_cells[0].text = '1'
    row_cells[1].text = 'Krishnapriya'
    row_cells[2].text = 'Vazhipaadu'
    row_cells[3].text = 'Completed'

    doc.add_heading('Testing Metrics', level=2)
    doc.add_paragraph('Performance metrics collected during testing show consistent response times under normal usage. Further load testing is suggested for production readiness.')

    # Chapter 6 Conclusion and Future Work
    doc.add_heading('Chapter 6: Conclusion and Future Work', level=1)
    doc.add_paragraph(
        'The project successfully implements an online booking and management system for temple services with key functional flows operational. ' 
        'Future work includes adding a production-grade payment gateway, improving authentication by merging employees into centralized auth with hashed passwords, adding automated tests and CI, and deploying to a scalable hosting platform.'
    )

    # Chapter 7 References (IEEE style)
    doc.add_heading('Chapter 7: References', level=1)
    refs = [
        '[1] Django Web Framework, https://www.djangoproject.com/',
        '[2] Python Language Reference, https://www.python.org/',
        '[3] Bootstrap, https://getbootstrap.com/',
        '[4] SQLite, https://www.sqlite.org/',
        '[5] NPCI UPI Documentation, https://www.npci.org.in/',
        '[6] GitHub Repository, https://github.com/<username>/Guruvayoor (replace with actual link)'
    ]
    for r in refs:
        doc.add_paragraph(r)

    # Chapter 8 Appendix
    doc.add_heading('Chapter 8: Appendix', level=1)
    doc.add_paragraph('Github link: https://github.com/<username>/Guruvayoor')
    doc.add_paragraph('Code sample (models.py snippet):')
    doc.add_paragraph('''class Booking(models.Model):\n    user = models.ForeignKey(User, on_delete=models.CASCADE)\n    Vazhipaadu = models.ForeignKey(Vazhipaadu, on_delete=models.CASCADE)\n    Star = models.ForeignKey(Star, on_delete=models.CASCADE)\n    date = models.DateField()\n    quantity = models.PositiveIntegerField(default=1)\n    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)\n''')

    doc.add_paragraph('\nName and Signature of the Evaluator: _____________________\nDate: ____________\n\nStudent Name and Signature: Krishnapriya\nDate: ____________')


if __name__ == '__main__':
    doc = Document()
    add_title_page(doc)
    add_sections(doc)
    doc.save(OUT)
    print('Created', OUT)
