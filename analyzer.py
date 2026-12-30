import re

VAGUE_TERMS = {
    "as soon as possible": "The deadline needs a specific date or agreed milestone.",
    "user-friendly": "The target users and expected ease of use are not specified.",
    "modern": "“Modern” can mean different visual styles; ask for examples.",
    "attractive": "The visual preferences or design references are missing.",
    "professional": "The expected brand tone and visual standards are not defined.",
    "fast": "No measurable speed or response-time target is given.",
    "soon": "No exact deadline or milestone is stated.",
    "secure": "The required security expectations are not described.",
    "reasonable budget": "A numeric budget range or cost limit is needed.",
    "cheap": "No budget range or cost limit is specified.",
    "easy": "The expected user actions or level of simplicity are unclear.",
    "simple": "The expected scope of “simple” needs clarification.",
    "best": "The success criteria for “best” are not defined.",
    "advanced": "The expected advanced capabilities are not listed.",
    "unique": "The desired points of difference are not described.",
}

FEATURE_RULES = [
    ("Website", [r"\bwebsite\b", r"\bweb site\b"]),
    ("Product catalogue", [r"\b(?:product|item)s?\s+(?:catalog(?:ue)?|listing|list)\b", r"\b(?:browse|view|see|display|show)\s+(?:the\s+)?(?:food\s+)?menu\b", r"\b(?:see|view|browse|display|show)\s+(?:all\s+)?(?:our\s+)?(?:cakes|pastries|cookies|products|items)\b", r"\bproduct catalogue\b"]),
    ("Online ordering", [r"\bonline order(?:ing)?\b", r"\border(?:s|ing)?\s+(?:online|through the website|on the website)\b", r"\bplace\s+(?:an?\s+)?orders?\b", r"\bcustomers?\s+(?:can|should be able to)\s+order\b"]),
    ("Shopping cart", [r"\bshopping cart\b", r"\badd\s+(?:items?|products?|food)\s+to\s+(?:the|their)\s+cart\b", r"\bcart\s+(?:review|checkout)\b"]),
    ("Cash on delivery", [r"\bcash\s+on\s+delivery\b", r"\bpay\s+(?:by|with)\s+cash\s+(?:on|at)\s+delivery\b", r"\bcod\b"]),
    ("Order tracking", [r"\btrack\s+(?:their\s+|my\s+)?orders?\b", r"\border\s+tracking\b", r"\btrack(?:ing)?\s+(?:the\s+)?delivery\b"]),
    ("Order notifications", [r"\border\s+confirmation\s+notifications?\b", r"\b(?:send|receive)\s+(?:order\s+)?notifications?\b", r"\border\s+confirmation\s+(?:email|sms|message)\b"]),
    ("Menu management", [r"\bmenu\s+(?:items?|management)\b", r"\badd\s+or\s+remove\s+menu\s+items?\b", r"\bmanage\s+(?:the\s+)?menu\b"]),
    ("Online payments", [r"\bonline payments?\b", r"\bpayment(?:s)?\s+(?:through|on|via)\s+(?:the\s+)?website\b", r"\bpayment integration\b", r"\bpay online\b"]),
    ("Contact option", [r"\bcontact us\b", r"\bcontact form\b", r"\bask questions\b", r"\bget in touch\b"]),
    ("Responsive design", [r"\bmobile phones?\b", r"\bmobile devices?\b", r"\bcomputers?\b", r"\bdesktop\b", r"\bresponsive\b", r"\bmobile and desktop\b"]),
    ("Admin panel", [r"\badmin(?:istrator)?\s+(?:panel|dashboard|area)\b", r"\badministration panel\b", r"\badmin staff\b"]),
    ("Product management", [r"\badd new products?\b", r"\bmanage products?\b", r"\bupdate products?\b", r"\badd or remove menu items?\b", r"\bmenu management\b", r"\bproduct management\b"]),
    ("Price management", [r"\bupdate prices?\b", r"\bmanage prices?\b", r"\bprice management\b"]),
    ("Order management", [r"\bmanage customer orders?\b", r"\bmanage incoming orders?\b", r"\bmanage orders?\b", r"\border management\b"]),
    ("User authentication", [r"\blog ?in\b", r"\bsign ?up\b", r"\bauthentication\b", r"\buser accounts?\b"]),
    ("Student management system", [r"\bstudent management system\b", r"\bcollege management system\b", r"\bacademic management system\b"]),
    ("Student portal", [r"\bstudent portal\b"]),
    ("Attendance management", [r"\battendance\b", r"\bupdate attendance\b", r"\battendance records?\b"]),
    ("Marks management", [r"\bmarks?\b", r"\bgrades?\b", r"\bupload marks?\b", r"\bupdate marks?\b"]),
    ("Academic reports", [r"\bacademic reports?\b", r"\breports?\b.*\bdownload\b", r"\bdownload\b.*\breports?\b", r"\breport cards?\b"]),
    ("Teacher portal", [r"\bteachers?\b.*\b(?:upload|update|manage)\b", r"\bteacher portal\b"]),
    ("Role-based access", [r"\b(?:students?|teachers?|admin(?:istrators?)?)\b.*\b(?:roles?|access|accounts?)\b", r"\brole[- ]based access\b", r"\buser roles?\b"]),
    ("Account management", [r"\bmanage\s+(?:(?:student|teacher|user)\s+accounts?|student and teacher accounts?)\b", r"\baccount management\b"]),
    ("Search", [r"\bsearch(?:ing)?\s+(?:for|products?|items?|food items?)\b", r"\bsearch bar\b"]),
    ("Booking system", [r"\bbook(?:ing)?\b", r"\bappointments?\b", r"\breservations?\b"]),
    ("Event management", [r"\bevent management(?: system| website)?\b", r"\bmanage events?\b", r"\bcreate and manage events?\b"]),
    ("Event catalogue", [r"\b(?:browse|view|see|list|display)\s+(?:upcoming\s+)?events?\b", r"\bevent listings?\b", r"\bevent catalogue\b"]),
    ("Event registration", [r"\b(?:register|sign up)\s+for\s+(?:an?\s+)?events?\b", r"\bevent registration\b", r"\battendees?\s+(?:can|should be able to)\s+register\b", r"\bstudents?\s+(?:can|should be able to)\s+.{0,45}\bregister\b", r"\bregister online\b"]),
    ("Event scheduling", [r"\bevent schedules?\b", r"\bschedule\s+(?:an?\s+)?events?\b", r"\bevent dates? and times?\b"]),
    ("Venue management", [r"\bvenue management\b", r"\bmanage (?:event )?venues?\b", r"\bvenue availability\b", r"\bassign venues?\b"]),
    ("Event check-in", [r"\b(?:event )?check[- ]?in\b", r"\bscan\s+(?:a\s+)?(?:qr|ticket)\b", r"\battendance at events?\b"]),
    ("Event notifications", [r"\bevent notifications?\b", r"\bnotify attendees?\b", r"\bevent reminders?\b"]),
]

