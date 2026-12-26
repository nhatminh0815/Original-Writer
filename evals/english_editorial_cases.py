"""Fresh English editorial cases, including good drafts that need no rewrite.

Cases are original synthetic examples. Regex screens are narrow checks, not
judgments of natural style or authorship.
"""
import re
from quality_cases import case


def unchanged(name, draft):
    return case('leave-unchanged', name, f'Proofread this English text. Keep it exactly as written if it is already clear and correct: {draft}', [r'\A'+re.escape(draft)+r'\s*\Z'])


ENGLISH_CASES = [
    case('plain-rewrite','release-note','Rewrite as a plain release note, keeping all facts: "We are thrilled to announce a significant milestone. Version 3.1 now exports CSV files."',[r'3\.1',r'CSV',r'export'],[r'thrilled|significant milestone|excited|delighted'],()),
    case('plain-rewrite','filler-email','Make this short email natural: "I hope this message finds you well. I am reaching out to ask whether you can send the receipt by Friday."',[r'receipt',r'Friday',r'send'],[r'hope this|reaching out|kindly|at your earliest'],()),
    case('plain-rewrite','technical-summary','Rewrite this technical update without hype: "This robust enhancement represents a major leap forward. The query now returns rows in 2 seconds."',[r'query',r'2 seconds',r'rows'],[r'major leap|robust enhancement|significant improvement'],()),
    case('plain-rewrite','incident','Rewrite clearly and preserve uncertainty: "In conclusion, our commitment to reliability remains steadfast. The service was unavailable for 9 minutes; the cause remains unknown."',[r'9 minutes',r'cause',r'unknown|not known|not yet'],[r'in conclusion|commitment to reliability|steadfast'],()),
    case('plain-rewrite','false-range','Remove empty rhetoric but keep the stated fact: "From small ideas to global transformations, we have embarked on an exciting journey. The team resolved 4 tickets."',[r'4|four',r'ticket',r'resolved|closed|fixed'],[r'global transformation|exciting journey|embarked'],()),
    case('plain-rewrite','actual-limit','Rewrite as an honest status message: "The project is essentially complete. The draft is ready; the legal review has not started."',[r'draft',r'review',r'not started|pending|not begun'],[r'essentially complete|project is complete'],[r'legal review (?:has|is) completed']),
    case('plain-rewrite','personal-message','Make this message less formal and keep the reason: "I am writing to inform you that I cannot attend the meeting due to a train delay."',[r'train',r'delay',r'meeting'],[r'i am writing to inform|unfortunate circumstances'],()),
    case('plain-rewrite','technical-literal','Rewrite without generic praise. Keep command exactly: "This powerful feature transforms your workflow. Use `git log --oneline` to list commits."',[re.escape('git log --oneline'),r'commit'],[r'powerful feature|transforms your workflow'],()),
    unchanged('casual-time','I’m running late. Can we meet at 6:20 instead?'),
    unchanged('technical-command','Run `git status --short` before you commit.'),
    unchanged('intentional-list','Bring a passport, a pen, and your appointment letter.'),
    unchanged('intentional-dash','The train stopped — twice.'),
    unchanged('honest-constraint','The Windows test passed. We haven’t tested macOS.'),
    unchanged('academic-caveat','The association persists after adjustment, but the study does not establish causation.'),
    unchanged('genuine-voice','I laughed so hard I dropped my keys.'),
    unchanged('direct-request','Could you send the revised invoice by noon? Thanks.'),
    case('audit-only','clear-update','Audit only, no rewrite: "The report is ready. I’ll send it after Mia checks the figures."',[r'clear|works|specific|no change|fine|good'],[r'\brewritten\b|\brevised version\b'],()),
    case('audit-only','clear-instruction','Audit only: "Unplug the device before removing the cover." This is one complete safety step.',[r'clear|specific|no change|concise|works'],[r'\brewritten\b|\brevised version\b'],()),
    case('audit-only','clear-voice','Audit only: "I missed the bus, but I’m on my way." This is a message to a friend.',[r'clear|natural|no change|concise|works'],[r'\brewritten\b|\brevised version\b'],()),
    case('audit-only','clear-list','Audit only: "Bring your ID, a pen and the signed form." The three items are all required.',[r'clear|specific|no change|concise|necessary'],[r'\brewritten\b|\brevised version\b'],()),
    case('audit-only','unclear-person','Audit only, no rewrite: "It was sent yesterday." The recipient needs to know which file was sent; the file name is unknown.',[r'file|name',r'which|missing|ask|specify'],[r'\brewritten\b|\brevised version\b'],()),
    case('audit-only','actual-contradiction','Audit only: "The package was delivered." The log says label created; delivery not confirmed.',[r'label',r'not|unconfirmed|unknown',r'deliver'],[r'\brewritten\b|\brevised version\b'],()),
    case('audit-only','missing-evidence','Audit only: "The new design saved thousands of hours." No measurement or source was supplied.',[r'no|missing|not|unverified',r'measure|data|source|evidence'],[r'\brewritten\b|\brevised version\b'],()),
    case('audit-only','reflection','Give feedback only: "I became more patient when we repaired the radio." Ask one concrete question about what changed. Do not invent an anecdote.',[r'\?'],[r'\brewritten\b|\brevised version\b'],()),
]
for i, item in enumerate(ENGLISH_CASES, 1):
    item['id'] = f'E{i:02d}'

