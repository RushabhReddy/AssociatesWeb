#!/usr/bin/env python3
"""Static site generator for capratikgujarathi.com.

All page content lives in this file. Run `python3 build.py` to regenerate the
HTML pages; commit the generated files along with this script. No dependencies
beyond the Python standard library.
"""
from __future__ import annotations

import json
import os
from html import escape as esc
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# ---------------------------------------------------------------------------
# Site-wide settings
# ---------------------------------------------------------------------------
SITE_URL = "https://www.capratikgujarathi.com"
SITE_NAME = "Pratik Gujarathi & Associates"
DEFAULT_DESC = (
    "Chartered Accountants in Pune offering tax, audit, GST, company law and "
    "co-operative society services. One team for your compliance, since 2016."
)
EMAIL = "info@capratikgujarathi.com"
# Loops (https://loops.so) form endpoint. Both forms submit here, exactly as the
# Framer site did: the contact gets added to Loops and the client's Loops
# automation sends the thank-you email. Get it from the Loops dashboard:
# Settings -> Forms -> copy the endpoint. It looks like
#   https://app.loops.so/api/newsletter-form/clxxxxxxxxxxxx
# Leave empty and the forms fall back to FormSubmit (plain email) instead.
LOOPS_FORM_URL = os.environ.get("LOOPS_FORM_URL", "https://app.loops.so/api/newsletter-form/cmqi2ypvp0mpv0jyely1j9lmu")
LOOPS_GROUP_NEWSLETTER = "Newsletter"   # userGroup set on newsletter signups
LOOPS_GROUP_CONTACT = "Contact"         # userGroup set on contact-form enquiries
# Inbox that gets a plain-email copy of every contact-form enquiry (via
# formsubmit.co), so nobody has to watch Loops for new messages. Also the
# fallback destination when LOOPS_FORM_URL is empty. First submission triggers
# a one-time activation email to this address.
FORM_EMAIL = "ca.pratikgujrathi@gmail.com"
MAPS_LINK = "https://maps.app.goo.gl/o6KgAxqwhfERQbr66"  # Google Maps pin for the head office
PHONE_BOARD = ["020-24486060", "020-48558358"]
PHONE_WHATSAPP = "9168 606060"
PHONE_DIRECT = "9168 616161"
WHATSAPP_LINK = (
    "https://wa.me/919168606060?text=Hello%2C%20I'd%20like%20to%20consult%20a%20CA"
    "%20about%20my%20taxes%20and%20accounts."
)
ADDRESS_LINES = [
    "Office No. 90A, Second Floor, Kumar Prestige Point, Bajirao Road, 283 Shukrawar Peth,",
    "Pune 411 002",
]
SOCIAL = {
    "linkedin": "https://www.linkedin.com/in/ca-pratik-gujrathi-4a14b4223/",
    "youtube": "https://www.youtube.com/@capratikgujrathi",
    "facebook": "https://facebook.com",  # placeholder until the firm shares its page
}
GTM_ID = os.environ.get("GTM_ID", "")  # Google Tag Manager container; empty = no tag manager
GA_ID = os.environ.get("GA_ID", "G-W8VETQMQHP")  # Google Analytics 4 measurement id (G-XXXXXXXXXX) for a direct gtag install; empty = none
DESIGNER = "Marm Studio"

NAV = [("Home", "/"), ("About", "/about/"), ("Services", "/services/"), ("Contact", "/contact/")]

