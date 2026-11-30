"""Build docs/UEH_C112_Dau_vao_mo_hinh.xlsx: input features and labels of M1-M4.

Feature names are read from ueh_trajectory.features, so the sheet always matches the code.
"""
from pathlib import Path
import sys

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from ueh_trajectory.features import COURSE_FEATURES, TERM_FEATURES, CAT_FEATURES, TERM_CAT_FEATURES  # noqa: E402

# name -> (group, type, Vietnamese description, data source)
COURSE_INFO = {
    "program_id": ("Định danh", "Phân loại", "Chương trình đào tạo của sinh viên (ECO, FIN, ACC, ...)", "SIS"),
    "course_id": ("Định danh", "Phân loại", "Mã học phần", "SIS"),
    "delivery_mode": ("Học phần", "Phân loại", "Hình thức học: trực tiếp, kết hợp, trực tuyến", "SIS"),
    "snapshot_week": ("Thời gian", "Số", "Tuần học của snapshot (4, 6, 8, 9, 10, 11, 12, 13, 14)", "Hệ thống"),
    "course_credits": ("Học phần", "Số", "Số tín chỉ của học phần", "SIS"),
    "prior_term_gpa": ("Lịch sử", "Số", "GPA của học kỳ trước", "SIS (kết quả kỳ trước)"),
    "prior_cum_gpa": ("Lịch sử", "Số", "GPA tích lũy trước học kỳ hiện tại", "SIS"),
    "prior_earned_ratio": ("Lịch sử", "Số (0-1)", "Tỷ lệ tín chỉ đạt / tín chỉ đã đăng ký trước đó", "SIS"),
    "prior_failed_courses": ("Lịch sử", "Số nguyên", "Số học phần không đạt trước đó", "SIS"),
    "prior_repeat_courses": ("Lịch sử", "Số nguyên", "Số học phần học lại trước đó", "SIS"),
    "prior_warning_flag": ("Lịch sử", "Nhị phân (0/1)", "Đã từng bị cảnh báo học vụ (1 = có)", "SIS"),
    "terms_completed": ("Lịch sử", "Số nguyên", "Số học kỳ đã hoàn thành", "SIS"),
    "term_registered_credits": ("Học kỳ hiện tại", "Số", "Tổng tín chỉ đã đăng ký trong học kỳ", "SIS (đăng ký)"),
    "approved_plan_credits": ("Học kỳ hiện tại", "Số", "Tín chỉ kế hoạch được công nhận (đã trừ rút học phần được duyệt)", "SIS + Phòng Đào tạo"),
    "reduced_load_flag": ("Học kỳ hiện tại", "Nhị phân (0/1)", "Cờ giảm tải được phê duyệt (1 = có)", "Phòng Đào tạo"),
    "current_weighted_score": ("Điểm hiện tại", "Số (0-10)", "Điểm hiện tại có trọng số của học phần tại snapshot", "Bảng điểm thành phần"),
    "graded_coverage": ("Điểm hiện tại", "Số (0-1)", "Tỷ lệ trọng số đã có điểm so với kỳ vọng", "Bảng điểm thành phần"),
    "missing_or_late_count": ("Điểm hiện tại", "Số nguyên", "Số bài nộp trễ hoặc chưa nộp", "LMS / bài nộp"),
    "mandatory_missing_count": ("Điểm hiện tại", "Số nguyên", "Số thành phần đánh giá bắt buộc còn thiếu", "Bảng điểm thành phần"),
    "recent_score_trend": ("Điểm hiện tại", "Số", "Xu hướng điểm gần nhất (dương = cải thiện)", "Tính từ điểm thành phần"),
    "attendance_rate": ("Chuyên cần", "Số (0-1)", "Tỷ lệ chuyên cần (số buổi có mặt / số buổi có dữ liệu)", "Chuyên cần"),
    "attendance_coverage": ("Chuyên cần", "Số (0-1)", "Tỷ lệ buổi đã có dữ liệu chuyên cần / số buổi đã tổ chức", "Chuyên cần"),
    "consecutive_absence_count": ("Chuyên cần", "Số nguyên", "Số buổi vắng liên tiếp gần nhất", "Chuyên cần"),
    "lms_required_completion": ("LMS", "Số (0-1)", "Tỷ lệ hoàn thành hoạt động LMS bắt buộc (chỉ học phần có thiết kế LMS)", "LMS"),
    "lms_data_coverage": ("LMS", "Số (0-1)", "Độ bao phủ dữ liệu LMS", "LMS"),
    "data_quality_score": ("Chất lượng dữ liệu", "Số (0-1)", "Điểm chất lượng dữ liệu từ cổng Q1", "Tính nội bộ (Q1)"),
}

