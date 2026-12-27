"""Sinkronisasi basis pengetahuan (data/rules.json) dari Tabel gejala dan jenis laptop.xlsx."""

from __future__ import annotations

import json
import re
from pathlib import Path

import openpyxl

ROOT_DIR = Path(__file__).resolve().parents[2]
EXCEL_PATH = ROOT_DIR / "Tabel gejala dan jenis laptop.xlsx"
OUTPUT_PATH = Path(__file__).resolve().parents[1] / "data" / "rules.json"

RECOMMENDATIONS: dict[str, str] = {
    "K1": "Periksa kabel fleksibel LVDS/eDP, uji tampilan ke monitor eksternal (HDMI), dan ganti panel LCD jika kerusakan tetap muncul.",
    "K2": "Bersihkan sela tombol keyboard, cek konektor pita keyboard ke motherboard, atau ganti modul keyboard.",
    "K3": "Lepas dan bersihkan pin modul RAM (reseat), uji satu per satu pada slot berbeda, atau ganti modul RAM yang bermasalah.",
    "K4": "Periksa adaptor charger, kabel daya, dan tegangan output; uji dengan charger kompatibel yang diketahui normal.",
    "K5": "Backup data segera, cek status S.M.A.R.T. dan kabel/konektor SATA/NVMe, lalu lakukan perbaikan bad sector atau penggantian hard disk/SSD.",
    "K6": "Bersihkan debu pada kipas dan sirip heatsink, periksa putaran fan, serta ganti thermal paste prosesor/GPU.",
    "K7": "Periksa kondisi port DC jack / konektor power dan solderan pada motherboard; lakukan penggantian konektor bila longgar atau putus.",
    "K8": "Periksa jalur suplai daya menuju hard disk (power rail/IC power pada motherboard) menggunakan multimeter oleh teknisi.",
}


def _clean_text(value: object) -> str:
    if value is None:
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()


def _parse_code_list(raw: str) -> list[str]:
    return [part.strip().upper() for part in raw.split(",") if part.strip()]


def _parse_target_code(raw: str) -> str:
    match = re.match(r"^(K\d+)", raw.strip(), re.IGNORECASE)
    if not match:
        raise ValueError(f"Format target rule tidak dikenali: {raw!r}")
    return match.group(1).upper()


def sync_from_excel(excel_path: Path = EXCEL_PATH, output_path: Path = OUTPUT_PATH) -> dict:
    """Baca tabel gejala, jenis kerusakan, dan rule IF-THEN dari Excel lalu simpan ke rules.json."""
    wb = openpyxl.load_workbook(excel_path, data_only=True)
    ws = wb[wb.sheetnames[0]]

    symptoms: list[dict[str, str]] = []
    goals: list[dict[str, str]] = []
    rules: list[dict[str, object]] = []

    left_section = None
    right_section = None

    for row in ws.iter_rows(values_only=True):
        c1 = _clean_text(row[0] if len(row) > 0 else None)
        c2 = _clean_text(row[1] if len(row) > 1 else None)
        c3 = _clean_text(row[2] if len(row) > 2 else None)
        c4 = _clean_text(row[3] if len(row) > 3 else None)
        c5 = _clean_text(row[4] if len(row) > 4 else None)
        c6 = _clean_text(row[5] if len(row) > 5 else None)

        # Deteksi header tabel sisi kiri (kolom A-C)
        if c1.lower() == "kode" and "gejala" in c2.lower():
            left_section = "symptoms"
        elif c1.lower() == "kode" and "jenis kerusakan" in c2.lower():
            left_section = "goals"
        elif c1.lower() == "rule" and "kondisi" in c2.lower():
            left_section = "rules"
        else:
            if left_section == "symptoms" and re.match(r"^G\d+$", c1, re.IGNORECASE):
                symptoms.append({"id": c1.upper(), "label": c2})
            elif left_section == "goals" and re.match(r"^K\d+$", c1, re.IGNORECASE):
                gid = c1.upper()
                goals.append(
                    {
                        "id": gid,
                        "label": f"{gid} - {c2}",
                        "name": c2,
                        "symptom_range": c3,
                        "recommendation": RECOMMENDATIONS.get(
                            gid, "Lakukan pemeriksaan lanjutan pada komponen terkait."
                        ),
                    }
                )
            elif left_section == "rules" and re.match(r"^R\d+$", c1, re.IGNORECASE):
                rules.append(
                    {
                        "id": c1.upper(),
                        "if": _parse_code_list(c2),
                        "then": _parse_target_code(c3),
                    }
                )

        # Deteksi tabel jenis kerusakan di sisi kanan (kolom D-F)
        if c4.lower() == "kode" and "jenis kerusakan" in c5.lower():
            right_section = "goals"
        elif right_section == "goals" and re.match(r"^K\d+$", c4, re.IGNORECASE):
            gid = c4.upper()
            goals.append(
                {
                    "id": gid,
                    "label": f"{gid} - {c5}",
                    "name": c5,
                    "symptom_range": c6,
                    "recommendation": RECOMMENDATIONS.get(
                        gid, "Lakukan pemeriksaan lanjutan pada komponen terkait."
                    ),
                }
            )

    kb = {
        "metadata": {
            "source_file": excel_path.name,
            "symptom_count": len(symptoms),
            "goal_count": len(goals),
            "rule_count": len(rules),
            "methods": ["forward_chaining", "backward_chaining"],
            "note": (
                "Basis pengetahuan dipetakan langsung dari laporan tabel gejala, "
                "jenis kerusakan, dan rule IF-THEN kelompok."
            ),
        },
        "symptoms": symptoms,
        "goals": goals,
        "rules": rules,
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as f:
        json.dump(kb, f, indent=2, ensure_ascii=False)
        f.write("\n")

    return kb


if __name__ == "__main__":
    result = sync_from_excel()
    print(
        f"Sinkronisasi selesai: {result['metadata']['symptom_count']} gejala, "
        f"{result['metadata']['goal_count']} kerusakan, "
        f"{result['metadata']['rule_count']} rule -> {OUTPUT_PATH}"
    )