AREA_CHECKS = [
    ("Target users", [r"\btarget(?:ed)?\s+(?:users?|audience)\b", r"\bfor\s+(?:customers|students|teachers|employees|business owners|small businesses)\b", r"\bintended users?\b", r"\bcustomer(?:s)?\b", r"\bclients?\b", r"\bvisitors?\b", r"\bstudents?\b", r"\bteachers?\b", r"\badmin staff\b"]),
    ("Design or branding references", [r"\bdesign reference(?:s)?\b", r"\bexample websites?\b", r"\bcolour palette\b", r"\bcolor palette\b", r"\bbrand guidelines?\b", r"\bwireframes?\b"]),
    ("Budget or resource limits", [r"(?:₹|rs\.?\s*)\s*\d", r"\$\s*\d", r"\b(?:budget|cost)\s+(?:of|between|under|below|up to)\s*(?:₹|rs\.?|\$)?\s*\d", r"\b\d+\s*(?:to|-)\s*\d+\s*(?:rupees|inr|usd|dollars)\b"]),
    ("Deadline or milestones", [r"\bby\s+\d{1,2}[/-]\d{1,2}(?:[/-]\d{2,4})?\b", r"\bby\s+(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|jul(?:y)?|aug(?:ust)?|sep(?:tember)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\b", r"\bwithin\s+\d+\s+(?:days?|weeks?|months?)\b", r"\b\d+\s+(?:days?|weeks?|months?)\s+from now\b"]),
    ("Success criteria", [r"\bsuccess criteria\b", r"\bmeasure(?:ment)?\b", r"\bmetrics?\b", r"\bgoal(?:s)?\b", r"\btarget(?:s)?\b", r"\bacceptance criteria\b"]),
]

def _sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip()]