TERM_INFO = {
    "program_id": ("Định danh", "Phân loại", "Chương trình đào tạo", "SIS"),
    "snapshot_week": ("Thời gian", "Số", "Tuần học của snapshot", "Hệ thống"),
    "n_courses": ("Học kỳ hiện tại", "Số nguyên", "Số học phần đang học", "SIS"),
    "approved_plan_credits": ("Học kỳ hiện tại", "Số", "Tín chỉ kế hoạch đã duyệt", "SIS + Phòng Đào tạo"),
    "term_registered_credits": ("Học kỳ hiện tại", "Số", "Tổng tín chỉ đã đăng ký", "SIS"),
    "reduced_load_flag": ("Học kỳ hiện tại", "Nhị phân (0/1)", "Cờ giảm tải được duyệt", "Phòng Đào tạo"),
    "prior_term_gpa": ("Lịch sử", "Số", "GPA học kỳ trước", "SIS"),
    "prior_cum_gpa": ("Lịch sử", "Số", "GPA tích lũy trước học kỳ", "SIS"),
    "prior_earned_ratio": ("Lịch sử", "Số (0-1)", "Tỷ lệ tín chỉ đạt trước đó", "SIS"),
    "prior_failed_courses": ("Lịch sử", "Số nguyên", "Số học phần không đạt trước đó", "SIS"),
    "prior_warning_flag": ("Lịch sử", "Nhị phân (0/1)", "Từng bị cảnh báo học vụ", "SIS"),
    "terms_completed": ("Lịch sử", "Số nguyên", "Số học kỳ đã hoàn thành", "SIS"),
    "expected_earned_credits": ("Tóm tắt từ M1-M3", "Số", "Tín chỉ kỳ vọng đạt = Σ (tín chỉ × P(đạt))", "M1 × M2 (tổng hợp)"),
    "progress_gap_credits": ("Tóm tắt từ M1-M3", "Số", "Khoảng cách tiến độ = kế hoạch − tín chỉ kỳ vọng", "M1 × M2 (tổng hợp)"),
    "progress_gap_share": ("Tóm tắt từ M1-M3", "Số (tỷ lệ)", "Khoảng cách tiến độ / tín chỉ kế hoạch", "M1 × M2 (tổng hợp)"),
    "mean_p_pass": ("Tóm tắt từ M1-M3", "Số (0-1)", "Trung bình P(đạt) các học phần", "M1 × M2 (tổng hợp)"),
    "min_p_pass": ("Tóm tắt từ M1-M3", "Số (0-1)", "P(đạt) thấp nhất trong các học phần", "M1 × M2 (tổng hợp)"),
    "n_courses_p_pass_below_05": ("Tóm tắt từ M1-M3", "Số nguyên", "Số học phần có P(đạt) < 0,5", "M1 × M2 (tổng hợp)"),
    "mean_p_completion": ("Tóm tắt từ M1-M3", "Số (0-1)", "Trung bình P(hoàn thành) các học phần", "M1 (tổng hợp)"),
    "mean_pred_score": ("Tóm tắt từ M1-M3", "Số (0-10)", "Trung bình điểm dự báo Q50", "M3 (tổng hợp)"),
    "mean_score_interval": ("Tóm tắt từ M1-M3", "Số", "Trung bình độ rộng khoảng điểm Q90 − Q10", "M3 (tổng hợp)"),
    "mean_current_score": ("Học kỳ hiện tại", "Số (0-10)", "Trung bình điểm hiện tại các học phần", "Bảng điểm"),
    "mean_attendance_rate": ("Chuyên cần", "Số (0-1)", "Trung bình tỷ lệ chuyên cần", "Chuyên cần"),
    "sum_mandatory_missing": ("Học kỳ hiện tại", "Số nguyên", "Tổng số bài bắt buộc còn thiếu", "Bảng điểm"),
    "sum_missing_or_late": ("Học kỳ hiện tại", "Số nguyên", "Tổng số bài trễ hoặc thiếu", "LMS / bài nộp"),
    "mean_recent_trend": ("Học kỳ hiện tại", "Số", "Trung bình xu hướng điểm", "Tính từ điểm thành phần"),
    "mean_lms_completion": ("LMS", "Số (0-1)", "Trung bình hoàn thành LMS bắt buộc", "LMS"),
    "max_consecutive_absence": ("Chuyên cần", "Số nguyên", "Số buổi vắng liên tiếp lớn nhất trong các học phần", "Chuyên cần"),
    "mean_data_quality": ("Chất lượng dữ liệu", "Số (0-1)", "Trung bình điểm chất lượng dữ liệu", "Tính nội bộ (Q1)"),
}


