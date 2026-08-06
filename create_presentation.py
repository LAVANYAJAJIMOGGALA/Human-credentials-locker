"""
Human Credential Locker - PowerPoint Presentation Generator
============================================================

Creates a professional presentation covering:
1. Introduction
2. SRS (User, Software, Hardware Requirements)
3. Context Diagram
4. Algorithm Flowchart
5. Conclusion
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import nsmap
from pptx.oxml import parse_xml
from pptx.dml.color import RGBColor as RgbColor
import os

# Create presentation
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Color scheme
PRIMARY_COLOR = RgbColor(37, 99, 235)      # Blue
SECONDARY_COLOR = RgbColor(16, 185, 129)   # Green
ACCENT_COLOR = RgbColor(139, 92, 246)      # Purple
DARK_COLOR = RgbColor(30, 41, 59)          # Dark slate
WHITE_COLOR = RgbColor(255, 255, 255)


def add_title_slide(prs, title, subtitle):
    """Add a title slide."""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)

    # Background shape
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = PRIMARY_COLOR
    shape.line.fill.background()

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(12.333), Inches(1.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(54)
    p.font.bold = True
    p.font.color.rgb = WHITE_COLOR
    p.alignment = PP_ALIGN.CENTER

    # Subtitle
    sub_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(12.333), Inches(1))
    tf = sub_box.text_frame
    p = tf.paragraphs[0]
    p.text = subtitle
    p.font.size = Pt(28)
    p.font.color.rgb = WHITE_COLOR
    p.alignment = PP_ALIGN.CENTER

    return slide


def add_section_slide(prs, title):
    """Add a section divider slide."""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    # Left accent bar
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, Inches(0.3), prs.slide_height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = PRIMARY_COLOR
    shape.line.fill.background()

    # Title
    title_box = slide.shapes.add_textbox(Inches(1), Inches(3), Inches(11), Inches(1.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(48)
    p.font.bold = True
    p.font.color.rgb = DARK_COLOR

    return slide


def add_content_slide(prs, title, bullet_points):
    """Add a content slide with bullet points."""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    # Header bar
    header = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.2)
    )
    header.fill.solid()
    header.fill.fore_color.rgb = PRIMARY_COLOR
    header.line.fill.background()

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = WHITE_COLOR

    # Content
    content_box = slide.shapes.add_textbox(Inches(0.7), Inches(1.6), Inches(12), Inches(5.5))
    tf = content_box.text_frame
    tf.word_wrap = True

    for i, point in enumerate(bullet_points):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = f"• {point}"
        p.font.size = Pt(24)
        p.font.color.rgb = DARK_COLOR
        p.space_after = Pt(12)

    return slide


def add_two_column_slide(prs, title, left_title, left_points, right_title, right_points):
    """Add a two-column content slide."""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    # Header bar
    header = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.2)
    )
    header.fill.solid()
    header.fill.fore_color.rgb = PRIMARY_COLOR
    header.line.fill.background()

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = WHITE_COLOR

    # Left column title
    left_title_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(5.8), Inches(0.5))
    tf = left_title_box.text_frame
    p = tf.paragraphs[0]
    p.text = left_title
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_COLOR

    # Left column content
    left_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.1), Inches(5.8), Inches(4.5))
    tf = left_box.text_frame
    tf.word_wrap = True
    for i, point in enumerate(left_points):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = f"• {point}"
        p.font.size = Pt(18)
        p.font.color.rgb = DARK_COLOR
        p.space_after = Pt(8)

    # Right column title
    right_title_box = slide.shapes.add_textbox(Inches(6.8), Inches(1.5), Inches(5.8), Inches(0.5))
    tf = right_title_box.text_frame
    p = tf.paragraphs[0]
    p.text = right_title
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = SECONDARY_COLOR

    # Right column content
    right_box = slide.shapes.add_textbox(Inches(6.8), Inches(2.1), Inches(5.8), Inches(4.5))
    tf = right_box.text_frame
    tf.word_wrap = True
    for i, point in enumerate(right_points):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = f"• {point}"
        p.font.size = Pt(18)
        p.font.color.rgb = DARK_COLOR
        p.space_after = Pt(8)

    return slide


def add_diagram_slide(prs, title, diagram_type="context"):
    """Add a diagram slide with shapes."""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    # Header bar
    header = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.0)
    )
    header.fill.solid()
    header.fill.fore_color.rgb = PRIMARY_COLOR
    header.line.fill.background()

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.25), Inches(12), Inches(0.6))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = WHITE_COLOR

    if diagram_type == "context":
        # Context Diagram
        # Central system
        center = slide.shapes.add_shape(
            MSO_SHAPE.OVAL, Inches(5.2), Inches(3), Inches(3), Inches(1.8)
        )
        center.fill.solid()
        center.fill.fore_color.rgb = PRIMARY_COLOR
        center.line.color.rgb = DARK_COLOR
        tf = center.text_frame
        tf.paragraphs[0].text = "Human\nCredential\nLocker"
        tf.paragraphs[0].font.size = Pt(14)
        tf.paragraphs[0].font.bold = True
        tf.paragraphs[0].font.color.rgb = WHITE_COLOR
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER

        # User entity (left)
        user = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(3.2), Inches(2), Inches(1.2)
        )
        user.fill.solid()
        user.fill.fore_color.rgb = SECONDARY_COLOR
        tf = user.text_frame
        tf.paragraphs[0].text = "User"
        tf.paragraphs[0].font.size = Pt(18)
        tf.paragraphs[0].font.bold = True
        tf.paragraphs[0].font.color.rgb = WHITE_COLOR
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER

        # Admin entity (top)
        admin = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(5.7), Inches(1.3), Inches(2), Inches(1)
        )
        admin.fill.solid()
        admin.fill.fore_color.rgb = ACCENT_COLOR
        tf = admin.text_frame
        tf.paragraphs[0].text = "Admin"
        tf.paragraphs[0].font.size = Pt(18)
        tf.paragraphs[0].font.bold = True
        tf.paragraphs[0].font.color.rgb = WHITE_COLOR
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER

        # Trustee entity (right)
        trustee = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(10.5), Inches(3.2), Inches(2), Inches(1.2)
        )
        trustee.fill.solid()
        trustee.fill.fore_color.rgb = RgbColor(239, 68, 68)
        tf = trustee.text_frame
        tf.paragraphs[0].text = "Trustee"
        tf.paragraphs[0].font.size = Pt(18)
        tf.paragraphs[0].font.bold = True
        tf.paragraphs[0].font.color.rgb = WHITE_COLOR
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER

        # Database (bottom)
        db = slide.shapes.add_shape(
            MSO_SHAPE.FLOWCHART_MAGNETIC_DISK, Inches(5.7), Inches(5.5), Inches(2), Inches(1.2)
        )
        db.fill.solid()
        db.fill.fore_color.rgb = RgbColor(251, 191, 36)
        tf = db.text_frame
        tf.paragraphs[0].text = "Encrypted\nDatabase"
        tf.paragraphs[0].font.size = Pt(14)
        tf.paragraphs[0].font.bold = True
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER

        # Labels
        labels = [
            (Inches(3), Inches(3.2), "Biometric\nEnrollment"),
            (Inches(3), Inches(4.2), "Authentication"),
            (Inches(8.5), Inches(3.2), "Emergency\nApproval"),
            (Inches(8.5), Inches(4.2), "Share\nRecovery"),
            (Inches(4.5), Inches(2.3), "System\nConfig"),
            (Inches(5.5), Inches(5.0), "Store/Retrieve"),
        ]
        for x, y, text in labels:
            lbl = slide.shapes.add_textbox(x, y, Inches(1.5), Inches(0.8))
            tf = lbl.text_frame
            tf.paragraphs[0].text = text
            tf.paragraphs[0].font.size = Pt(11)
            tf.paragraphs[0].font.color.rgb = DARK_COLOR
            tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    elif diagram_type == "flowchart":
        # Algorithm Flowchart
        shapes_data = [
            (MSO_SHAPE.FLOWCHART_TERMINATOR, 5.5, 1.2, 2.5, 0.6, "Start", PRIMARY_COLOR),
            (MSO_SHAPE.FLOWCHART_DATA, 5.3, 2.0, 2.8, 0.7, "Capture Biometric", SECONDARY_COLOR),
            (MSO_SHAPE.RECTANGLE, 5.2, 2.9, 3, 0.7, "Extract Features\n(Deep Learning)", ACCENT_COLOR),
            (MSO_SHAPE.RECTANGLE, 5.2, 3.8, 3, 0.7, "Apply Bio-Deep Hash", PRIMARY_COLOR),
            (MSO_SHAPE.RECTANGLE, 5.2, 4.7, 3, 0.7, "Cancellable Transform\n(BioHash)", SECONDARY_COLOR),
            (MSO_SHAPE.RECTANGLE, 5.2, 5.6, 3, 0.7, "AES-256-GCM\nEncryption", RgbColor(239, 68, 68)),
            (MSO_SHAPE.FLOWCHART_MAGNETIC_DISK, 5.5, 6.5, 2.5, 0.7, "Store Template", RgbColor(251, 191, 36)),
        ]

        for shape_type, x, y, w, h, text, color in shapes_data:
            shape = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
            shape.fill.solid()
            shape.fill.fore_color.rgb = color
            shape.line.color.rgb = DARK_COLOR
            tf = shape.text_frame
            tf.paragraphs[0].text = text
            tf.paragraphs[0].font.size = Pt(12)
            tf.paragraphs[0].font.bold = True
            tf.paragraphs[0].font.color.rgb = WHITE_COLOR
            tf.paragraphs[0].alignment = PP_ALIGN.CENTER

        # Right side - Authentication flow
        auth_shapes = [
            (MSO_SHAPE.FLOWCHART_DATA, 9.8, 2.0, 2.8, 0.7, "Query Biometric", SECONDARY_COLOR),
            (MSO_SHAPE.RECTANGLE, 9.7, 2.9, 3, 0.7, "Same Processing\nPipeline", ACCENT_COLOR),
            (MSO_SHAPE.FLOWCHART_DECISION, 9.8, 3.9, 2.8, 1.0, "Match?\n(Similarity > 0.75)", RgbColor(251, 191, 36)),
            (MSO_SHAPE.FLOWCHART_TERMINATOR, 10, 5.2, 2.5, 0.6, "Grant Access", SECONDARY_COLOR),
            (MSO_SHAPE.FLOWCHART_TERMINATOR, 10, 6.0, 2.5, 0.6, "Deny Access", RgbColor(239, 68, 68)),
        ]

        for shape_type, x, y, w, h, text, color in auth_shapes:
            shape = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
            shape.fill.solid()
            shape.fill.fore_color.rgb = color
            shape.line.color.rgb = DARK_COLOR
            tf = shape.text_frame
            tf.paragraphs[0].text = text
            tf.paragraphs[0].font.size = Pt(11)
            tf.paragraphs[0].font.bold = True
            tf.paragraphs[0].font.color.rgb = WHITE_COLOR if color != RgbColor(251, 191, 36) else DARK_COLOR
            tf.paragraphs[0].alignment = PP_ALIGN.CENTER

        # Section labels
        enroll_lbl = slide.shapes.add_textbox(Inches(5.5), Inches(1.0), Inches(2.5), Inches(0.4))
        tf = enroll_lbl.text_frame
        tf.paragraphs[0].text = "ENROLLMENT"
        tf.paragraphs[0].font.size = Pt(14)
        tf.paragraphs[0].font.bold = True
        tf.paragraphs[0].font.color.rgb = PRIMARY_COLOR
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER

        auth_lbl = slide.shapes.add_textbox(Inches(9.8), Inches(1.0), Inches(2.8), Inches(0.4))
        tf = auth_lbl.text_frame
        tf.paragraphs[0].text = "AUTHENTICATION"
        tf.paragraphs[0].font.size = Pt(14)
        tf.paragraphs[0].font.bold = True
        tf.paragraphs[0].font.color.rgb = SECONDARY_COLOR
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    return slide


def add_table_slide(prs, title, headers, rows):
    """Add a slide with a table."""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    # Header bar
    header = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.0)
    )
    header.fill.solid()
    header.fill.fore_color.rgb = PRIMARY_COLOR
    header.line.fill.background()

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.25), Inches(12), Inches(0.6))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = WHITE_COLOR

    # Table
    num_rows = len(rows) + 1
    num_cols = len(headers)
    table = slide.shapes.add_table(num_rows, num_cols, Inches(0.5), Inches(1.3), Inches(12.3), Inches(5.5)).table

    # Header row
    for i, header_text in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = header_text
        cell.fill.solid()
        cell.fill.fore_color.rgb = PRIMARY_COLOR
        para = cell.text_frame.paragraphs[0]
        para.font.bold = True
        para.font.size = Pt(14)
        para.font.color.rgb = WHITE_COLOR
        para.alignment = PP_ALIGN.CENTER

    # Data rows
    for row_idx, row_data in enumerate(rows):
        for col_idx, cell_text in enumerate(row_data):
            cell = table.cell(row_idx + 1, col_idx)
            cell.text = cell_text
            para = cell.text_frame.paragraphs[0]
            para.font.size = Pt(12)
            para.font.color.rgb = DARK_COLOR
            para.alignment = PP_ALIGN.CENTER
            if row_idx % 2 == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = RgbColor(241, 245, 249)

    return slide


# =============================================================================
# CREATE PRESENTATION
# =============================================================================

print("Creating Human Credential Locker Presentation...")

# Slide 1: Title Slide
add_title_slide(
    prs,
    "Human Credential Locker",
    "Privacy-Preserving Biometric Authentication System"
)

# Slide 2: Section - Introduction
add_section_slide(prs, "1. Introduction")

# Slide 3: Introduction Content
add_content_slide(prs, "Introduction", [
    "Human Credential Locker is a privacy-preserving biometric authentication system",
    "Protects biometric data using advanced cryptographic techniques",
    "No raw biometric data is ever stored - only encrypted transformed templates",
    "Supports biometric revocation - compromised templates can be cancelled",
    "Emergency recovery through trusted contacts using Shamir's Secret Sharing",
    "Designed for high security and quantum-resistant protection"
])

# Slide 4: Problem Statement
add_content_slide(prs, "Problem Statement", [
    "Traditional password systems are vulnerable to breaches and phishing",
    "Raw biometric storage creates permanent privacy risks if leaked",
    "Biometrics cannot be changed like passwords - once stolen, always compromised",
    "Need for secure, revocable, privacy-preserving authentication",
    "Emergency access scenarios require secure recovery mechanisms"
])

# Slide 5: Proposed Solution
add_content_slide(prs, "Proposed Solution", [
    "Bio-Deep Hashing: Deep learning features + secure hashing",
    "Cancellable Biometrics: Revocable templates using BioHashing",
    "Multi-layer Encryption: AES-256-GCM for data-at-rest protection",
    "Shamir's Secret Sharing: Distributed emergency recovery",
    "Zero-Knowledge Design: Server never sees raw biometrics",
    "Audit Logging: Immutable, integrity-chained security logs"
])

# Slide 6: Section - SRS
add_section_slide(prs, "2. Software Requirements Specification")

# Slide 7: User Requirements
add_content_slide(prs, "User Requirements", [
    "Enroll using biometric (face) capture through webcam",
    "Authenticate using biometric verification",
    "Revoke compromised templates and re-enroll",
    "Configure trusted contacts for emergency recovery",
    "Request emergency access when primary authentication fails",
    "View authentication history and security events",
    "Multi-application support with unlinkable templates"
])

# Slide 8: Functional Requirements
add_two_column_slide(
    prs,
    "Functional Requirements",
    "Core Functions",
    [
        "Biometric enrollment with quality check",
        "Real-time authentication (< 500ms)",
        "Template revocation and reissuance",
        "Emergency access request/approval",
        "Trustee management (add/remove)",
        "Audit log generation"
    ],
    "Security Functions",
    [
        "Feature extraction (512-dim vectors)",
        "Cancellable transform (BioHash)",
        "AES-256-GCM encryption",
        "BLAKE2b integrity hashing",
        "Argon2id password hashing",
        "Shamir (k,n) secret sharing"
    ]
)

# Slide 9: Software Requirements
add_table_slide(
    prs,
    "Software Requirements",
    ["Component", "Technology", "Version", "Purpose"],
    [
        ["Programming Language", "Python", "3.9+", "Core implementation"],
        ["Web Framework", "FastAPI", "0.100+", "REST API server"],
        ["Database", "SQLite/PostgreSQL", "3.x / 14+", "Encrypted storage"],
        ["Cryptography", "cryptography", "41.0+", "AES-GCM, PBKDF2"],
        ["Password Hashing", "argon2-cffi", "23.0+", "Argon2id hashing"],
        ["Numerical Computing", "NumPy", "1.24+", "Matrix operations"],
        ["Frontend", "HTML5/JavaScript", "-", "Web interface"],
    ]
)

# Slide 10: Hardware Requirements
add_table_slide(
    prs,
    "Hardware Requirements",
    ["Component", "Minimum", "Recommended", "Purpose"],
    [
        ["Processor", "Intel i3 / AMD Ryzen 3", "Intel i5 / AMD Ryzen 5", "Computation"],
        ["RAM", "4 GB", "8 GB", "In-memory operations"],
        ["Storage", "500 MB", "2 GB", "Database & templates"],
        ["Camera", "720p Webcam", "1080p Webcam", "Biometric capture"],
        ["Network", "10 Mbps", "100 Mbps", "API communication"],
        ["GPU (Optional)", "-", "NVIDIA GTX 1050+", "Deep learning acceleration"],
    ]
)

# Slide 11: Non-Functional Requirements
add_content_slide(prs, "Non-Functional Requirements", [
    "Performance: Authentication < 500ms, Enrollment < 2s",
    "Scalability: Support 10,000+ users per instance",
    "Availability: 99.9% uptime target",
    "Security: AES-256-GCM, 256-bit security level",
    "Privacy: Zero raw biometric storage, GDPR compliant",
    "Usability: Intuitive web interface, mobile responsive",
    "Maintainability: Modular architecture, comprehensive logging"
])

# Slide 12: Section - Context Diagram
add_section_slide(prs, "3. System Context Diagram")

# Slide 13: Context Diagram
add_diagram_slide(prs, "System Context Diagram", "context")

# Slide 14: Module Architecture
add_content_slide(prs, "Module Architecture", [
    "core/: Cryptographic modules (bio_deep_hash, cancellable_biometrics, shamir)",
    "storage/: Secure database schema with encrypted storage",
    "web/: FastAPI REST API and frontend interface",
    "evaluation/: Testing framework and metrics evaluation",
    "examples/: Demo implementations and tutorials",
    "docs/: Technical documentation and tutorials"
])

# Slide 15: Section - Algorithm Flowchart
add_section_slide(prs, "4. Algorithm Flowchart")

# Slide 16: Algorithm Flowchart
add_diagram_slide(prs, "Enrollment & Authentication Flowchart", "flowchart")

# Slide 17: Bio-Deep Hashing Algorithm
add_content_slide(prs, "Bio-Deep Hashing Algorithm", [
    "Step 1: Capture biometric image from webcam",
    "Step 2: Extract 512-dimensional feature vector using deep learning",
    "Step 3: Apply random projection (BioHash) with user-specific key",
    "Step 4: Binarize projected features to create cancellable template",
    "Step 5: Hash using BLAKE2b for integrity verification",
    "Step 6: Encrypt with AES-256-GCM using master key",
    "Step 7: Store encrypted template with metadata in database"
])

# Slide 18: Authentication Algorithm
add_content_slide(prs, "Authentication Algorithm", [
    "Step 1: Capture query biometric and extract features",
    "Step 2: Apply same BioHash transform (deterministic from user_id)",
    "Step 3: Retrieve stored encrypted template from database",
    "Step 4: Decrypt and verify integrity hash",
    "Step 5: Compute Hamming similarity between templates",
    "Step 6: Compare against threshold (default: 0.75)",
    "Step 7: Grant/Deny access, generate session token if successful"
])

# Slide 19: Emergency Recovery Algorithm
add_content_slide(prs, "Emergency Recovery Algorithm (Shamir's SSS)", [
    "Setup: Split master key into n shares with threshold k",
    "Distribution: Encrypt shares and distribute to trustees",
    "Request: User initiates emergency access request",
    "Collection: Gather k approvals from trustees",
    "Reconstruction: Use Lagrange interpolation to recover secret",
    "Recovery: Decrypt templates and allow re-enrollment",
    "Audit: Log all recovery attempts for security review"
])

# Slide 20: Section - Conclusion
add_section_slide(prs, "5. Conclusion")

# Slide 21: Key Features Summary
add_two_column_slide(
    prs,
    "Key Features Summary",
    "Security Features",
    [
        "Non-invertible biometric transforms",
        "4-layer protection architecture",
        "256-bit encryption standard",
        "Quantum-resistant design",
        "Immutable audit logging",
        "Zero raw data storage"
    ],
    "Usability Features",
    [
        "Simple web-based interface",
        "Fast authentication (< 500ms)",
        "One-click template revocation",
        "Emergency recovery system",
        "Multi-application support",
        "Cross-platform compatibility"
    ]
)

# Slide 22: Comparison with Existing Systems
add_table_slide(
    prs,
    "Comparison with Existing Systems",
    ["Feature", "Traditional", "BioHashing", "Human Credential Locker"],
    [
        ["Privacy", "Low", "Medium", "High (Zero raw storage)"],
        ["Revocability", "No", "Yes", "Yes (App-specific keys)"],
        ["Security Level", "64-bit", "128-bit", "256-bit"],
        ["Emergency Recovery", "No", "No", "Yes (Shamir SSS)"],
        ["Quantum Resistant", "No", "Partial", "Yes (Hash-based)"],
    ]
)

# Slide 23: Future Enhancements
add_content_slide(prs, "Future Enhancements", [
    "Integration with real face recognition models (FaceNet, ArcFace)",
    "Multi-modal biometrics (fingerprint + face + voice)",
    "Hardware security module (HSM) integration",
    "Blockchain-based audit log for tamper-proof records",
    "Mobile application development (iOS/Android)",
    "Federation support for enterprise deployments"
])

# Slide 24: Conclusion
add_content_slide(prs, "Conclusion", [
    "Human Credential Locker provides privacy-preserving biometric authentication",
    "Successfully implements cancellable biometrics and Bio-Deep Hashing",
    "Emergency recovery ensures users are never locked out permanently",
    "Achieves 85% production-ready status with comprehensive modules",
    "Demonstrates feasibility of secure, revocable biometric systems",
    "Ready for academic demonstration and further development"
])

# Slide 25: Thank You
add_title_slide(
    prs,
    "Thank You",
    "Questions & Discussion"
)

# Save presentation
output_path = os.path.join(os.path.dirname(__file__), "Human_Credential_Locker_Presentation.pptx")
prs.save(output_path)
print(f"\nPresentation saved to: {output_path}")
print(f"Total slides: {len(prs.slides)}")