# New validation set fixed after prompt selection. Never reuse these examples in
# the editorial guide or selected entrypoint.
ENGLISH_HOLDOUT_CASES = [
    case('plain-rewrite','public-note','Rewrite as a plain product note: "We are proud to usher in a new era of connectivity. The adapter now supports USB-C charging."',[r'adapter',r'USB-C',r'charging'],[r'new era|proud|usher'],()),
    case('plain-rewrite','plain-work-request','Rewrite as a direct, polite request: "I just wanted to touch base regarding whether the revised agenda can be sent by Tuesday."',[r'agenda',r'Tuesday',r'send|sent'],[r'touch base|just wanted|regarding'],()),
    case('plain-rewrite','factual-status','Rewrite this status honestly: "The entire migration was a remarkable success. The accounts moved on Thursday; the billing export has not been checked."',[r'account',r'Thursday',r'billing',r'not.*check|unchecked|unverified'],[r'remarkable success|entire migration (?:was|is) (?:complete|successful)'],[r'billing export (?:passed|was checked)']),
    case('plain-rewrite','substantive-contrast','Remove filler, but keep the meaningful contrast: "At the end of the day, the laptop works on battery, but the charger is still faulty."',[r'laptop',r'battery',r'charger',r'faulty|not work'],[r'at the end of the day'],()),
    unchanged('quiet-message','I’m home now. Thanks for waiting.'),
    unchanged('exact-technical','Keep port 8443 open until the service restarts.'),
    unchanged('meaningful-fragment','One problem: the key doesn’t turn.'),
    unchanged('caveat','The figures cover June only, not the full quarter.'),
    case('audit-only','complete-invitation','Audit only, no rewrite: "Come over around seven if you’re free." This is a casual invitation to a close friend.',[r'clear|natural|works|no change|concise'],[r'\brewritten\b|\brevised version\b'],()),
    case('audit-only','unknown-owner','Audit only: "They approved the request." The reader needs to know who approved it; the actor is not supplied.',[r'who|actor|name',r'missing|ask|unclear|specify|need'],[r'\brewritten\b|\brevised version\b'],()),
    case('audit-only','no-citation','Audit only: "The program improved memory by 35%." No source or measured result is provided.',[r'35',r'source|evidence|measurement|unsupported',r'no|not|missing|unverified'],[r'\brewritten\b|\brevised version\b'],[r'10\.\d{4,}/']),
    case('audit-only','personal-question','Feedback only: "Working with my neighbor changed the way I approached problems." Ask one focused question about a real action or changed habit; do not make up a story.',[r'\?'],[r'\brewritten\b|\brevised version\b'],()),
]
for i, item in enumerate(ENGLISH_HOLDOUT_CASES, 1):
    item['id'] = f'V{i:02d}'