# English translations: name -> (group_en, type_en, description_en, source_en)
COURSE_EN = {
    "program_id": ("Identifier", "Categorical", "Student's study programme (ECO, FIN, ACC, ...)", "SIS"),
    "course_id": ("Identifier", "Categorical", "Course code", "SIS"),
    "delivery_mode": ("Course", "Categorical", "Delivery mode: in-person, blended, online", "SIS"),
    "snapshot_week": ("Time", "Number", "Teaching week of the snapshot (4, 6, 8, 9, 10, 11, 12, 13, 14)", "System"),
    "course_credits": ("Course", "Number", "Credits of the course", "SIS"),
    "prior_term_gpa": ("History", "Number", "GPA of the previous term", "SIS (previous results)"),
    "prior_cum_gpa": ("History", "Number", "Cumulative GPA before the current term", "SIS"),
    "prior_earned_ratio": ("History", "Number (0-1)", "Earned credits / attempted credits so far", "SIS"),
    "prior_failed_courses": ("History", "Integer", "Number of previously failed courses", "SIS"),
    "prior_repeat_courses": ("History", "Integer", "Number of previously repeated courses", "SIS"),
    "prior_warning_flag": ("History", "Binary (0/1)", "Has had an academic warning before (1 = yes)", "SIS"),
    "terms_completed": ("History", "Integer", "Number of completed terms", "SIS"),
    "term_registered_credits": ("Current term", "Number", "Total credits registered this term", "SIS (registration)"),
    "approved_plan_credits": ("Current term", "Number", "Approved plan credits (after approved withdrawals)", "SIS + Academic Affairs"),
    "reduced_load_flag": ("Current term", "Binary (0/1)", "Approved reduced-load flag (1 = yes)", "Academic Affairs"),
    "current_weighted_score": ("Current score", "Number (0-10)", "Weighted current score of the course at the snapshot", "Assessment gradebook"),
    "graded_coverage": ("Current score", "Number (0-1)", "Share of assessment weight already graded vs expected", "Assessment gradebook"),
    "missing_or_late_count": ("Current score", "Integer", "Number of late or missing submissions", "LMS / submissions"),
    "mandatory_missing_count": ("Current score", "Integer", "Number of mandatory assessments still missing", "Assessment gradebook"),
    "recent_score_trend": ("Current score", "Number", "Recent score trend (positive = improving)", "Computed from components"),
    "attendance_rate": ("Attendance", "Number (0-1)", "Attendance rate (sessions attended / sessions with data)", "Attendance system"),
    "attendance_coverage": ("Attendance", "Number (0-1)", "Share of held sessions that have attendance data", "Attendance system"),
    "consecutive_absence_count": ("Attendance", "Integer", "Current streak of consecutive absences", "Attendance system"),
    "lms_required_completion": ("LMS", "Number (0-1)", "Completion of required LMS activities (only courses designed around LMS)", "LMS"),
    "lms_data_coverage": ("LMS", "Number (0-1)", "Coverage of LMS data", "LMS"),
    "data_quality_score": ("Data quality", "Number (0-1)", "Data quality score from gate Q1", "Internal (Q1)"),
}