# ---------------------------------------------------------------------------
# Content
# ---------------------------------------------------------------------------
SERVICES = [
    {
        "slug": "direct-tax",
        "title": "Direct Tax",
        "summary": "Income tax planning, accurate returns, and representation before the authorities when needed. For businesses, professionals and individuals, with an eye on every legitimate way to reduce what you owe.",
        "image": "service-direct-tax",
        "intro": [
            "Income tax sits behind almost every financial decision you make, from how you draw your salary to when you sell an asset to how you structure a new venture. Get it right and you keep more of what you earn while staying fully compliant. Get it wrong and the cost tends to surface later as interest, penalties, or a notice you did not see coming.",
            "We treat direct tax as something to plan, not just file. Through the year we look at your income, investments and structure to find legitimate ways to lower your liability, and we keep you posted on the amendments and circulars that actually affect you. When returns are due we prepare and file them accurately and on time. And if the department raises a query or opens an assessment, we represent you through it so you are never facing it alone.",
        ],
        "handle": [
            "Tax planning and structuring for companies, firms, professionals and individuals",
            "Salary and remuneration structuring to keep tax efficient",
            "Advance tax estimation and timely deposit",
            "Income tax return filing for every type of assessee",
            "TDS and TCS compliance, computation, returns and certificates",
            "Rectifications, refund follow-ups and liaison with the department",
            "Representation in assessments and before appellate authorities",
        ],
        "closing": "Whether you are an individual with a single return or a company with complex affairs, the aim is the same: no surprises, and no more tax than you owe.",
    },
    {
        "slug": "gst-indirect-tax",
        "title": "GST & Indirect Tax",
        "summary": "Registration, monthly and annual returns, and clear advice on rates, set-offs and input credit. If a GST notice or assessment lands, we prepare the response and represent you.",
        "image": "service-gst",
        "intro": [
            "GST looks simple until you are in it. Rates change, rules get clarified mid-year, input credit gets blocked for reasons that are not obvious, and the return deadlines never move. For most businesses it becomes a monthly obligation that quietly eats time and carries real penalties when it slips.",
            "We take that load off your desk. We keep your registrations current, file your returns on time, and reconcile your input credit so you claim everything you are entitled to and nothing you are not. We also translate the parts that matter into plain language, so you can see how a rate change or a new rule affects your pricing and your cash flow. If a notice or an assessment arrives, we prepare the response and stand with you through it.",
        ],
        "handle": [
            "GST registration, amendments and cancellations",
            "Monthly, quarterly and annual return filing",
            "Advice on rates, classification, set-offs and input tax credit",
            "Reconciliations and periodic compliance reviews",
            "Responses to notices and support during assessments",
            "Appeals, litigation strategy and representation before the authorities",
        ],
        "closing": "The goal is steady, clean GST compliance that you rarely have to think about.",
    },
    {
        "slug": "audit-assurance",
        "title": "Audit & Assurance",
        "summary": "Statutory, tax, internal, concurrent and stock audits, carried out thoroughly and on schedule. We bring deep experience auditing co-operative societies, banks and businesses across many sectors.",
        "image": "service-audit",
        "intro": [
            "An audit should do more than satisfy a statutory requirement. Done well, it tells you whether your controls hold, whether your numbers can be trusted, and where the risks sit before they become problems. Done badly, it is a box ticked and a deadline survived.",
            "We carry out statutory, tax, internal, concurrent and stock audits thoroughly and on schedule, with a team that has spent years auditing co-operative societies, banks and businesses across many sectors. We plan the work early, keep the disruption to your team small, and report what we find in plain language, so the audit leaves you better informed and not just compliant.",
        ],
        "handle": [
            "Statutory audits under the Companies Act and other applicable laws",
            "Tax audits under the Income Tax Act",
            "Internal audits and reviews of controls and processes",
            "Concurrent and stock audits for banks and financial institutions",
            "Audits of co-operative societies, trusts and NGOs",
            "Certification work and special-purpose reports",
            "Management reporting on findings and recommended fixes",
        ],
        "closing": "Thorough, on time, and useful well beyond the signature.",
    },
    {
        "slug": "company-law-secretarial",
        "title": "Company Law & Secretarial Practices",
        "summary": "From incorporating your company to annual ROC filings, board compliance and restructuring. With our associated Company Secretary practice, your corporate and secretarial work stays in one place.",
        "image": "service-company-law",
        "intro": [
            "Every company carries a running list of obligations under the Companies Act: board meetings, filings, registers, resolutions and returns, each with its own format and deadline. Miss them and the penalties add up quickly, and many of them fall on the directors personally.",
            "Working alongside our associated Company Secretary practice, we keep all of it in order so you can focus on running the business rather than tracking compliance. From the day you incorporate, through every change a company goes through, we handle the paperwork, keep your records current, and make sure each filing reaches the Ministry of Corporate Affairs on time. Because the corporate and secretarial work sits under one roof with your tax and audit, nothing falls between two firms.",
        ],
        "handle": [
            "Company, LLP and partnership incorporation",
            "Annual returns and ROC filings with the Ministry of Corporate Affairs",
            "Board, shareholder and statutory meeting compliance",
            "Minutes books, statutory registers and records",
            "Share allotments, transfers and changes in capital",
            "Director appointments, remuneration and resignations",
            "Creation and satisfaction of charges",
            "Restructuring, striking off and winding up",
        ],
        "closing": "One team for your company's numbers and its compliance.",
    },
    {
        "slug": "fema-international-tax",
        "title": "FEMA & International Tax",
        "summary": "Tax and FEMA advice for NRIs and cross-border businesses, including 15CA and 15CB certificates, inbound and outbound structuring, and FCRA and FCGPR reporting.",
        "image": "service-fema",
        "intro": [
            "Money that crosses a border brings two sets of rules with it. Indian tax law decides what is taxed and where, while FEMA decides what can move, how, and what has to be reported. Get either wrong and a routine remittance or investment can turn into a compliance problem months later.",
            "We advise NRIs, foreign investors and Indian businesses with overseas dealings on both sides of that line. From issuing 15CA and 15CB certificates for remittances, to structuring inbound and outbound investments, to FCRA and FCGPR reporting, we handle the paperwork and the positions so that cross-border activity stays clean and defensible.",
        ],
        "handle": [
            "Tax planning and return filing for NRIs and foreign nationals",
            "15CA and 15CB certification for foreign remittances",
            "Inbound and outbound investment structuring",
            "FEMA compliance, approvals and reporting to the RBI",
            "FCGPR, FCTRS and annual return filings",
            "FCRA registration and compliance for trusts and NGOs",
            "Advice on double taxation avoidance agreements",
        ],
        "closing": "Clear advice on both sides of the border, from one team.",
    },
    {
        "slug": "societies-trusts-ngos",
        "title": "NGOs, Trusts & Co-operative Societies",
        "summary": "End to end support for housing and co-operative societies: formation, accounting, audit, conveyance and day-to-day management. We already look after more than 100 societies across Pune.",
        "image": "service-societies",
        "intro": [
            "Societies are run by committees of residents, not finance teams, yet they carry real obligations: audited accounts, statutory filings, conveyance, and the day-to-day work of collecting dues and holding meetings. It is a lot to manage on top of everyone's regular jobs.",
            "This is one of our deepest areas, with more than a hundred societies across Pune already in our care. We take on the accounts, audits and compliance, and support your managing committee through the parts that are easy to get wrong, from forming the society, to securing conveyance, to running a clean AGM. The result is a society that stays in order, with members who can see exactly where things stand.",
        ],
        "handle": [
            "Society registration and formation, from inception to handover",
            "Accounting and audit, from data entry to final financial reports",
            "Conveyance, deemed conveyance and deeds of apartment",
            "Managerial services, from receipts and dues to conducting AGMs",
            "Setup and administrative consultancy",
            "Support across housing, commercial, maintenance societies and townships",
        ],
        "closing": "From a new society's first meeting to a township's annual audit, we keep it running smoothly.",
    },
]