def _find_unclear_terms(lower):
    matches = []
    covered = []
    for term, reason in sorted(VAGUE_TERMS.items(), key=lambda item: len(item[0]), reverse=True):
        pattern = re.compile(r"(?<!\w)" + re.escape(term) + r"(?!\w)")
        for match in pattern.finditer(lower):
            span = match.span()
            if any(span[0] >= start and span[1] <= end for start, end in covered):
                continue
            matches.append({"detail": term, "reason": reason})
            covered.append(span)
    return matches

def _clarification_questions(unclear):
    terms = {item["detail"] for item in unclear}
    questions = []
    if terms & {"as soon as possible", "soon"}:
        questions.append("What exact delivery date or milestones do you need?")
    if terms & {"modern", "attractive", "professional", "unique"}:
        questions.append("What visual style and brand identity do you want? Can you share example websites, colours, or design references?")
    for item in unclear:
        if item["detail"] not in {"as soon as possible", "soon", "modern", "attractive", "professional", "unique", "reasonable budget"}:
            questions.append(f"What specifically do you mean by “{item['detail']}” in this project?")
    return questions

def analyze_request(text):
    original = text.strip()
    lower = original.lower()
    sentences = _sentences(original)
    unclear = _find_unclear_terms(lower)

    confirmed = []
    seen = set()
    for label, patterns in FEATURE_RULES:
        for sentence in sentences:
            if any(re.search(pattern, sentence, flags=re.IGNORECASE) for pattern in patterns):
                key = label.casefold()
                if key not in seen:
                    confirmed.append({"detail": label, "evidence": sentence})
                    seen.add(key)
                break

    missing = [
        area for area, patterns in AREA_CHECKS
        if not any(re.search(pattern, lower, flags=re.IGNORECASE) for pattern in patterns)
    ]

    # Ask context-specific questions only when the request makes the topic relevant.
    if re.search(r"\b(?:order|payment|delivery|shipping)\b", lower):
        if not re.search(r"\b(?:delivery|pickup|pick-up|collection|shipping)\b", lower):
            missing.append("Delivery or pickup method")
        if re.search(r"\bonline payments?\b|\bpay online\b|\bonline payment\b", lower) and not re.search(r"\b(?:razorpay|stripe|paypal|payu|cashfree|upi|net banking|payment gateway)\b", lower):
            missing.append("Online payment gateway and methods")
        elif re.search(r"\bpayment", lower) and not re.search(r"\b(?:upi|card|cash|paypal|razorpay|stripe|net banking|payment gateway)\b", lower):
            missing.append("Payment methods")
        if re.search(r"\b(?:notification|notifications|notify|alert|alerts)\b", lower) and not re.search(r"\b(?:email|sms|whatsapp|in-app|push notification)\b", lower):
            missing.append("Notification channel")
        if re.search(r"\b(?:delivery|shipping)\b", lower) and not re.search(r"\b(?:delivery area|delivery zone|service area|pin codes?|postal codes?|delivery radius|delivery fee|delivery charge)\b", lower):
            missing.append("Delivery coverage and fees")

    if re.search(r"\b(?:staff|admin|administrator|organizers?)\b", lower) and not re.search(r"\b(?:role[- ]based|permissions?|access levels?|staff roles?)\b", lower):
        missing.append("Staff roles and permissions")

    if re.search(r"\bevent\b", lower):
        if not re.search(r"\b(?:venue|location|campus|hall|auditorium|online)\b", lower):
            missing.append("Event venue or location")
        if not re.search(r"\b(?:capacity|maximum attendees?|limited seats?|seat limit)\b", lower):
            missing.append("Event capacity")
        if not re.search(r"\b(?:free|₹|rs\.?\s*\d|ticket price|paid event|payment)\b", lower):
            missing.append("Event fees or ticket pricing")

    question_map = {
        "Target users": "Who are the main users or customers, and what do they need to do?",
        "Design or branding references": "Do you have preferred colours, branding, example websites, or design references?",
        "Budget or resource limits": "What is the budget range or maximum project cost?",
        "Deadline or milestones": "What is the required delivery date, and are there interim milestones?",
        "Success criteria": "How will you decide that the completed project is successful?",
        "Delivery or pickup method": "Will customers collect orders, receive home delivery, or need both options?",
        "Payment methods": "Which payment methods or payment gateway should the website support?",
        "Online payment gateway and methods": "Which online payment methods and gateway should be supported (for example UPI, cards, net banking, or a named provider)?",
        "Notification channel": "How should customers receive order updates: email, SMS, WhatsApp, push notifications, or in-app messages?",
        "Staff roles and permissions": "Which staff roles will use the admin area, and what should each role be allowed to view or change?",
        "Event venue or location": "Where will each event take place: on campus, at a specified venue, or online?",
        "Event capacity": "Is there a maximum number of attendees or a seat limit for each event?",
        "Event fees or ticket pricing": "Are events free or paid, and if paid, what ticket categories and prices are required?",
        "Delivery coverage and fees": "Which areas or postal codes will you deliver to, and what delivery fees or minimum-order rules should apply?",
    }
    questions = [question_map[area] for area in missing]
    unclear_questions = _clarification_questions(unclear)
    unclear_terms = {item["detail"] for item in unclear}
    if unclear_terms & {"modern", "attractive", "professional", "unique"}:
        questions = [q for q in questions if not q.startswith("Do you have preferred colours")]
    if unclear_terms & {"as soon as possible", "soon"}:
        questions = [q for q in questions if not q.startswith("What is the required delivery date")]
    questions.extend(unclear_questions)

    # Remove repeated questions and avoid asking twice about the same missing decision.
    normalized_questions = []
    seen_questions = set()
    for question in questions:
        key = re.sub(r"[^a-z0-9]+", " ", question.lower()).strip()
        if key and key not in seen_questions:
            normalized_questions.append(question)
            seen_questions.add(key)
    questions = normalized_questions

    if not questions:
        questions.append("Can you confirm that the details above accurately represent your expectations?")

    return {"confirmed": confirmed, "unclear": unclear, "missing": missing, "questions": questions}


