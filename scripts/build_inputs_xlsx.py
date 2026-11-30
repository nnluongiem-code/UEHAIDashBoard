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

LABELS = [
    ("M1", "course_completed_flag", "Học phần có kết quả cuối cùng hợp lệ (1 = hoàn thành, 0 = bỏ dở không được duyệt)", "Không gồm học phần rút được duyệt"),
    ("M2", "course_pass_flag", "Học phần đạt (điểm ≥ 4,0 trên thang 10)", "Chỉ học phần đã hoàn thành"),
    ("M3", "course_final_score", "Điểm cuối kỳ chính thức (thang 10)", "Chỉ học phần đã hoàn thành"),
    ("M4", "approved_plan_completed_flag", "Đạt tín chỉ kế hoạch đã duyệt trong học kỳ (1 = đạt)", "Sau khi trừ học phần rút được duyệt"),
]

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
        kind = "Phân loại" if f in CAT_FEATURES else t
        rows.append((i, f, g, kind, d, src, "M1, M2, M3"))
    write_table(ws, ["STT", "Tên biến (code)", "Nhóm", "Kiểu", "Mô tả", "Nguồn dữ liệu", "Model dùng"],
                rows, [6, 30, 20, 16, 70, 28, 16])

    # ---- sheet 2: term features (M4)
    ws = wb.create_sheet("HK - M4")
    rows = []
    for i, f in enumerate(TERM_FEATURES, start=1):
        g, t, d, src = TERM_INFO[f]
        kind = "Phân loại" if f in TERM_CAT_FEATURES else t
        rows.append((i, f, g, kind, d, src, "M4"))
    write_table(ws, ["STT", "Tên biến (code)", "Nhóm", "Kiểu", "Mô tả", "Nguồn dữ liệu", "Model dùng"],
                rows, [6, 30, 22, 16, 70, 28, 14])

    # ---- sheet 3: labels
    ws = wb.create_sheet("Nhãn huấn luyện")
    write_table(ws, ["Model", "Tên nhãn (code)", "Ý nghĩa", "Ai được đưa vào huấn luyện"],
                LABELS, [10, 30, 70, 40])

    # ---- sheet 0: overview (inserted first)
    ov = wb.create_sheet("Tổng quan", 0)
    ov.append(["Model", "Đơn vị dữ liệu", "Số biến đầu vào", "Đầu ra", "Sheet chi tiết"])
    for c in ov[1]:
        c.fill, c.font, c.alignment, c.border = HEAD_FILL, HEAD_FONT, WRAP, BORDER
    overview = [
        ("M1 Hoàn thành học phần", "SV × học phần × mốc", len(COURSE_FEATURES), "Xác suất hoàn thành", "HP - M1 M2 M3"),
        ("M2 Đạt học phần", "SV × học phần đã HT × mốc", len(COURSE_FEATURES), "Xác suất đạt có điều kiện", "HP - M1 M2 M3"),
        ("M3 Điểm cuối kỳ", "SV × học phần đã HT × mốc", len(COURSE_FEATURES), "Q10, Q50, Q90 (thang 10)", "HP - M1 M2 M3"),
        ("M4 Hoàn thành kế hoạch", "SV × học kỳ × mốc", len(TERM_FEATURES), "Xác suất đạt tín chỉ kế hoạch", "HK - M4"),
    ]
    for r in overview:
        ov.append(list(r))
    for row in ov.iter_rows(min_row=2):
        for c in row:
            c.alignment, c.border = WRAP, BORDER
    for col, w in zip("ABCDE", [28, 30, 18, 32, 20]):
        ov.column_dimensions[col].width = w
    ov.append([])
    ov.append(["Ghi chú"])
    ov.cell(row=ov.max_row, column=1).font = Font(bold=True)
    notes = [
        "Dữ liệu hiện tại là dữ liệu mô phỏng; tên biến và kiểu khớp với mã nguồn (ueh_trajectory/features.py).",
        "M1, M2, M3 dùng chung một bộ biến đầu vào; M2 và M3 chỉ học trên các học phần đã hoàn thành.",
        "Mã sinh viên (student_id_hash) và mã lớp (section_id) không là biến đầu vào.",
        "M4 dùng tổng hợp từ dự báo của M1–M3 (out-of-fold khi huấn luyện), không tự học lại từng học phần.",
    ]
    for n in notes:
        ov.append([n])

    out = ROOT / "docs" / "UEH_C112_Dau_vao_mo_hinh.xlsx"
    wb.save(out)
    print("wrote", out, "| course features:", len(COURSE_FEATURES), "| term features:", len(TERM_FEATURES))


if __name__ == "__main__":
    main()