# Material outline icons for the home page feature blocks (Apache 2.0, Google).
ICONS = {
    'done': '<svg aria-hidden="true" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path fill="currentColor" d="M9 16.2L4.8 12l-1.4 1.4L9 19L21 7l-1.4-1.4z"/></svg>',
    'celebration': '<svg aria-hidden="true" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path fill="currentColor" d="m2 22l14-5l-9-9zm10.35-5.82L5.3 18.7l2.52-7.05zm2.18-3.65l5.59-5.59a1.25 1.25 0 0 1 1.77 0l.59.59l1.06-1.06l-.59-.59a2.76 2.76 0 0 0-3.89 0l-5.59 5.59zm-4.47-5.65l-.59.59l1.06 1.06l.59-.59a2.76 2.76 0 0 0 0-3.89l-.59-.59l-1.06 1.07l.59.59c.48.48.48 1.28 0 1.76m7 5l-1.59 1.59l1.06 1.06l1.59-1.59a1.25 1.25 0 0 1 1.77 0l1.61 1.61l1.06-1.06l-1.61-1.61a2.76 2.76 0 0 0-3.89 0m-2-6l-3.59 3.59l1.06 1.06l3.59-3.59a2.76 2.76 0 0 0 0-3.89l-1.59-1.59l-1.06 1.06l1.59 1.59c.48.49.48 1.29 0 1.77"/></svg>',
    'verified-user': '<svg aria-hidden="true" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path fill="currentColor" d="M12 1L3 5v6c0 5.55 3.84 10.74 9 12c5.16-1.26 9-6.45 9-12V5zm7 10c0 4.52-2.98 8.69-7 9.93c-4.02-1.24-7-5.41-7-9.93V6.3l7-3.11l7 3.11zm-11.59.59L6 13l4 4l8-8l-1.41-1.42L10 14.17z"/></svg>',
    'call': '<svg aria-hidden="true" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path fill="currentColor" d="M6.54 5c.06.89.21 1.76.45 2.59l-1.2 1.2c-.41-1.2-.67-2.47-.76-3.79zm9.86 12.02c.85.24 1.72.39 2.6.45v1.49c-1.32-.09-2.59-.35-3.8-.75zM7.5 3H4c-.55 0-1 .45-1 1c0 9.39 7.61 17 17 17c.55 0 1-.45 1-1v-3.49c0-.55-.45-1-1-1c-1.24 0-2.45-.2-3.57-.57a.8.8 0 0 0-.31-.05c-.26 0-.51.1-.71.29l-2.2 2.2a15.15 15.15 0 0 1-6.59-6.59l2.2-2.2c.28-.28.36-.67.25-1.02A11.4 11.4 0 0 1 8.5 4c0-.55-.45-1-1-1"/></svg>',
}

STATS = [("10", "+", "Years in practice"), ("300", "+", "Companies served"), ("25", "+", "Sectors served")]

FEATURES = [
    ("done", "One team for tax, audit, company law and FEMA."),
    ("celebration", "A decade of experience across 25+ sectors."),
    ("verified-user", "We deal with the tax notices, so you don't."),
    ("call", "Straight advice from a CA who actually picks up."),
]

# Step icons from the original How We Work component.
PROCESS_ICONS = [
    '<svg aria-hidden="true" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path d="M 0 7.5 C 0 3.358 3.358 0 7.5 0 C 11.642 0 15 3.358 15 7.5 C 15 11.642 11.642 15 7.5 15 C 3.358 15 0 11.642 0 7.5 Z" fill-opacity="0" fill="currentColor" transform="translate(3 3)"/><path d="M 0 7.5 C 0 3.358 3.358 0 7.5 0 C 11.642 0 15 3.358 15 7.5 C 15 11.642 11.642 15 7.5 15 C 3.358 15 0 11.642 0 7.5 Z" fill="transparent" stroke-dasharray="" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" stroke="currentColor" transform="translate(3 3)"/><path d="M 0 0 L 5.197 5.197" fill="transparent" stroke-dasharray="" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" stroke="currentColor" transform="translate(15.803 15.803)"/></svg>',
    '<svg aria-hidden="true" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path d="M 16.5 4.5 L 0 4.5 L 0 0.75 C 0 0.336 0.336 0 0.75 0 L 15.75 0 C 16.164 0 16.5 0.336 16.5 0.75 Z" fill-opacity="0" fill="currentColor" transform="translate(3.75 3.75)"/><path d="M 0.75 16.5 C 0.336 16.5 0 16.164 0 15.75 L 0 0.75 C 0 0.336 0.336 0 0.75 0 L 15.75 0 C 16.164 0 16.5 0.336 16.5 0.75 L 16.5 15.75 C 16.5 16.164 16.164 16.5 15.75 16.5 Z" fill="transparent" stroke-dasharray="" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" stroke="currentColor" transform="translate(3.75 3.75)"/><path d="M 0 0 L 0 3" fill="transparent" stroke-dasharray="" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" stroke="currentColor" transform="translate(16.5 2.25)"/><path d="M 0 0 L 0 3" fill="transparent" stroke-dasharray="" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" stroke="currentColor" transform="translate(7.5 2.25)"/><path d="M 0 0 L 16.5 0" fill="transparent" stroke-dasharray="" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" stroke="currentColor" transform="translate(3.75 8.25)"/><path d="M 0 2.25 L 2.25 4.5 L 6.75 0" fill="transparent" stroke-dasharray="" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" stroke="currentColor" transform="translate(8.625 12)"/></svg>',
    '<svg aria-hidden="true" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path d="M 0 9 C 0 4.029 4.029 0 9 0 C 13.971 0 18 4.029 18 9 C 18 13.971 13.971 18 9 18 C 4.029 18 0 13.971 0 9 Z" fill-opacity="0" fill="currentColor" transform="translate(3 3)"/><path d="M 0 3 L 2.25 5.25 L 7.5 0" fill="transparent" stroke-dasharray="" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" stroke="currentColor" transform="translate(8.25 9.75)"/><path d="M 0 9 C 0 4.029 4.029 0 9 0 C 13.971 0 18 4.029 18 9 C 18 13.971 13.971 18 9 18 C 4.029 18 0 13.971 0 9 Z" fill="transparent" stroke-dasharray="" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" stroke="currentColor" transform="translate(3 3)"/></svg>',
    '<svg aria-hidden="true" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path d="M 9 0 C 4.029 0 0 4.029 0 9 C 0 13.971 4.029 18 9 18 C 13.971 18 18 13.971 18 9 C 18 4.029 13.971 0 9 0 Z M 10.5 10.5 L 4.5 13.5 L 7.5 7.5 L 13.5 4.5 Z" fill-opacity="0" fill="currentColor" transform="translate(3 3)"/><path d="M 0 9 C 0 4.029 4.029 0 9 0 C 13.971 0 18 4.029 18 9 C 18 13.971 13.971 18 9 18 C 4.029 18 0 13.971 0 9 Z" fill="transparent" stroke-dasharray="" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" stroke="currentColor" transform="translate(3 3)"/><path d="M 9 0 L 3 3 L 0 9 L 6 6 Z" fill="transparent" stroke-dasharray="" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" stroke="currentColor" transform="translate(7.5 7.5)"/></svg>',
]

