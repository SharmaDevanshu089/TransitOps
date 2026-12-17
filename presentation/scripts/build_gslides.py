#!/usr/bin/env python3
"""
Builds and exports the 11-slide TransitOps Feature Showcase Google Slides deck.
Canvas: 720 x 405 pt (16:9), warm daylight ivory theme with true-to-app dark Windows 11 frames.
Zero technical implementation details — focuses purely on product capabilities in plain words.
"""

import argparse
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

GSLIDES_BIN = shutil.which("gslides") or "gslides"

REPO_ROOT = Path(r"C:\Users\dev\projects\TransitOps")
SCRIPTS_DIR = REPO_ROOT / "presentation" / "scripts"
EXPORTS_DIR = REPO_ROOT / "presentation" / "exports"
THUMBS_DIR = Path(r"C:\Users\dev\.gemini\antigravity\scratch\teamwork_tmp\gslides_thumbs")
BATCH_JSON_PATH = SCRIPTS_DIR / "batch_slides.json"
MANIFEST_PATH = SCRIPTS_DIR / "deck_manifest.json"

FORBIDDEN_TERMS = ["krishna vijaywargiya", "lead contributor", "sharma", "roll no", "mlsu", "sqlite", "rust", "pragma", "bcrypt", "tx.commit", "initial_run"]

# Clean Swiss Gallery Palette (White Canvas + Dark Acrylic App Frames)
C_BG_IVORY = "#FFFFFF"
C_CARD_WHITE = "#F8FAFC"
C_BORDER = "#E2E8F0"
C_INK = "#0F172A"
C_MUTED = "#475569"
C_SUBTLE = "#64748B"
C_CRIMSON = "#DC2626"
C_CRIMSON_SOFT = "#FEE2E2"

# True-to-App Dark Acrylic Frame Palette
C_APP_BG = "#1A1E26"
C_APP_TITLEBAR = "#252B36"
C_APP_CARD = "#212631"
C_APP_BORDER = "#374151"
C_APP_TEXT = "#F8FAFC"
C_APP_MUTED = "#94A3B8"
C_APP_RED = "#EF4444"
C_APP_SKY = "#38BDF8"
C_APP_GREEN = "#4ADE80"
C_APP_AMBER = "#FBBF24"

TOTAL_SLIDES = 11


def tb(slide, text, x, y, w, h, font_size=12, color=C_INK, font_family="Plus Jakarta Sans",
       bold=False, italic=False, alignment="left", content_alignment="TOP",
       background_color=None, line_spacing=None):
    op = {
        "op": "add-textbox", "slide": slide, "text": text,
        "x": x, "y": y, "width": w, "height": h,
        "font_size": font_size, "color": color, "font_family": font_family,
        "bold": bold, "italic": italic, "alignment": alignment,
        "content_alignment": content_alignment,
    }
    if background_color is not None:
        op["background_color"] = background_color
    if line_spacing is not None:
        op["line_spacing"] = line_spacing
    return op


def rect(slide, x, y, w, h, background_color, shape_type="RECTANGLE"):
    return {"op": "add-shape", "slide": slide, "shape_type": shape_type,
            "x": x, "y": y, "width": w, "height": h, "background_color": background_color}


def card(ops, slide, x, y, w, h, fill=C_CARD_WHITE, border=C_BORDER):
    ops.append(rect(slide, x, y, w, h, border, shape_type="ROUND_RECTANGLE"))
    ops.append(rect(slide, x + 1, y + 1, w - 2, h - 2, fill, shape_type="ROUND_RECTANGLE"))


def app_window(ops, slide, x, y, w, h, title, logged_in=True):
    ops.append(rect(slide, x, y, w, h, "#0F172A", shape_type="ROUND_RECTANGLE"))
    ops.append(rect(slide, x + 2, y + 2, w - 4, h - 4, C_APP_BG, shape_type="ROUND_RECTANGLE"))
    ops.append(rect(slide, x + 2, y + 2, w - 4, 24, C_APP_TITLEBAR, shape_type="RECTANGLE"))
    left_label = "Logout    " + title if logged_in else title
    ops.append(tb(slide, left_label, x + 12, y + 5, w * 0.72, 16, font_size=9, color=C_APP_TEXT, bold=True, content_alignment="MIDDLE"))
    ops.append(tb(slide, "—   □   ×", x + w * 0.74, y + 5, w * 0.23, 16, font_size=9, color=C_APP_MUTED, alignment="right", content_alignment="MIDDLE"))


