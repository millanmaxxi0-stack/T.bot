"""
Admin Script to Generate 30 Redeem Codes
Run: python redeem_codes_admin.py
"""
from database import db

# 30 Unique Redeem Codes - هر کد 12 الماس
REDEEM_CODES = [
    "BS7-TECH-001-A7X",
    "BS7-TECH-002-K9M", 
    "BS7-TECH-003-P4R",
    "BS7-TECH-004-T8W",
    "BS7-TECH-005-L2Q",
    "BS7-TECH-006-F3V",
    "BS7-TECH-007-D6J",
    "BS7-TECH-008-H5N",
    "BS7-TECH-009-C1B",
    "BS7-TECH-010-G9Z",
    "BS7-TECH-011-R4X",
    "BS7-TECH-012-Y7S",
    "BS7-TECH-013-V8M",
    "BS7-TECH-014-Q2K",
    "BS7-TECH-015-J3P",
    "BS7-TECH-016-N6T",
    "BS7-TECH-017-Z1D",
    "BS7-TECH-018-W5C",
    "BS7-TECH-019-X9H",
    "BS7-TECH-020-M4F",
    "BS7-TECH-021-B8L",
    "BS7-TECH-022-S2V",
    "BS7-TECH-023-K7R",
    "BS7-TECH-024-P3G",
    "BS7-TECH-025-U6W",
    "BS7-TECH-026-I9Q",
    "BS7-TECH-027-E1N",
    "BS7-TECH-028-T5J",
    "BS7-TECH-029-O8Y",
    "BS7-TECH-030-D4Z",
]

def add_all_codes():
    """Add all 30 redeem codes to database"""
    for code in REDEEM_CODES:
        db.add_redeem_code(code, diamonds=12)
    print(f"✅ Added {len(REDEEM_CODES)} redeem codes to database!")
    print("\n📋 Your private codes (keep secret!):\n")
    for code in REDEEM_CODES:
        print(f"   {code}")

if __name__ == "__main__":
    add_all_codes()