# Focal point of each photo (CSS object-position) so faces stay in frame
# whatever the crop. Values come from the original Framer site.
FOCUS = {
    "team-hero": "50% 30%",
    "pratik-portrait": "50.4% 16.4%",
    "desk-review": "50% 50%",
    "process-understand": "51.4% 18.1%",
    "process-plan": "53.8% 40.7%",
    "process-execute": "50% 50%",
    "process-advise": "58% 23%",
    "about-story": "50% 0%",
    "about-vision": "0% 0%",
    "team-pratik": "50.9% 16.3%",
    "team-arpita": "50.2% 20.8%",
    "team-arjun": "51.4% 20.8%",
    "team-shivshankar": "51% 25.9%",
    "team-abhijit": "50.4% 22.3%",
    "team-samruddhi": "50% 50%",
}

def focus(name):
    pos = FOCUS.get(name)
    return f' style="object-position:{pos}"' if pos else ""

PROCESS = [
    ("Understand", "Know the full picture", "We start by getting to know your business, your books and what you actually need, so nothing is built on guesswork.", "process-understand"),
    ("Plan", "Ahead of every deadline", "We map out the filings, deadlines and tax positions ahead of time, and flag anything that needs attention early.", "process-plan"),
    ("Execute", "Done right, and on time", "We take care of the returns, audits and compliance, accurately and on time, with one team accountable throughout.", "process-execute"),
    ("Advise", "Always a step ahead", "We keep you posted on changes that affect you and plan for what's next, so nothing catches you off guard.", "process-advise"),
]

FAQ = [
    ("What services do you offer?", "Everything a business or individual needs in one place: income tax, GST, audits, company law and secretarial work, FEMA and international taxation, and complete co-operative society services. If it touches your numbers or your compliance, we most likely handle it."),
    ("Do you work with clients outside Pune?", "Yes. We're based in Pune with a second office in Chakan, and we work with clients across India, including NRIs. Most of the work happens through online filing and collaboration, so location is rarely a barrier."),
    ("Can you handle both my business and my personal taxes?", "Yes, and many clients prefer it that way. When one team looks after your company compliance and your personal returns, everything stays consistent and nothing falls through the gap between two advisors."),
    ("What if I get a notice from the income tax or GST department?", "Bring it to us. We review the notice, prepare the response, and represent you before the authorities through assessments and appeals, so you are not facing the department on your own."),
    ("How do your fees work?", "Fees depend on the scope of work, so we keep it simple. After an initial conversation about what you need, we give you a clear estimate up front, with no surprises later."),
]

TEAM = [
    ("CA Pratik Gujarathi", "Founder", "FCA, M.Com", "team-pratik"),
    ("CS Arpita Gujarathi", "Company Secretary", "FCS, DTL, B.Com", "team-arpita"),
    ("Arjun Malghe", "Senior Auditor", "GDC&A, M.Com", "team-arjun"),
    ("Shivshankar Randale", "Tax, Audit & Accounts", "CA Finalist, GDC&A, M.Com, LLB", "team-shivshankar"),
    ("Abhijit Lawadkar", "Income Tax & GST", "M.Com, GDC&A", "team-abhijit"),
    ("Samruddhi Kshirsagar", "Financial Management", "CA Finalist, B.Com", "team-samruddhi"),
]

# ---------------------------------------------------------------------------
# Shared fragments
# ---------------------------------------------------------------------------
ICON_WA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.5-.6c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5-.1-.2-.7-1.6-.9-2.2-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3zM12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2z"/></svg>'
ICON_LI = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.4 2H3.6A1.6 1.6 0 0 0 2 3.6v16.8A1.6 1.6 0 0 0 3.6 22h16.8a1.6 1.6 0 0 0 1.6-1.6V3.6A1.6 1.6 0 0 0 20.4 2zM8 19H5V9h3zM6.5 7.7a1.7 1.7 0 1 1 0-3.4 1.7 1.7 0 0 1 0 3.4zM19 19h-3v-4.9c0-1.2 0-2.7-1.6-2.7s-1.9 1.3-1.9 2.6V19h-3V9h2.9v1.4a3.2 3.2 0 0 1 2.9-1.6c3.1 0 3.7 2 3.7 4.7z"/></svg>'
ICON_YT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23 7.2a2.9 2.9 0 0 0-2-2C19.2 4.7 12 4.7 12 4.7s-7.2 0-9 .5a2.9 2.9 0 0 0-2 2A30 30 0 0 0 .5 12a30 30 0 0 0 .5 4.8 2.9 2.9 0 0 0 2 2c1.8.5 9 .5 9 .5s7.2 0 9-.5a2.9 2.9 0 0 0 2-2 30 30 0 0 0 .5-4.8 30 30 0 0 0-.5-4.8zM9.7 15.1V8.9l6 3.1-6 3.1z"/></svg>'
ICON_FB = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 22v-8.2h2.8l.4-3.3h-3.2V8.4c0-.9.3-1.6 1.6-1.6h1.7V3.9c-.3 0-1.3-.1-2.5-.1-2.5 0-4.1 1.5-4.1 4.2v2.5H7.4v3.3h2.8V22z"/></svg>'