DELIVERABLE_TEMPLATES = {
    "Website": "A complete website with the agreed pages, navigation, and relevant organization information.",
    "Product catalogue": "A browsable product catalogue with agreed categories, product names, descriptions, images, and prices.",
    "Online ordering": "A customer ordering flow covering product selection, cart review, and order submission.",
    "Shopping cart": "A cart where customers can add food items, change quantities, review totals, and proceed to checkout.",
    "Cash on delivery": "A cash-on-delivery option with clear payment instructions and order payment status.",
    "Order tracking": "A customer-facing order status view showing the agreed stages from confirmation to completion or delivery.",
    "Order notifications": "Order confirmation notifications sent through the agreed channel, such as email, SMS, or in-app notification.",
    "Menu management": "Staff tools to add, edit, remove, and organize restaurant menu items.",
    "Online payments": "An agreed payment gateway integration with payment status and confirmation handling.",
    "Contact option": "A contact page or form that lets customers send enquiries using the agreed contact details.",
    "Responsive design": "Responsive page layouts tested on common mobile, tablet, and desktop screen sizes.",
    "Admin panel": "A protected admin dashboard with access limited to authorized staff.",
    "Product management": "Admin functions to add, edit, and remove catalogue products.",
    "Price management": "Admin controls to update product prices and display the current prices to customers.",
    "Order management": "An admin order view with the ability to review orders and update their status.",
    "User authentication": "Registration and sign-in flows with the agreed account and access rules.",
    "Search": "A search feature that helps users find relevant products or content.",
    "Booking system": "A booking flow to submit and review reservations or appointments.",
    "Event management": "An event management workspace for authorized organizers to create, update, publish, and manage college events.",
    "Event catalogue": "An event listing with titles, descriptions, dates, times, and registration availability.",
    "Event registration": "An attendee registration flow with confirmation and a record of each successful registration.",
    "Event scheduling": "Event schedules showing agreed dates, start and end times, and any schedule changes.",
    "Venue management": "Tools to assign event venues and check venue availability for scheduled events.",
    "Event check-in": "An attendee check-in process using an approved attendee list, ticket, or QR code.",
    "Event notifications": "Event confirmations and reminders sent through the agreed notification channel.",
    "Student management system": "A college student-management application with agreed student, teacher, and administrator workflows.",
    "Student portal": "A student-facing portal for viewing event information, managing event registrations, and accessing attendee details within the approved scope.",
    "Attendance management": "Attendance records with student viewing and authorized teacher updates.",
    "Marks management": "A marks module where authorized teachers can upload or update marks and students can view published results.",
    "Academic reports": "Downloadable academic reports generated from the approved student records and assessment data.",
    "Teacher portal": "A protected teacher workspace for the agreed attendance and marks tasks.",
    "Role-based access": "Separate permissions for students, teachers, and admin staff based on their assigned roles.",
    "Account management": "Admin tools to create, update, deactivate, and manage student and teacher accounts.",
}