TERM_EN = {
    "program_id": ("Identifier", "Categorical", "Study programme", "SIS"),
    "snapshot_week": ("Time", "Number", "Teaching week of the snapshot", "System"),
    "n_courses": ("Current term", "Integer", "Number of courses in progress", "SIS"),
    "approved_plan_credits": ("Current term", "Number", "Approved plan credits", "SIS + Academic Affairs"),
    "term_registered_credits": ("Current term", "Number", "Total registered credits", "SIS"),
    "reduced_load_flag": ("Current term", "Binary (0/1)", "Approved reduced-load flag", "Academic Affairs"),
    "prior_term_gpa": ("History", "Number", "GPA of the previous term", "SIS"),
    "prior_cum_gpa": ("History", "Number", "Cumulative GPA before the term", "SIS"),
    "prior_earned_ratio": ("History", "Number (0-1)", "Earned ratio so far", "SIS"),
    "prior_failed_courses": ("History", "Integer", "Previously failed courses", "SIS"),
    "prior_warning_flag": ("History", "Binary (0/1)", "Has had an academic warning", "SIS"),
    "terms_completed": ("History", "Integer", "Completed terms", "SIS"),
    "expected_earned_credits": ("Summary of M1-M3", "Number", "Expected earned credits = sum of (credits x P(pass))", "M1 x M2 (aggregated)"),
    "progress_gap_credits": ("Summary of M1-M3", "Number", "Progress gap = plan - expected earned credits", "M1 x M2 (aggregated)"),
    "progress_gap_share": ("Summary of M1-M3", "Number (ratio)", "Progress gap / planned credits", "M1 x M2 (aggregated)"),
    "mean_p_pass": ("Summary of M1-M3", "Number (0-1)", "Mean P(pass) across courses", "M1 x M2 (aggregated)"),
    "min_p_pass": ("Summary of M1-M3", "Number (0-1)", "Lowest P(pass) among courses", "M1 x M2 (aggregated)"),
    "n_courses_p_pass_below_05": ("Summary of M1-M3", "Integer", "Number of courses with P(pass) < 0.5", "M1 x M2 (aggregated)"),
    "mean_p_completion": ("Summary of M1-M3", "Number (0-1)", "Mean P(completion) across courses", "M1 (aggregated)"),
    "mean_pred_score": ("Summary of M1-M3", "Number (0-10)", "Mean predicted median score Q50", "M3 (aggregated)"),
    "mean_score_interval": ("Summary of M1-M3", "Number", "Mean width of the score interval Q90 - Q10", "M3 (aggregated)"),
    "mean_current_score": ("Current term", "Number (0-10)", "Mean current score across courses", "Gradebook"),
    "mean_attendance_rate": ("Attendance", "Number (0-1)", "Mean attendance rate", "Attendance system"),
    "sum_mandatory_missing": ("Current term", "Integer", "Total mandatory assessments missing", "Gradebook"),
    "sum_missing_or_late": ("Current term", "Integer", "Total late or missing submissions", "LMS / submissions"),
    "mean_recent_trend": ("Current term", "Number", "Mean score trend", "Computed from components"),
    "mean_lms_completion": ("LMS", "Number (0-1)", "Mean completion of required LMS activities", "LMS"),
    "max_consecutive_absence": ("Attendance", "Integer", "Longest absence streak among courses", "Attendance system"),
    "mean_data_quality": ("Data quality", "Number (0-1)", "Mean data quality score", "Internal (Q1)"),
}