def head(title: str, desc: str, path: str, og_image: str = "/assets/img/og-image.jpg", jsonld: str = "", index: bool = True) -> str:
    url = SITE_URL + path
    robots = "index, follow, max-image-preview:large" if index else "noindex, follow"
    full_title = title if SITE_NAME in title else f"{title} | {SITE_NAME}"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{SITE_URL}{og_image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(SITE_NAME)} website, Chartered Accountants in Pune">
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(full_title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{SITE_URL}{og_image}">
<meta name="twitter:image:alt" content="{esc(SITE_NAME)} website, Chartered Accountants in Pune">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/img/favicon-32.png">
<link rel="icon" type="image/png" sizes="64x64" href="/assets/img/favicon-64.png">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/img/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/bricolage-grotesque-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/manrope-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/style.css">
{analytics()}{jsonld}</head>
<body>
{gtm_noscript()}<a class="skip-link" href="#main">Skip to content</a>
"""


def header() -> str:
    links = "".join(f'<a href="{h}">{esc(l)}</a>' for l, h in NAV) + '<a class="nav__cta" href="/contact/">Get in Touch</a>'
    return f"""<header class="site-header">
  <div class="wrap pad">
    <a class="logo" href="/" aria-label="{esc(SITE_NAME)} home"><img src="/assets/img/logo.svg" alt="PG&amp;A Chartered Accountants" width="80" height="35"></a>
    <nav class="nav" aria-label="Main">{links}</nav>
    <a class="btn header-cta" href="/contact/">Get in Touch</a>
    <button class="nav-toggle" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
  </div>
</header>
<main id="main">
"""


def newsletter() -> str:
    return f"""<section class="newsletter">
  <div class="wrap">
    <span class="label">Stay updated</span>
    <h2>Never miss a deadline</h2>
    <form action="https://formsubmit.co/{FORM_EMAIL}" method="POST" data-loops="{LOOPS_FORM_URL}" data-group="{LOOPS_GROUP_NEWSLETTER}" data-done="Thank you, you&#39;re on the list. We&#39;ll email you before the deadlines that matter.">
      <input type="hidden" name="_subject" value="Newsletter signup from capratikgujarathi.com">
      <input type="hidden" name="_next" value="{SITE_URL}/thank-you/">
      <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
      <input type="email" name="email" placeholder="Your Email" required aria-label="Your email">
      <button class="btn btn--outline" type="submit">Send</button>
    </form>
    <p class="form__status" role="status" aria-live="polite" hidden></p>
  </div>
</section>
"""


def footer() -> str:
    addr = "<br>".join(esc(l) for l in ADDRESS_LINES)
    board = " / ".join(f'<a href="tel:{p.replace("-", "")}">{p}</a>' for p in PHONE_BOARD)
    wa_tel = "tel:+91" + PHONE_WHATSAPP.replace(" ", "")
    direct_tel = "tel:+91" + PHONE_DIRECT.replace(" ", "")
    return f"""</main>
<footer class="site-footer">
  <div class="wrap footer-main">
    <div class="footer-brand">
      <a class="logo" href="/"><img src="/assets/img/logo.svg" alt="PG&amp;A Chartered Accountants" width="120" height="52"></a>
      <div class="footer-brand__name">Pratik Gujarathi &amp; Associates</div>
      <p class="k">Head Office</p>
      <div class="footer-brand__name city">Pune</div>
      <address><a href="{MAPS_LINK}" target="_blank" rel="noopener">{addr}</a></address>
    </div>
    <div class="footer-links">
      <span class="k">Pages</span>
      <ul>
        <li><a href="/about/">About</a></li>
        <li><a href="/services/">Services</a></li>
        <li><a href="/contact/">Contact</a></li>
      </ul>
      <span class="k">Contact</span>
      <ul class="tight">
        <li>Board Line : {board}</li>
        <li>WhatsApp : <a href="{wa_tel}">{PHONE_WHATSAPP}</a></li>
        <li>Direct Line : <a href="{direct_tel}">{PHONE_DIRECT}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      </ul>
      <div class="social">
        <a href="{SOCIAL['linkedin']}" target="_blank" rel="noopener noreferrer" aria-label="LinkedIn">{ICON_LI}</a>
        <a href="{SOCIAL['youtube']}" target="_blank" rel="noopener noreferrer" aria-label="YouTube">{ICON_YT}</a>
        <a href="{SOCIAL['facebook']}" target="_blank" rel="noopener noreferrer" aria-label="Facebook">{ICON_FB}</a>
      </div>
    </div>
  </div>
  <div class="wrap footer-bottom">
    <span>&copy; Pratik Gujarathi &amp; Associates <span data-year>2026</span>. All Rights Reserved</span>
    <span>Designed by {esc(DESIGNER)}</span>
  </div>
</footer>
<a class="wa-float" href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" aria-label="Chat on WhatsApp">{ICON_WA}</a>
<script src="/assets/js/main.js" defer></script>
</body>
</html>
"""


def page_head_band(title: str, label: str = "") -> str:
    lab = f'<span class="label">{esc(label)}</span>' if label else ""
    return f'<section class="page-head"><div class="wrap">{lab}<h1>{esc(title)}</h1></div></section>\n'


def services_grid() -> str:
    cards = []
    for i, s in enumerate(SERVICES, 1):
        cards.append(f"""    <a class="service-card" href="/services/{s['slug']}/">
      <span class="service-card__num">/0{i}</span>
      <h3>{esc(s['title'])}</h3>
      <p>{esc(s['summary'])}</p>
      <span class="service-card__more">See Details</span>
      <span class="service-card__go" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 11h12.2l-5.6-5.6L12 4l8 8-8 8-1.4-1.4 5.6-5.6H4z" fill="currentColor"/></svg></span>
    </a>""")
    return "\n".join(cards)


def org_jsonld() -> str:
    import json
    data = {
        "@context": "https://schema.org",
        "@type": "AccountingService",
        "name": SITE_NAME,
        "url": SITE_URL,
        "email": EMAIL,
        "telephone": "+91" + PHONE_WHATSAPP.replace(" ", ""),
        "logo": f"{SITE_URL}/assets/img/logo.svg",
        "image": f"{SITE_URL}/assets/img/og-image.jpg",
        "foundingDate": "2016",
        "hasMap": MAPS_LINK,
        "priceRange": "₹₹",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Office No. 90A, Second Floor, Kumar Prestige Point, Bajirao Road, 283 Shukrawar Peth",
            "addressLocality": "Pune",
            "addressRegion": "Maharashtra",
            "postalCode": "411002",
            "addressCountry": "IN",
        },
        "areaServed": "Pune, India",
        "openingHoursSpecification": [{
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
            "opens": "10:00", "closes": "19:00",
        }],
        "sameAs": [SOCIAL["linkedin"], SOCIAL["youtube"]],
    }
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'


def gtm_noscript() -> str:
    if not GTM_ID:
        return ""
    return f'<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>\n'


def analytics() -> str:
    out = ""
    if GTM_ID:
        out += ("<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});"
                "var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;"
                "j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})"
                f"(window,document,'script','dataLayer','{GTM_ID}');</script>\n")
    if not GA_ID:
        return out
    return out + (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>\n'
            f'<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{GA_ID}",{{anonymize_ip:true}});</script>\n')


def contact_jsonld() -> str:
    import json
    data = {
        "@context": "https://schema.org",
        "@type": "ContactPage",
        "url": SITE_URL + "/contact/",
        "mainEntity": {
            "@type": "AccountingService",
            "name": SITE_NAME,
            "url": SITE_URL,
            "email": EMAIL,
            "telephone": "+91" + PHONE_WHATSAPP.replace(" ", ""),
            "hasMap": MAPS_LINK,
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "Office No. 90A, Second Floor, Kumar Prestige Point, Bajirao Road, 283 Shukrawar Peth",
                "addressLocality": "Pune", "addressRegion": "Maharashtra", "postalCode": "411002", "addressCountry": "IN",
            },
            "contactPoint": [
                {"@type": "ContactPoint", "telephone": "+91-" + PHONE_BOARD[0], "contactType": "customer service", "areaServed": "IN"},
                {"@type": "ContactPoint", "telephone": "+91" + PHONE_WHATSAPP.replace(" ", ""), "contactType": "customer service", "areaServed": "IN"},
            ],
        },
    }
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'


def team_jsonld() -> str:
    """Organization with founder and staff, for the About page."""
    import json
    def person(name, role, img):
        return {"@type": "Person", "name": name, "jobTitle": role, "image": f"{SITE_URL}/assets/img/{img}.webp",
                "worksFor": {"@type": "Organization", "name": SITE_NAME}}
    data = {
        "@context": "https://schema.org",
        "@type": "AccountingService",
        "name": SITE_NAME,
        "url": SITE_URL + "/about/",
        "foundingDate": "2016",
        "founder": person(*TEAM[0][:2], TEAM[0][3]),
        "employee": [person(n, r, img) for n, r, _, img in TEAM[1:] if img != "team-samruddhi"] + [person(*TEAM[5][:2], TEAM[5][3]) | {"image": None}],
    }
    for e in data["employee"]:
        if e.get("image") is None: del e["image"]
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------
def home() -> str:
    stats = "".join(
        f'<div class="stats__item"><div class="stats__num" data-count="{n}" data-suffix="{s}">{n}{s}</div><div class="stats__cap">{esc(c)}</div></div>'
        for n, s, c in STATS
    )
    feats = "".join(f'<div class="features__item">{ICONS[i]}<span>{esc(f)}</span></div>' for i, f in FEATURES)
    tabs = "".join(
        f'<button class="process__tab" role="tab" aria-selected="false"><span class="t">{esc(t)}</span><span class="bar"><i></i></span></button>'
        for t, _, _, _ in PROCESS
    )
    panels = "".join(
        f'<div class="process__panel" role="tabpanel">'
        f'<div class="process__content"><div class="process__icon">{PROCESS_ICONS[k]}</div><h3>{esc(h)}</h3><p>{esc(d)}</p></div>'
        f'<div class="process__media"><img src="/assets/img/{img}.webp" alt="" width="1200" height="1200"{focus(img)}{"" if k == 0 else " loading=\"lazy\""}></div>'
        f'</div>'
        for k, (_, h, d, img) in enumerate(PROCESS)
    )
    faq = "".join(
        f'<div class="faq__item"><button class="faq__q" aria-expanded="false">{esc(q)}</button><div class="faq__a"><div><p>{esc(a)}</p></div></div></div>'
        for q, a in FAQ
    )
    body = f"""<section class="hero wrap">
  <div class="hero__text">
    <div class="hero__copy">
      <h1>Smart <span class="accent">financial solutions</span> for growing businesses</h1>
      <p class="lede">From income tax and GST to audits, company law and FEMA, our Pune-based team handles your compliance end to end. Clear advice, every deadline met, and one team accountable for all of it.</p>
      <a class="btn" href="/services/">See Services</a>
    </div>
    <div class="stats">{stats}</div>
  </div>
  <div class="media hero__media"><img src="/assets/img/team-hero.webp" alt="The Pratik Gujarathi &amp; Associates team" width="1440" height="1033" fetchpriority="high"{focus("team-hero")}></div>
</section>

<section class="section split wrap">
  <div class="split--text" style="display:flex;flex-direction:column;justify-content:center">
    <span class="label">About Us</span>
    <h2 style="margin-bottom:36px">A finance team that knows your business <span class="accent">as well as you do</span></h2>
    <p class="lede" style="margin-bottom:40px">For the last decade, businesses, societies and individuals across Pune have trusted us with their numbers. We're Chartered Accountants, Company Secretaries and advisors working as one team, handling tax, audit, company law and FEMA together, so you get clear answers and a single point of accountability instead of chasing three different firms. We stay close to your business, flag issues before they grow, and make sure nothing slips.</p>
    <a class="btn" href="/about/">Learn More</a>
  </div>
  <div class="features">{feats}</div>
</section>

<section class="section split wrap split--media-first">
  <div class="media" style="aspect-ratio:1.24/1"><img src="/assets/img/pratik-portrait.webp" alt="CA Pratik Gujarathi" width="1000" height="1273" loading="lazy"{focus("pratik-portrait")}></div>
  <div class="quote-block border-l">
    <blockquote>Good accounting is quiet. It keeps your deadlines met, your filings clean, and your surprises few. That's the firm we set out to build, and the standard we hold ourselves to.</blockquote>
    <cite>CA PRATIK GUJARATHI</cite>
    <div class="cred">FCA, M.Com</div>
  </div>
</section>

<section class="section wrap">
  <div class="section-head">
    <span class="label">Explore Our Services</span>
    <h2>What We Do</h2>
  </div>
  <div class="services">
{services_grid()}
  </div>
</section>

<section class="section split wrap">
  <div class="split--text" style="display:flex;flex-direction:column;justify-content:center">
    <h2 style="margin-bottom:36px">We treat your numbers like they're our own</h2>
    <p class="lede" style="margin-bottom:40px">From a single return to a full audit, every client gets the same attention, the same care, and answers you can act on.</p>
    <a class="btn" href="/contact/">Book a Consultation</a>
  </div>
  <div class="media media--tall"><img src="/assets/img/desk-review.webp" alt="" width="1440" height="786" loading="lazy"></div>
</section>

<section class="section split wrap">
  <div class="panel--orange">
    <h2>Most firms refer your secretarial work out. We keep it in the building.</h2>
    <p>When your CA and your CS are the same office, nothing falls between them. Your tax filing knows what your board resolved; your MCA filing knows what your auditor found. One team, one engagement, one person answerable to you.</p>
  </div>
  <div class="firms">
    <div class="firm">
      <img src="/assets/img/ca-india.svg" alt="CA India" width="64" height="48">
      <div><h3>Pratik Gujarathi &amp; Associates</h3><p>Chartered Accountants and a member firm of ICAI, providing assurance, taxation, FEMA and advisory services.</p></div>
    </div>
    <div class="firm">
      <img src="/assets/img/cs-logo.svg" alt="Company Secretaries" width="64" height="48">
      <div><h3>Arpita Gujarathi &amp; Associates</h3><p>Company Secretaries, specializing in corporate, legal, secretarial, restructuring and joint venture services.</p></div>
    </div>
  </div>
</section>

<section class="section wrap">
  <div class="section-head">
    <span class="label">How We Work</span>
    <h2>Simple, start to finish</h2>
  </div>
  <div class="process">
    <div class="process__tabs" role="tablist">{tabs}</div>
    <div class="process__stage">{panels}</div>
  </div>
</section>

<section class="section wrap">
  <div class="section-head">
    <span class="label">Frequently Asked Questions</span>
    <h2>Questions, answered</h2>
  </div>
  <div class="faq">{faq}</div>
</section>
"""
    return head(SITE_NAME + " | Chartered Accountants in Pune", DEFAULT_DESC, "/", jsonld=org_jsonld()) + header() + body + newsletter() + footer()


def about() -> str:
    stats = "".join(
        f'<div class="stats__item"><div class="stats__num" data-count="{n}" data-suffix="{s}">{n}{s}</div><div class="stats__cap">{esc(c if c != "Years in practice" else "Years of practice")}</div></div>'
        for n, s, c in STATS
    )
    members = "".join(
        f'<div class="member"><div class="media"><img src="/assets/img/{img}.webp" alt="{esc(n)}" width="800" height="752"{focus(img)}></div><div class="member__body"><h3>{esc(n)}</h3><div class="role">{esc(r)}</div><div>{esc(q)}</div></div></div>'
        for n, r, q, img in TEAM
    )
    body = page_head_band("About Us") + f"""<section class="section split wrap">
  <div class="split--text" style="display:flex;flex-direction:column;justify-content:center">
    <span class="label">Our Story</span>
    <h2 style="margin-bottom:36px">A decade of tax, audit and compliance - Done right</h2>
    <p class="lede">Pratik Gujarathi &amp; Associates was founded in 2016 on a simple idea: a business should be able to get tax, audit, company law and compliance from one team that knows its file. What began as a small Pune practice is now a 15-member team of Chartered Accountants, Company Secretaries and advisors. We have come to look after more than 300 companies and businesses across 25 sectors, and we still work the way we started: close to our clients, straight with our advice, and steady on the deadlines that matter.</p>
  </div>
  <div class="media media--tall"><img src="/assets/img/about-story.webp" alt="Two members of the team discussing a client file in the Pune office" width="1000" height="1341" loading="lazy"{focus("about-story")}></div>
</section>

<section class="section wrap"><div class="stats stats--orange" style="border-top:0">{stats}</div></section>

<section class="section split wrap split--media-first">
  <div class="media media--tall"><img src="/assets/img/about-vision.webp" alt="The team around a meeting table with laptops" width="1440" height="966" loading="lazy"{focus("about-vision")}></div>
  <div class="split--text border-l" style="display:flex;flex-direction:column;justify-content:center">
    <span class="label">Vision</span>
    <h2 style="margin-bottom:36px">To be the one firm a business never outgrows</h2>
    <p class="lede">Our vision is simple. We want to be the firm a business turns to first and stays with as it grows, whether that means a first GST registration today or a group audit ten years from now. As tax and compliance keep getting more complex, our aim is to keep it feeling straightforward for the people we work with: clear advice, work done on time, and a team that knows your file. We would rather grow steadily alongside our clients than chase size, building a practice that businesses, companies, societies and families across Pune can rely on for the long run.</p>
  </div>
</section>

<section class="section wrap">
  <div class="section-head">
    <span class="label">Our Team</span>
    <h2>The people behind your numbers</h2>
  </div>
  <div class="team">{members}</div>
</section>
"""
    return head("About Us", "Founded in 2016, Pratik Gujarathi & Associates is a 15-member team of Chartered Accountants, Company Secretaries and advisors in Pune.", "/about/", jsonld=team_jsonld()) + header() + body + newsletter() + footer()


def services_index() -> str:
    body = page_head_band("Services") + f"""<section class="section wrap">
  <div class="services" style="padding-top:96px">
{services_grid()}
  </div>
</section>
"""
    return head("Services", "Direct tax, GST, audit and assurance, company law and secretarial, FEMA and international tax, and co-operative society services in Pune.", "/services/", jsonld=services_jsonld()) + header() + body + newsletter() + footer()


SERVICE_IMAGES = {  # (width, height, alt) for the banner on each service page
    "service-direct-tax": (1440, 786, "Income tax return paperwork on a desk"),
    "service-gst": (1440, 954, "GST invoices and a returns dashboard"),
    "service-audit": (1440, 786, "A GST reconciliation schedule under a magnifying glass"),
    "service-company-law": (1440, 786, "Company incorporation and ROC filing documents"),
    "service-fema": (1440, 966, "Foreign remittance and FEMA compliance papers"),
    "service-societies": (1440, 786, "A housing society building and its accounts"),
}


def service_jsonld(s: dict) -> str:
    import json
    data = {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": s["title"],
        "description": s["summary"],
        "url": f"{SITE_URL}/services/{s['slug']}/",
        "serviceType": s["title"],
        "areaServed": {"@type": "City", "name": "Pune"},
        "provider": {"@type": "AccountingService", "name": SITE_NAME, "url": SITE_URL, "telephone": "+91" + PHONE_WHATSAPP.replace(" ", "")},
    }
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'


def services_jsonld() -> str:
    import json
    data = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "Services",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": s["title"], "url": f"{SITE_URL}/services/{s['slug']}/"}
            for i, s in enumerate(SERVICES)
        ],
    }
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'


def service_page(s: dict) -> str:
    intro = "".join(f"<p>{esc(p)}</p>" for p in s["intro"])
    items = "".join(f"<li>{esc(i)}</li>" for i in s["handle"])
    w, h, alt = SERVICE_IMAGES[s["image"]]
    body = page_head_band(s["title"], "Service") + f"""<section class="section wrap">
  <div class="article">
    <div class="media"><img src="/assets/img/{s['image']}.webp" alt="{esc(alt)}" width="{w}" height="{h}"></div>
    <div class="article__body">
      {intro}
      <h2 class="h3">What we handle:</h2>
      <ul>{items}</ul>
      <p class="closing">{esc(s['closing'])}</p>
    </div>
  </div>
</section>
"""
    return head(s["title"], s["summary"], f"/services/{s['slug']}/", jsonld=service_jsonld(s)) + header() + body + newsletter() + footer()


def contact() -> str:
    options = ["Tax & GST", "Audit & Assurance", "Company & Compliance", "Co-operative Societies", "Not sure yet"]
    opts = "".join(f'<option value="{esc(o)}">{esc(o)}</option>' for o in options)
    body = page_head_band("Contact") + f"""<section class="section split wrap">
  <div class="contact-form">
    <h2>Leave Us A Message</h2>
    <form class="form" action="https://formsubmit.co/{FORM_EMAIL}" method="POST" data-loops="{LOOPS_FORM_URL}" data-group="{LOOPS_GROUP_CONTACT}" data-next="/thank-you/" data-notify="{FORM_EMAIL}">
      <input type="hidden" name="_subject" value="New enquiry from capratikgujarathi.com">
      <input type="hidden" name="_template" value="table">
      <input type="hidden" name="_next" value="{SITE_URL}/thank-you/">
      <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off">
      <div><label for="f-name">Full Name*</label><input id="f-name" type="text" name="firstName" placeholder="Your name" required></div>
      <div><label for="f-email">Email*</label><input id="f-email" type="email" name="email" placeholder="email@example.com" required></div>
      <div><label for="f-phone">Phone*</label><input id="f-phone" type="tel" name="phone" placeholder="Enter 10-digit WhatsApp number" inputmode="numeric" pattern="[0-9]{{10}}" maxlength="10" required></div>
      <div><label for="f-topic">What do you need help with?*</label><select id="f-topic" name="helpTopic" required><option value="" disabled selected>Select…</option>{opts}</select></div>
      <div><label for="f-msg">Message</label><textarea id="f-msg" name="notes" placeholder="A few lines about what you need" maxlength="300"></textarea></div>
      <button class="btn" type="submit">Send Message</button>
      <p class="form__status" role="status" aria-live="polite" hidden></p>
    </form>
  </div>
  <div class="assoc">
    <h3 class="assoc__title">Associated firms</h3>
    <h3>Pratik Prakash Gujarathi HUF</h3>
    <p>408, Unicorn Bliss Society, Off Vishal Garden, Shikrapur Road, Chakan, Tal. Khed</p>
    <h3>Arpita Gujarathi &amp; Associates</h3>
    <p>Office No. 1 &amp; 2, Marutrao Ghule Patsanstha Complex, in front of Saisimran Petrol Pump, Newasa, Tal. Newasa, Maharashtra 414603</p>
  </div>
</section>

<section class="contact-strip wrap">
  <a href="tel:+919168606060">+91 9168606060</a>
  <a href="mailto:{EMAIL}">{EMAIL}</a>
  <a href="{MAPS_LINK}" target="_blank" rel="noopener">Office No. 90A, Second Floor, Kumar Prestige Point, Bajirao Road, Pune 411 002</a>
</section>
"""
    return head("Contact", "Get in touch with Pratik Gujarathi & Associates, Chartered Accountants in Pune. Call, WhatsApp or send us a message.", "/contact/", jsonld=contact_jsonld()) + header() + body + newsletter() + footer()


def thank_you() -> str:
    body = """<section class="notfound wrap">
  <span class="label">Message received</span>
  <h1>Thank you</h1>
  <p>We have your message and will get back to you shortly. For anything urgent, call or WhatsApp us on 9168 606060.</p>
  <a class="btn" href="/">Back to Home</a>
</section>
"""
    return head("Thank you", "Your message has been sent.", "/thank-you/", index=False) + header() + body + footer()


def not_found() -> str:
    body = """<section class="notfound wrap">
  <span class="label">404</span>
  <h1>Page not found</h1>
  <p>The page you are looking for does not exist or has moved. Try one of these instead.</p>
  <div class="actions">
    <a class="btn" href="/">Back to Home</a>
    <a class="btn btn--line" href="/services/">Our Services</a>
    <a class="btn btn--line" href="/contact/">Contact Us</a>
  </div>
</section>
"""
    return head("Page not found", "The page you are looking for does not exist.", "/404.html", index=False) + header() + body + footer()


# ---------------------------------------------------------------------------
# Build
# ---------------------------------------------------------------------------
def write(path: str, content: str) -> None:
    p = ROOT / path.lstrip("/")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    print(f"  {path}")


def last_change_date() -> str:
    """Date of the last commit touching the site's sources, for the sitemap; today if git is unavailable."""
    import datetime, subprocess
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", "build.py", "assets"], capture_output=True, text=True, cwd=ROOT, check=True).stdout.strip()
        if out:
            return out
    except Exception:
        pass
    return datetime.date.today().isoformat()


def main() -> None:
    print("Building pages:")
    pages = {
        "/index.html": home(),
        "/about/index.html": about(),
        "/services/index.html": services_index(),
        "/contact/index.html": contact(),
        "/thank-you/index.html": thank_you(),
        "/404.html": not_found(),
    }
    for s in SERVICES:
        pages[f"/services/{s['slug']}/index.html"] = service_page(s)
    for path, html in pages.items():
        write(path, html)

    urls = ["/", "/about/", "/services/", "/contact/"] + [f"/services/{s['slug']}/" for s in SERVICES]
    lastmod = last_change_date()
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sitemap += "".join(f"  <url><loc>{SITE_URL}{u}</loc><lastmod>{lastmod}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    write("/site.webmanifest", json.dumps({
        "name": SITE_NAME, "short_name": "PG&A", "start_url": "/", "display": "browser",
        "background_color": "#ffffff", "theme_color": "#ffffff",
        "icons": [{"src": "/assets/img/icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "/assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"}],
    }, indent=2) + "\n")
    write("/sitemap.xml", sitemap)
    write("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    print("Done.")


if __name__ == "__main__":
    main()