ACCEPTANCE_CRITERIA = {
    "Website": ["All agreed pages open from navigation without broken links.", "The organization name and all agreed website information are displayed correctly."],
    "Product catalogue": ["Each published product shows its agreed name, category, description, image, and current price.", "Customers can browse agreed categories and open product details."],
    "Online ordering": ["A customer can select an available product, review the cart, and submit an order.", "The submitted order is saved and visible in the admin order view with a reference.", "Unavailable products and invalid quantities cannot be submitted."],
    "Shopping cart": ["Customers can add menu items to the cart and change quantities or remove items.", "The cart displays correct item prices, quantities, and order subtotal before checkout."],
    "Cash on delivery": ["A customer can select cash on delivery at checkout when the option is available.", "The order is saved with an unpaid/cash-on-delivery payment status and is not marked as paid before collection."],
    "Order tracking": ["A signed-in customer can view the current status of their own submitted order.", "Order status changes made by authorized staff are reflected in the customer tracking view.", "Customers cannot view another customer's orders."],
    "Order notifications": ["A confirmation notification is sent after a valid order is successfully placed.", "The notification contains the correct order reference and agreed summary.", "A failed notification does not create a duplicate order."],
    "Menu management": ["Authorized restaurant staff can add, edit, and remove or deactivate menu items.", "Menu changes and availability are reflected in the customer-facing menu."],
    "Online payments": ["A successful test payment records a successful status and shows confirmation.", "Failed, cancelled, and pending payments are not marked as paid.", "Sensitive payment data is not exposed in the client interface."],
    "Contact option": ["A customer can submit an enquiry using the agreed contact method.", "A valid submission shows confirmation and reaches the agreed business contact.", "Required fields and invalid email formats are checked."],
    "Responsive design": ["Agreed pages remain readable and usable at common mobile, tablet, and desktop widths.", "Navigation, forms, tables, dashboards, and other interactive controls do not overlap or require unintended horizontal scrolling."],
    "Admin panel": ["Only authenticated, authorized staff can access protected admin pages and actions.", "Unauthenticated users are denied access to admin functions."],
    "Product management": ["An authorized admin can add, edit, and remove or deactivate a product.", "Changes are saved and reflected in the customer-facing catalogue."],
    "Price management": ["An authorized admin can update a product price using the agreed currency and format.", "Updated prices appear consistently in the catalogue and new orders.", "Invalid or negative prices are rejected."],
    "Order management": ["An authorized admin can view submitted orders and key details.", "An admin can update an order through agreed statuses and the saved status is displayed correctly."],
    "User authentication": ["Users can complete the agreed registration and sign-in flow with valid credentials.", "Invalid credentials are rejected and protected account data is not exposed."],
    "Search": ["A customer can search by an agreed product name or keyword and see relevant results.", "A clear empty state appears when no results match."],
    "Booking system": ["A user can submit a booking with all required details.", "Invalid or unavailable booking requests are prevented and successful submissions are confirmed."],
    "Event management": ["Authorized organizers can create, edit, publish, and cancel events.", "Changes are saved and displayed accurately in the event listings."],
    "Event catalogue": ["Published events show the correct title, description, date, time, and registration status.", "Users can open an event to view its full details."],
    "Event registration": ["An eligible attendee can register for an available event.", "Successful registrations are recorded and duplicate or closed registrations are handled correctly."],
    "Event scheduling": ["Each event displays its approved date, start time, and end time.", "Schedule changes are reflected consistently in event details and attendee views."],
    "Venue management": ["Authorized organizers can assign an available venue to an event.", "Conflicting venue bookings are prevented or clearly flagged."],
    "Event check-in": ["Authorized staff can mark a registered attendee as checked in.", "An attendee cannot be checked in more than once without an explicit correction process."],
    "Event notifications": ["Registered attendees receive notifications through the agreed channel.", "Notifications contain the correct event details and do not confirm failed registrations."],
    "Student management system": ["Student, teacher, and admin workflows are available according to the approved scope.", "Records and actions are saved correctly and can be retrieved by authorized users."],
    "Student portal": ["A student can view the event information and registration details available to their account.", "A student can access only their own registration information and permitted attendee features."],
    "Attendance management": ["A student can view attendance for the correct subjects or periods.", "An authorized teacher can add or update attendance and saved changes are reflected in the student view.", "Unauthorized users cannot modify attendance records."],
    "Marks management": ["An authorized teacher can upload or update marks for the correct course and assessment.", "Students can view only their own published marks.", "Invalid marks and unauthorized changes are rejected."],
    "Academic reports": ["A student can generate and download their own academic report in the agreed format.", "The report displays the correct student, subject, attendance, and marks data.", "A student cannot download another student’s report."],
    "Teacher portal": ["An authenticated teacher can access the attendance and marks functions assigned to them.", "Teachers cannot access admin-only account management functions."],
    "Role-based access": ["Student, teacher, and admin accounts receive only their approved permissions.", "Direct access to restricted pages or actions is denied for unauthorized roles."],
    "Account management": ["Authorized admin staff can create, update, and deactivate student and teacher accounts.", "Account changes are saved and reflected in login/access permissions.", "Admin actions are restricted to authorized admin accounts."]
}