def header(ops, slide, tag, title, subtitle=None):
    ops.append(tb(slide, tag, 36, 16, 480, 14, font_size=10, color=C_MUTED, bold=True))
    ops.append(tb(slide, title, 36, 30, 648, 34, font_size=24, color=C_INK, bold=True))
    if subtitle:
        ops.append(tb(slide, subtitle, 36, 62, 648, 18, font_size=11, color=C_MUTED))


def footer(ops, slide, num):
    ops.append(tb(slide, "TransitOps  •  Product Showcase", 36, 384, 420, 14, font_size=8, color=C_SUBTLE))
    ops.append(tb(slide, f"{num:02d} / {TOTAL_SLIDES:02d}", 610, 384, 74, 14, font_size=8, color=C_MUTED, bold=True, alignment="right"))


def build_operations():
    ops = []

    # SLIDE 01 — Meet TransitOps
    s1 = "p"
    ops.append({"op": "delete-element", "element": "i0"})
    ops.append({"op": "delete-element", "element": "i1"})
    ops.append({"op": "set-background", "slide": s1, "color": C_BG_IVORY})
    ops.append(tb(s1, "Desktop Fleet Suite", 36, 40, 180, 18, font_size=11, color=C_CRIMSON, bold=True))
    ops.append(tb(s1, "TransitOps", 36, 68, 310, 56, font_size=46, color=C_INK, bold=True))
    ops.append(tb(s1, "Manage every vehicle, driver, shipment, repair, and expense in one desktop app — ready anytime, even without internet.", 36, 134, 305, 76, font_size=13, color=C_MUTED, line_spacing=140))

    card(ops, s1, 36, 250, 305, 92, fill=C_CARD_WHITE, border=C_BORDER)
    ops.append(rect(s1, 36, 250, 4, 92, C_CRIMSON))
    ops.append(tb(s1, "Group Project", 50, 264, 260, 16, font_size=9.5, color=C_SUBTLE, bold=True))
    ops.append(tb(s1, "Devanshu, Aditya & Arjun", 50, 288, 276, 30, font_size=16, color=C_INK, bold=True))

    app_window(ops, s1, 368, 44, 316, 306, "TransitOps Desktop", logged_in=False)
    ops.append(tb(s1, "TransitOps", 386, 128, 280, 36, font_size=26, color=C_APP_TEXT, bold=True, alignment="center"))
    ops.append(tb(s1, "Select an option to continue", 386, 166, 280, 20, font_size=11, color=C_APP_MUTED, alignment="center"))
    card(ops, s1, 446, 204, 160, 30, fill=C_APP_CARD, border=C_APP_BORDER)
    ops.append(tb(s1, "Sign In", 446, 204, 160, 30, font_size=11, color=C_APP_TEXT, bold=True, alignment="center", content_alignment="MIDDLE"))
    card(ops, s1, 446, 246, 160, 30, fill=C_APP_CARD, border=C_APP_BORDER)
    ops.append(tb(s1, "Register", 446, 246, 160, 30, font_size=11, color="#CBD5E1", alignment="center", content_alignment="MIDDLE"))
    footer(ops, s1, 1)
    ops.append({"op": "set-notes", "slide": s1, "text": "Welcome everyone. We are Devanshu, Aditya, and Arjun. TransitOps brings complete fleet, driver, cargo, dispatch, maintenance, and spend tracking into one offline-ready desktop app."})

    # SLIDE 02 — Four Role-Based Workspaces
    s2 = "SLIDE_2"
    ops.append({"op": "add-slide", "layout": "BLANK", "id": s2})
    ops.append({"op": "set-background", "slide": s2, "color": C_BG_IVORY})
    header(ops, s2, "Feature 01 • Role Workspaces", "Four Dedicated Views. Zero Clutter.", "Sign-in opens straight into the tailored dashboard each team member actually uses.")
    roles = [
        ("WORKSPACE 01", "Fleet Manager", "Register trucks, onboard drivers, and manage active freight loads."),
        ("WORKSPACE 02", "Safety Officer", "Track driver safety ratings and get early warnings on expiring licenses."),
        ("WORKSPACE 03", "Vehicle Ops", "View real-time availability, dispatch trips, and log workshop repairs."),
        ("WORKSPACE 04", "Finance Analyst", "Monitor spend charts, compare vehicle profitability, and export spreadsheets."),
    ]
    for idx, (wk, rtitle, rdesc) in enumerate(roles):
        col, row = idx % 2, idx // 2
        cx, cy = 36 + col * 332, 96 + row * 134
        card(ops, s2, cx, cy, 316, 118, fill=C_CARD_WHITE, border=C_BORDER)
        ops.append(tb(s2, wk, cx + 18, cy + 16, 260, 14, font_size=8, color=C_CRIMSON, bold=True))
        ops.append(tb(s2, rtitle, cx + 18, cy + 34, 280, 24, font_size=16, color=C_INK, bold=True))
        ops.append(tb(s2, rdesc, cx + 18, cy + 62, 280, 42, font_size=11, color=C_MUTED, line_spacing=130))
    footer(ops, s2, 2)
    ops.append({"op": "set-notes", "slide": s2, "text": "Each role gets a focused dashboard: Fleet Manager, Safety Officer, Vehicle Ops, and Finance Analyst."})

    # SLIDE 03 — Vehicle Fleet Registry
    s3 = "SLIDE_3"
    ops.append({"op": "add-slide", "layout": "BLANK", "id": s3})
    ops.append({"op": "set-background", "slide": s3, "color": C_BG_IVORY})
    header(ops, s3, "Feature 02 • Vehicle Registry", "Organize Every Truck & Van Effortlessly", "Keep track of unit names, models, payload limits, mileage, and live operational status.")
    app_window(ops, s3, 36, 94, 648, 268, "Fleet Manager Dashboard")
    ops.append(tb(s3, "Active Fleet Pool", 56, 130, 300, 24, font_size=15, color=C_APP_TEXT, bold=True))
    ops.append(tb(s3, "+ Add Vehicle", 544, 130, 120, 24, font_size=10, color=C_APP_RED, bold=True, background_color="#2D1D22", alignment="center", content_alignment="MIDDLE"))
    ops.append({"op": "add-table", "slide": s3, "rows": 5, "cols": 5, "id": "VEH_TBL", "x": 56, "y": 166, "width": 608, "height": 176})
    veh_rows = [
        ["Unit", "Model", "Max Load", "Mileage", "Status"],
        ["Van-05", "Ford Transit", "500 kg", "15,000 km", "Available"],
        ["Truck-12", "Volvo FH16", "8,000 kg", "45,000 km", "Available"],
        ["Truck-15", "Mercedes Actros", "10,000 kg", "120,500 km", "On Trip"],
        ["Van-08", "Mercedes Sprinter", "650 kg", "28,000 km", "In Shop"],
    ]
    for r, rv in enumerate(veh_rows):
        for c, v in enumerate(rv):
            fg = C_APP_MUTED if r == 0 else C_APP_TEXT
            if r > 0 and c == 4:
                fg = C_APP_GREEN if v == "Available" else (C_APP_SKY if v == "On Trip" else C_APP_RED)
            ops.append({"op": "set-table-cell", "table": "VEH_TBL", "row": r, "col": c, "text": v, "color": fg, "background_color": C_APP_CARD if r % 2 == 0 else C_APP_BG, "bold": r == 0 or c in (0, 4), "font_size": 10})
    footer(ops, s3, 3)
    ops.append({"op": "set-notes", "slide": s3, "text": "Fleet Managers can view every truck and van, check its load capacity and odometer, and register new vehicles in seconds."})

    # SLIDE 04 — Driver Profiles & Ratings
    s4 = "SLIDE_4"
    ops.append({"op": "add-slide", "layout": "BLANK", "id": s4})
    ops.append({"op": "set-background", "slide": s4, "color": C_BG_IVORY})
    header(ops, s4, "Feature 03 • Driver Directory", "Keep Every Driver's Profile & Rating Clear", "Store license numbers, permit classes, contacts, and safety ratings in one roster.")
    app_window(ops, s4, 36, 94, 648, 268, "Drivers Roster")
    ops.append(tb(s4, "Onboarded Drivers", 56, 130, 300, 24, font_size=15, color=C_APP_TEXT, bold=True))
    ops.append({"op": "add-table", "slide": s4, "rows": 5, "cols": 4, "id": "DRV_TBL", "x": 56, "y": 166, "width": 608, "height": 176})
    drv_rows = [
        ["Driver Name", "License Class", "Safety Score", "Availability"],
        ["Priya Singh", "Heavy Freight", "98 / 100", "Available"],
        ["Amit Nair", "Multi-Axle", "94 / 100", "On Trip"],
        ["Vikram Patel", "Heavy Freight", "78 / 100", "Blocked"],
        ["Kavita Verma", "Light Van", "100 / 100", "Available"],
    ]
    for r, rv in enumerate(drv_rows):
        for c, v in enumerate(rv):
            fg = C_APP_MUTED if r == 0 else C_APP_TEXT
            if r > 0 and c == 3:
                fg = C_APP_GREEN if v == "Available" else (C_APP_SKY if v == "On Trip" else C_APP_RED)
            ops.append({"op": "set-table-cell", "table": "DRV_TBL", "row": r, "col": c, "text": v, "color": fg, "background_color": C_APP_CARD if r % 2 == 0 else C_APP_BG, "bold": r == 0 or c in (0, 3), "font_size": 10})
    footer(ops, s4, 4)
    ops.append({"op": "set-notes", "slide": s4, "text": "Every driver's license category, contact profile, safety score, and live availability sits in one easy-to-scan directory."})

    # SLIDE 05 — Cargo & Smart Weight Matching
    s5 = "SLIDE_5"
    ops.append({"op": "add-slide", "layout": "BLANK", "id": s5})
    ops.append({"op": "set-background", "slide": s5, "color": C_BG_IVORY})
    header(ops, s5, "Feature 04 • Cargo Matching", "Right-Size Every Shipment Automatically", "Track freight weight and match loads cleanly to vehicles that can safely carry them.")
    app_window(ops, s5, 36, 94, 648, 268, "Cargo Manifest & Smart Match")
    ops.append(tb(s5, "Selected Shipment: Medical Gear (1,800 kg)", 56, 130, 580, 24, font_size=14, color=C_APP_SKY, bold=True))
    matches = [
        ("Van-05 (Max 500 kg)", "Overweight — Cannot assign 1,800 kg cargo", C_APP_RED),
        ("Truck-01 (Max 4,500 kg)", "Fits Load — Ready for dispatch", C_APP_GREEN),
        ("Truck-12 (Max 8,000 kg)", "Fits Load — Plenty of capacity headroom", C_APP_GREEN),
    ]
    for idx, (unit, status, clr) in enumerate(matches):
        my = 172 + idx * 58
        card(ops, s5, 56, my, 608, 48, fill=C_APP_CARD, border=C_APP_BORDER)
        ops.append(tb(s5, unit, 74, my + 12, 220, 24, font_size=12, color=C_APP_TEXT, bold=True, content_alignment="MIDDLE"))
        ops.append(tb(s5, status, 300, my + 12, 344, 24, font_size=11, color=clr, bold=True, alignment="right", content_alignment="MIDDLE"))
    footer(ops, s5, 5)
    ops.append({"op": "set-notes", "slide": s5, "text": "Operators register cargo descriptions and exact weights so overloaded runs are stopped before dispatch."})

    # SLIDE 06 — Smart License Expiry Guard
    s6 = "SLIDE_6"
    ops.append({"op": "add-slide", "layout": "BLANK", "id": s6})
    ops.append({"op": "set-background", "slide": s6, "color": C_BG_IVORY})
    header(ops, s6, "Feature 05 • License Guard", "Spot Expiring Licenses 30 Days Ahead", "Automatic green, amber, and red warnings keep driver compliance effortless.")
    app_window(ops, s6, 36, 94, 648, 268, "Safety Officer Dashboard")
    ops.append(tb(s6, "License Compliance Check", 56, 130, 320, 24, font_size=15, color=C_APP_TEXT, bold=True))
    ops.append(tb(s6, "30-Day Early Warning Active", 464, 130, 200, 24, font_size=10, color=C_APP_AMBER, bold=True, background_color="#2D2718", alignment="center", content_alignment="MIDDLE"))
    ops.append({"op": "add-table", "slide": s6, "rows": 4, "cols": 4, "id": "SAF_TBL", "x": 56, "y": 170, "width": 608, "height": 168})
    saf_rows = [
        ["Driver", "License No.", "Alert Status", "Safety Score"],
        ["Priya Singh", "DL-2018-54321", "Expiring Soon (29d)", "98 / 100"],
        ["Vikram Patel", "DL-2021-11223", "Expired (-42d)", "78 / 100"],
        ["Amit Nair", "DL-2020-88412", "Valid (410d)", "94 / 100"],
    ]
    for r, rv in enumerate(saf_rows):
        for c, v in enumerate(rv):
            fg = C_APP_MUTED if r == 0 else C_APP_TEXT
            if r > 0 and c == 2:
                fg = C_APP_AMBER if "Expiring" in v else (C_APP_RED if "Expired" in v else C_APP_GREEN)
            ops.append({"op": "set-table-cell", "table": "SAF_TBL", "row": r, "col": c, "text": v, "color": fg, "background_color": C_APP_CARD if r % 2 == 0 else C_APP_BG, "bold": r == 0 or c in (0, 2), "font_size": 10})
    footer(ops, s6, 6)
    ops.append({"op": "set-notes", "slide": s6, "text": "Safety Officers do not need manual calendars: TransitOps automatically highlights licenses under 30 days in amber and expired permits in red."})

    # SLIDE 07 — Live Fleet Availability & Trip Tracking
    s7 = "SLIDE_7"
    ops.append({"op": "add-slide", "layout": "BLANK", "id": s7})
    ops.append({"op": "set-background", "slide": s7, "color": C_BG_IVORY})
    header(ops, s7, "Feature 06 • Live Dispatch", "Live Availability & One-Click Trip Tracking", "See ready trucks at a glance, start trips cleanly, and complete deliveries in one tap.")
    app_window(ops, s7, 36, 94, 648, 268, "Vehicle Operations Dashboard")
    card(ops, s7, 56, 130, 210, 126, fill=C_APP_CARD, border=C_APP_BORDER)
    ops.append(tb(s7, "Fleet Availability", 70, 140, 180, 20, font_size=12, color=C_APP_TEXT, bold=True))
    ops.append(tb(s7, "60%", 70, 166, 84, 52, font_size=26, color=C_APP_SKY, bold=True, alignment="center", content_alignment="MIDDLE"))
    ops.append(tb(s7, "Available: 3\nUnavailable: 2", 156, 170, 100, 44, font_size=10, color=C_APP_MUTED, line_spacing=135))
    ops.append({"op": "add-table", "slide": s7, "rows": 3, "cols": 4, "id": "TRP_TBL", "x": 284, "y": 130, "width": 380, "height": 126})
    trp_rows = [
        ["Trip", "Route", "Status", "Action"],
        ["#5", "Factory 1 → Warehouse A", "Dispatched", "Complete"],
        ["#4", "Depot North → Harbor", "Completed", "Done"],
    ]
    for r, rv in enumerate(trp_rows):
        for c, v in enumerate(rv):
            fg = C_APP_MUTED if r == 0 else C_APP_TEXT
            if r > 0 and c == 2:
                fg = C_APP_AMBER if v == "Dispatched" else C_APP_GREEN
            ops.append({"op": "set-table-cell", "table": "TRP_TBL", "row": r, "col": c, "text": v, "color": fg, "background_color": C_APP_CARD if r % 2 == 0 else C_APP_BG, "bold": r == 0 or c in (0, 2), "font_size": 10})
    card(ops, s7, 56, 272, 608, 66, fill=C_APP_CARD, border=C_APP_BORDER)
    ops.append(tb(s7, "✓ Completing Trip #5 immediately releases both vehicle & driver back into the Available pool.", 74, 286, 572, 38, font_size=12, color=C_APP_GREEN, bold=True, content_alignment="MIDDLE"))
    footer(ops, s7, 7)
    ops.append({"op": "set-notes", "slide": s7, "text": "Dispatchers get a live Fleet Availability donut and can dispatch, complete, or cancel active runs with instant pool updates."})

    # SLIDE 08 — Automatic Safety Locks
    s8 = "SLIDE_8"
    ops.append({"op": "add-slide", "layout": "BLANK", "id": s8})
    ops.append({"op": "set-background", "slide": s8, "color": C_BG_IVORY})
    header(ops, s8, "Feature 07 • Smart Safety Locks", "Broken Trucks Cannot Be Booked by Mistake", "Vehicles under repair are automatically locked out of trip assignment until cleared.")
    app_window(ops, s8, 36, 94, 648, 268, "Dispatch Safeguards")
    card(ops, s8, 56, 134, 608, 64, fill="#2A181D", border=C_APP_RED)
    ops.append(tb(s8, "⚠ Active Dispatch Guard Alerts\n• Van-08 (Mercedes Sprinter) — Locked in Workshop   •   Vikram Patel — Expired License Blocked", 74, 142, 572, 48, font_size=11, color="#FCA5A5", bold=True, line_spacing=140))
    card(ops, s8, 56, 214, 294, 122, fill=C_APP_CARD, border=C_APP_BORDER)
    ops.append(tb(s8, "Truck-07 • Available\n✓ Eligible for Dispatch", 74, 240, 258, 70, font_size=14, color=C_APP_GREEN, bold=True, line_spacing=140))
    card(ops, s8, 370, 214, 294, 122, fill=C_APP_CARD, border=C_APP_BORDER)
    ops.append(tb(s8, "Van-08 • In Shop\n× Automatically Blocked", 388, 240, 258, 70, font_size=14, color=C_APP_RED, bold=True, line_spacing=140))
    footer(ops, s8, 8)
    ops.append({"op": "set-notes", "slide": s8, "text": "Safety safeguards work silently in the background so damaged trucks and uncertified drivers cannot be dispatched."})

    # SLIDE 09 — One-Click Maintenance & Auto Cost Sync
    s9 = "SLIDE_9"
    ops.append({"op": "add-slide", "layout": "BLANK", "id": s9})
    ops.append({"op": "set-background", "slide": s9, "color": C_BG_IVORY})
    header(ops, s9, "Feature 08 • Workshop Sync", "Log a Repair Once. Everything Updates Together.", "Recording a service bill sends the vehicle to workshop care and updates spending at the same time.")
    app_window(ops, s9, 36, 94, 648, 268, "Maintenance & Live Spend")
    card(ops, s9, 56, 134, 294, 144, fill=C_APP_CARD, border=C_APP_BORDER)
    ops.append(tb(s9, "1. Workshop Status", 74, 148, 240, 20, font_size=12, color=C_APP_SKY, bold=True))
    ops.append(tb(s9, "Truck-12 • Brake Service\nAvailable → In Shop", 74, 180, 258, 60, font_size=14, color=C_APP_TEXT, bold=True, line_spacing=145))
    card(ops, s9, 370, 134, 294, 144, fill=C_APP_CARD, border=C_APP_BORDER)
    ops.append(tb(s9, "2. Spending Totals Synced", 388, 148, 240, 20, font_size=12, color=C_APP_GREEN, bold=True))
    ops.append(tb(s9, "$4,125.00 → $4,575.00\n+$450.00 added automatically", 388, 180, 258, 60, font_size=14, color=C_APP_TEXT, bold=True, line_spacing=145))
    card(ops, s9, 56, 292, 608, 46, fill="#1E2D24", border=C_APP_GREEN)
    ops.append(tb(s9, "✓ Zero double entry: garage logs never get forgotten before financial reporting.", 74, 303, 572, 24, font_size=11, color=C_APP_GREEN, bold=True, content_alignment="MIDDLE"))
    footer(ops, s9, 9)
    ops.append({"op": "set-notes", "slide": s9, "text": "With one click, logging maintenance sends the truck to the workshop AND adds the expense directly to total fleet spending."})

    # SLIDE 10 — Visual Spend Trends, ROI & 1-Click CSV Export
    s10 = "SLIDE_10"
    ops.append({"op": "add-slide", "layout": "BLANK", "id": s10})
    ops.append({"op": "set-background", "slide": s10, "color": C_BG_IVORY})
    header(ops, s10, "Feature 09 • Analytics & Reports", "Visual Spend Trends, Truck ROI & 1-Click Export", "Understand costs over time, track per-vehicle profitability, and export spreadsheets instantly.")
    app_window(ops, s10, 36, 94, 648, 268, "Financial Analyst Dashboard")
    ops.append(tb(s10, "Financial Overview", 56, 130, 240, 24, font_size=15, color=C_APP_TEXT, bold=True))
    ops.append(tb(s10, "Export CSV", 412, 130, 100, 24, font_size=10, color=C_APP_RED, bold=True, background_color="#2D1D22", alignment="center", content_alignment="MIDDLE"))
    ops.append(tb(s10, "Total Spend: $4,125.00", 520, 130, 144, 24, font_size=10, color=C_APP_RED, bold=True, background_color="#2D1D22", alignment="center", content_alignment="MIDDLE"))
    card(ops, s10, 56, 168, 294, 172, fill=C_APP_CARD, border=C_APP_BORDER)
    ops.append(tb(s10, "Spending Breakdown", 72, 180, 250, 20, font_size=12, color=C_APP_TEXT, bold=True))
    bars = [("Maintenance", "$3,350", 210), ("Permit", "$450", 56), ("Fuel", "$310", 40), ("Toll", "$15", 16)]
    for i, (lbl, amt, bw) in enumerate(bars):
        by = 210 + i * 32
        ops.append(tb(s10, f"{lbl} ({amt})", 72, by, 170, 16, font_size=9.5, color=C_APP_MUTED))
        ops.append(rect(s10, 72, by + 20, bw, 5, C_APP_RED))
    card(ops, s10, 370, 168, 294, 172, fill=C_APP_CARD, border=C_APP_BORDER)
    ops.append(tb(s10, "Vehicle ROI & Exports", 386, 180, 250, 20, font_size=12, color=C_APP_TEXT, bold=True))
    ops.append(tb(s10, "• Truck-15 (Actros): +171.9% ROI\n• Truck-01 (Prima): +199.5% ROI\n• Truck-12 (FH16): +74.9% ROI\n• 1-Click Save → transitops_expenses.csv", 386, 214, 260, 108, font_size=11, color=C_APP_TEXT, line_spacing=155))
    footer(ops, s10, 10)
    ops.append({"op": "set-notes", "slide": s10, "text": "Financial Analysts see automatic category charts, return on investment for every truck, and can export expenses cleanly to CSV in one click."})

    # SLIDE 11 — Summary & Team
    s11 = "SLIDE_11"
    ops.append({"op": "add-slide", "layout": "BLANK", "id": s11})
    ops.append({"op": "set-background", "slide": s11, "color": C_BG_IVORY})
    ops.append(tb(s11, "Summary", 270, 28, 180, 18, font_size=11, color=C_CRIMSON, bold=True, alignment="center", content_alignment="MIDDLE"))
    ops.append(tb(s11, "Complete fleet control in one window.", 40, 58, 640, 42, font_size=28, color=C_INK, bold=True, alignment="center"))
    pillars = [
        ("Fleet & Cargo", "Vehicles, drivers & load weights managed simply."),
        ("License Alerts", "30-day early warnings protect every trip."),
        ("Safe Dispatch", "Broken vehicles lock out automatically."),
    ]
    for i, (pt, pd) in enumerate(pillars):
        px = 36 + i * 222
        card(ops, s11, px, 118, 204, 122, fill=C_CARD_WHITE, border=C_BORDER)
        ops.append(tb(s11, pt, px + 16, 134, 172, 22, font_size=14, color=C_CRIMSON, bold=True))
        ops.append(tb(s11, pd, px + 16, 162, 172, 60, font_size=11, color=C_MUTED, line_spacing=135))

    card(ops, s11, 64, 264, 592, 86, fill=C_CARD_WHITE, border=C_BORDER)
    ops.append(rect(s11, 72, 276, 4, 62, C_CRIMSON))
    ops.append(tb(s11, "Group Project", 88, 280, 260, 14, font_size=9, color=C_SUBTLE, bold=True))
    ops.append(tb(s11, "Devanshu, Aditya & Arjun", 88, 302, 320, 26, font_size=16, color=C_INK, bold=True))
    ops.append(tb(s11, "TransitOps Desktop Suite", 438, 290, 198, 34, font_size=10, color=C_INK, bold=True, background_color="#FFFFFF", alignment="center", content_alignment="MIDDLE"))
    footer(ops, s11, 11)
    ops.append({"op": "set-notes", "slide": s11, "text": "Thank you! On behalf of Devanshu, Aditya, and Arjun."})

    return ops