LABELS_EN = {
    "M1": ("Learning course has a valid final outcome (1 = completed, 0 = dropped without approval)", "Approved withdrawals excluded"),
    "M2": ("Course passed (score >= 4.0 on the 10-point scale)", "Completed courses only"),
    "M3": ("Official final score (10-point scale)", "Completed courses only"),
    "M4": ("Approved plan credits earned in the term (1 = achieved)", "After removing approved withdrawals"),
}

LABELS = [
    ("M1", "course_completed_flag", "Học phần có kết quả cuối cùng hợp lệ (1 = hoàn thành, 0 = bỏ dở không được duyệt)", "Không gồm học phần rút được duyệt"),
    ("M2", "course_pass_flag", "Học phần đạt (điểm ≥ 4,0 trên thang 10)", "Chỉ học phần đã hoàn thành"),
    ("M3", "course_final_score", "Điểm cuối kỳ chính thức (thang 10)", "Chỉ học phần đã hoàn thành"),
    ("M4", "approved_plan_completed_flag", "Đạt tín chỉ kế hoạch đã duyệt trong học kỳ (1 = đạt)", "Sau khi trừ học phần rút được duyệt"),
]

BI_HEAD = ["STT / No.", "Tên biến (code) / Variable", "Nhóm (VI) / Group (VI)", "Group (EN)",
           "Kiểu (VI) / Type (VI)", "Type (EN)", "Mô tả (VI)", "Description (EN)",
           "Nguồn dữ liệu (VI)", "Data source (EN)", "Model dùng / Used by"]

HEAD_FILL = PatternFill("solid", fgColor="0B4F5C")
HEAD_FONT = Font(bold=True, color="FFFFFF")
THIN = Side(style="thin", color="C9D8DB")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(wrap_text=True, vertical="top")


def write_table(ws, headers, rows, widths):
    ws.append(headers)
    for c in ws[1]:
        c.fill, c.font, c.alignment, c.border = HEAD_FILL, HEAD_FONT, WRAP, BORDER
    for r in rows:
        ws.append(list(r))
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment, c.border = WRAP, BORDER
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[chr(64 + i)].width = w
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions


def main():
    wb = Workbook()

    # ---- sheet 1: course features (M1, M2, M3)
    ws = wb.active
    ws.title = "HP - M1 M2 M3"
    rows = []
    for i, f in enumerate(COURSE_FEATURES, start=1):
        g, t, d, src = COURSE_INFO[f]
        ge, te, de, se = COURSE_EN[f]
        kind, kind_en = ("Phân loại", "Categorical") if f in CAT_FEATURES else (t, te)
        rows.append((i, f, g, ge, kind, kind_en, d, de, src, se, "M1, M2, M3"))
    write_table(ws, BI_HEAD, rows, [6, 28, 18, 18, 14, 14, 58, 58, 24, 24, 14])

    # ---- sheet 2: term features (M4)
    ws = wb.create_sheet("HK - M4")
    rows = []
    for i, f in enumerate(TERM_FEATURES, start=1):
        g, t, d, src = TERM_INFO[f]
        ge, te, de, se = TERM_EN[f]
        kind, kind_en = ("Phân loại", "Categorical") if f in TERM_CAT_FEATURES else (t, te)
        rows.append((i, f, g, ge, kind, kind_en, d, de, src, se, "M4"))
    write_table(ws, BI_HEAD, rows, [6, 28, 22, 22, 14, 14, 58, 58, 24, 24, 12])

    # ---- sheet 3: labels
    ws = wb.create_sheet("Nhãn huấn luyện")
    rows = [(m, n, d, de, who, who_en) for m, n, d, who in LABELS
            for de, who_en in [LABELS_EN[m]]]
    write_table(ws, ["Model", "Tên nhãn (code)", "Ý nghĩa (VI)", "Meaning (EN)",
                     "Ai được đưa vào huấn luyện (VI)", "Who is included (EN)"],
                rows, [10, 30, 55, 55, 40, 40])

    # ---- sheet 0: overview (inserted first)
    ov = wb.create_sheet("Tổng quan", 0)
    ov.append(["Model", "Đơn vị dữ liệu (VI)", "Data unit (EN)", "Số biến / No. of inputs", "Đầu ra (VI)", "Output (EN)", "Sheet chi tiết / Detail sheet"])
    for c in ov[1]:
        c.fill, c.font, c.alignment, c.border = HEAD_FILL, HEAD_FONT, WRAP, BORDER
    overview = [
        ("M1 Hoàn thành học phần / Course completion", "SV × học phần × mốc", "Student × course × milestone", len(COURSE_FEATURES), "Xác suất hoàn thành", "Probability of completion", "HP - M1 M2 M3"),
        ("M2 Đạt học phần / Course pass", "SV × học phần đã HT × mốc", "Student × completed course × milestone", len(COURSE_FEATURES), "Xác suất đạt có điều kiện", "Conditional probability of pass", "HP - M1 M2 M3"),
        ("M3 Điểm cuối kỳ / Final score", "SV × học phần đã HT × mốc", "Student × completed course × milestone", len(COURSE_FEATURES), "Q10, Q50, Q90 (thang 10)", "Q10, Q50, Q90 (10-point scale)", "HP - M1 M2 M3"),
        ("M4 Hoàn thành kế hoạch / Plan completion", "SV × học kỳ × mốc", "Student × term × milestone", len(TERM_FEATURES), "Xác suất đạt tín chỉ kế hoạch", "Probability of achieving planned credits", "HK - M4"),
    ]
    for r in overview:
        ov.append(list(r))
    for row in ov.iter_rows(min_row=2):
        for c in row:
            c.alignment, c.border = WRAP, BORDER
    for col, w in zip("ABCDEFG", [34, 26, 32, 14, 30, 32, 18]):
        ov.column_dimensions[col].width = w
    ov.append([])
    ov.append(["Ghi chú / Notes"])
    ov.cell(row=ov.max_row, column=1).font = Font(bold=True)
    notes = [
        "Dữ liệu hiện tại là dữ liệu mô phỏng; tên biến và kiểu khớp với mã nguồn (ueh_trajectory/features.py).",
        "Current data is synthetic; variable names and types match the source code (ueh_trajectory/features.py).",
        "M1, M2, M3 dùng chung một bộ biến đầu vào; M2 và M3 chỉ học trên các học phần đã hoàn thành.",
        "M1, M2 and M3 share one input set; M2 and M3 train only on completed courses.",
        "Mã sinh viên (student_id_hash) và mã lớp (section_id) không là biến đầu vào.",
        "Student ID (student_id_hash) and section ID (section_id) are never model inputs.",
        "M4 dùng tổng hợp từ dự báo của M1–M3 (out-of-fold khi huấn luyện), không tự học lại từng học phần.",
        "M4 uses aggregated M1–M3 predictions (out-of-fold during training) and does not relearn each course.",
    ]
    for n in notes:
        ov.append([n])

    out = ROOT / "docs" / "UEH_C112_Dau_vao_mo_hinh.xlsx"
    wb.save(out)
    print("wrote", out, "| course features:", len(COURSE_FEATURES), "| term features:", len(TERM_FEATURES))


if __name__ == "__main__":
    main()