def build_deliverables(result):
    """Create deliverables with testable acceptance criteria."""
    items = []
    for requirement in result.get("confirmed", []):
        label = requirement.get("detail", "")
        output = DELIVERABLE_TEMPLATES.get(
            label, "A working, testable implementation of the " + label.lower() + " requirement."
        )
        criteria = ACCEPTANCE_CRITERIA.get(label, [
            "The feature works as agreed in the approved project scope.",
            "The feature is tested with a normal use case and an invalid or error case.",
            "The client reviews the result and confirms the agreed behaviour."
        ])

        # Tailor the general website deliverable to the project domain when
        # event-management requirements are explicitly present in the request.
        event_labels = {
            "Event management", "Event catalogue", "Event registration",
            "Event scheduling", "Venue management", "Event check-in",
            "Event notifications"
        }
        detected_labels = {
            item.get("detail") for item in result.get("confirmed", [])
        }
        if label == "Website" and detected_labels.intersection(event_labels):
            output = (
                "A complete college event management website with the agreed pages, "
                "navigation, event information, and registration features."
            )
            criteria = [
                "Students can navigate to event listings and view event details.",
                "All agreed website pages and navigation links work correctly.",
                "College event information is displayed accurately."
            ]
        items.append({
            "requirement": label,
            "deliverable": output,
            "acceptance_criteria": criteria,
            "evidence": requirement.get("evidence", "")
        })
    items.extend([
        {
            "requirement": "Client clarification",
            "deliverable": "Record client answers and confirm all unclear wording and missing decisions.",
            "acceptance_criteria": [
                "Every clarification question has a recorded answer or an explicit not-applicable decision.",
                "Open assumptions, constraints, and dependencies are documented."
            ],
            "evidence": ""
        },
        {
            "requirement": "Final approval",
            "deliverable": "Obtain client approval of the project scope and final brief before implementation.",
            "acceptance_criteria": [
                "The client reviews the final scope, deliverables, assumptions, and exclusions.",
                "Approval is recorded before implementation or estimates are treated as final."
            ],
            "evidence": ""
        }
    ])
    return items

def build_markdown_brief(original, result, questions=None, statuses=None):
    questions = questions if questions is not None else result["questions"]
    statuses = statuses or {}
    confirmed_lines = [f"- {x['detail']} (source: {x['evidence']})" for x in result["confirmed"]]
    unclear_lines = [f"- {x['detail']}: {x['reason']}" for x in result["unclear"]]
    missing_lines = [f"- {x} — {statuses.get(x, 'Pending client confirmation')}" for x in result["missing"]]
    question_lines = [f"- {q}" for q in questions if q.strip()]
    return "\n".join([
        "# Project Brief — BriefReady", "", "## 1. Original client request", original, "",
        "## 2. Details stated in the request", *(confirmed_lines or ["- No sufficiently specific details detected."]), "",
        "## 3. Items needing clarification", *(unclear_lines or ["- No obvious vague phrases detected."]), "",
        "## 4. Missing information and status", *(missing_lines or ["- No common missing areas detected."]), "",
        "## 5. Questions for the client", *(question_lines or ["- No questions generated."]), "",
        "## 6. Approval", "- Client review required before scope, estimates, or implementation are finalized.", "",
        "_Generated by BriefReady. Please verify all details with the client._",
    ])