def check_forbidden(obj):
    raw = json.dumps(obj, ensure_ascii=False).lower()
    for bad in FORBIDDEN_TERMS:
        if bad in raw:
            raise AssertionError(f"Forbidden term found in slides: {bad}")


def run_cmd(cmd, max_retries=5):
    if cmd and cmd[0] == "gslides":
        cmd = [GSLIDES_BIN, *cmd[1:]]
    backoffs = [15, 25, 40, 60, 60]
    for attempt in range(max_retries + 1):
        print(f"+ {' '.join(str(c) for c in cmd)}")
        proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if proc.returncode == 0:
            return proc.stdout.strip()
        err_text = (proc.stderr or "") + "\n" + (proc.stdout or "")
        if any(tok in err_text for tok in ["RATE_LIMIT_EXCEEDED", "Quota exceeded", "rateLimitExceeded", "429"]) and attempt < max_retries:
            wait_s = backoffs[min(attempt, len(backoffs) - 1)]
            print(f"Rate limit hit; sleeping {wait_s}s...", file=sys.stderr)
            time.sleep(wait_s)
            continue
        raise RuntimeError(f"Command failed ({proc.returncode}): {err_text}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pres-id", help="Existing Google Slides ID")
    parser.add_argument("--create-new", action="store_true", help="Create fresh presentation")
    parser.add_argument("--title", default="TransitOps — Product Feature Showcase", help="Title")
    args = parser.parse_args()

    SCRIPTS_DIR.mkdir(parents=True, exist_ok=True)
    EXPORTS_DIR.mkdir(parents=True, exist_ok=True)
    THUMBS_DIR.mkdir(parents=True, exist_ok=True)

    ops = build_operations()
    check_forbidden(ops)
    BATCH_JSON_PATH.write_text(json.dumps(ops, indent=2, ensure_ascii=False), encoding="utf-8")

    if args.create_new:
        out = run_cmd(["gslides", "mutate", "create", "--title", args.title])
        pres_id = next((t.strip("()[]{}:,;\"'") for t in out.replace("/", " ").split() if len(t.strip("()[]{}:,;\"'")) >= 30), None)
        if not pres_id:
            raise RuntimeError(f"Could not parse ID: {out}")
    else:
        pres_id = args.pres_id

    out = run_cmd(["gslides", "mutate", "batch", pres_id, "-f", str(BATCH_JSON_PATH), "--json"])
    resolved_ids = json.loads(out).get("resolved_ids", {})

    slides_meta = json.loads(run_cmd(["gslides", "readonly", "list-slides", pres_id, "--json"]))
    slide_ids = [s["objectId"] for s in slides_meta]

    for old_thumb in THUMBS_DIR.glob("slide_*.png"):
        old_thumb.unlink()

    pdf_path = EXPORTS_DIR / "TransitOps_Presentation.pdf"
    pptx_path = EXPORTS_DIR / "TransitOps_Presentation.pptx"
    run_cmd(["gslides", "readonly", "export", pres_id, str(pdf_path), "--format", "pdf"])
    run_cmd(["gslides", "readonly", "export", pres_id, str(pptx_path), "--format", "pptx"])

    manifest = {
        "presentation_id": pres_id,
        "edit_url": f"https://docs.google.com/presentation/d/{pres_id}/edit",
        "slide_count": len(slide_ids),
        "slide_ids": slide_ids,
        "resolved_ids": resolved_ids,
        "exports": {
            "pdf": str(pdf_path),
            "pdf_bytes": pdf_path.stat().st_size,
            "pptx": str(pptx_path),
            "pptx_bytes": pptx_path.stat().st_size,
        },
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"Created 11-slide showcase: {manifest['edit_url']}")


if __name__ == "__main__":
    main()
