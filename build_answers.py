# -*- coding: utf-8 -*-
"""Yakuniy javoblar hujjatini (.docx) yig'ish."""
from docx_builder import build_docx
from content_keys import keys_blocks
from content_lab import lab_blocks

blocks = []

# --- Sarlavha sahifasi ---
blocks.append(("title", "MIKROBIOLOGIYA, VIRUSOLOGIYA, IMMUNOLOGIYA"))
blocks.append(("subtitle", "Attestatsiya (imtihon) savollariga javoblar - Stomatologiya yo'nalishi"))
blocks.append(("normal", "Ushbu hujjat repozitoriydagi attestatsiya dasturidagi Keys (vaziyatli/klinik) savollar va Laboratoriya savollariga tayyorlangan javoblarni o'z ichiga oladi."))
blocks.append(("normal", "Jami: 81 ta Keys savol va 199 ta Laboratoriya savoliga javob berilgan."))

# --- 1-bo'lim: Keys savollar ---
blocks.append(("h1", "I BO'LIM. KEYS (VAZIYATLI) SAVOLLARGA JAVOBLAR"))
blocks.extend(keys_blocks)

# --- 2-bo'lim: Laboratoriya savollar ---
blocks.append(("h1", "II BO'LIM. LABORATORIYA SAVOLLARIGA JAVOBLAR"))
blocks.extend(lab_blocks)

out = "Mikrobiologiya_imtihon_javoblari.docx"
build_docx(blocks, out)
print("Yaratildi:", out)
print("Jami bloklar:", len(blocks))
print("Jami savollar:", sum(1 for s, t in blocks if s == "qnum"))
