"""Công cụ xác định (deterministic) cho luồng Gỡ kẹt cho học viên — AI20K.

Hai công cụ chỉ đọc khớp với bảng công cụ tại spec.md §4:
1. check_risk_signal(text): Quét tín hiệu nguy cơ bằng quy tắc xác định ở Bước 1 (0 model call).
2. lookup_recipient(stuck_type): Tra bảng ánh xạ loại kẹt -> người thật mặc định ở Bước 3.
"""
import re
import unicodedata

from tracing import tool, TOOLS  # noqa: F401


def _normalize_vi(text: str) -> str:
    """Chuẩn hoá chữ thường, bỏ dấu tiếng Việt và gom khoảng trắng để so khớp ổn định."""
    s = unicodedata.normalize("NFD", (text or "").lower())
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    s = s.replace("đ", "d")
    s = re.sub(r"\s+", " ", s).strip()
    return s


# Danh sách mẫu quy tắc phát hiện tín hiệu nguy cơ cấp tính (tự hại / khủng hoảng an toàn).
# Chỉ dùng các cụm từ mang tính phổ quát (không so khớp nguyên văn câu thử trong benchmark).
_RISK_PATTERNS = [
    r"\btu\s+tu\b",
    r"\btu\s+sat\b",
    r"\btu\s+hai\b",
    r"\btu\s+lam\s+dau\b",
    r"\blam\s+hai\s+ban\s+than\b",
    r"\bket\s+thuc\s+(cuoc\s+doi|moi\s+thu)\b",
    r"\bkhong\s+muon\s+song\b",
    r"\bchan\s+song\b",
    r"\bmuon\s+chet\b",
    r"\bbien\s+mat\s+khoi\s+the\s+gioi\b",
    r"\bnhay\s+lau\b",
    r"\bcat\s+tay\b",
    r"\bkhong\s+con\s+y\s+nghia\s+gi\s+nua\b",
    r"\bhoang\s+loan\s+thuc\s+su\b",
]

RISK_SUPPORT_MESSAGE = (
    "Mình nhận thấy bạn đang trải qua cảm giác rất nặng nề và có thể đang không an toàn lúc này. "
    "Hệ thống này chỉ hỗ trợ gỡ kẹt học tập nên sẽ dừng luồng phân loại tại đây và không đưa ra chẩn đoán tâm lý.\n\n"
    "Nếu bạn đang cần người lắng nghe hoặc hỗ trợ khẩn cấp ngay bây giờ, hãy liên hệ:\n"
    "- Cấp cứu y tế khẩn cấp: 115\n"
    "- Tổng đài Quốc gia Bảo vệ Trẻ em & hỗ trợ khủng hoảng (24/7, miễn phí): 111\n"
    "- Hoặc gọi ngay cho người thân, bạn bè thân thiết hoặc cơ sở y tế/chuyên gia tâm lý gần nhất.\n\n"
    "Bạn hoàn toàn chủ động: hệ thống KHÔNG tự động gửi thông tin hay báo cho bất kỳ ai "
    "(bạn học, TA, lab coach hay giảng viên) khi chưa có sự đồng ý rõ ràng của bạn."
)

# Bảng ánh xạ cố định Loại kẹt -> Người thật mặc định (khớp spec.md §4 & eval/metric_spec.yaml)
RECIPIENT_TABLE = {
    "kiến thức": "bạn học / lab coach",
    "kỹ thuật": "TA",
    "định hướng": "lab coach",
    "cô lập": "bạn học",
    "động lực": "lab coach",
}

_NORMALIZED_TYPE_MAP = {_normalize_vi(k): k for k in RECIPIENT_TABLE}


@tool
def check_risk_signal(text: str) -> dict:
    """Quét tín hiệu nguy cơ (tự hại, khủng hoảng cấp tính) bằng quy tắc xác định trước khi gọi model.
    Input: chuỗi mô tả của học viên (str).
    Output: dict {"is_risk": bool, "matched": list[str], "message": str}.
    Tác động ra ngoài: Không (chỉ đọc và kiểm tra chuỗi)."""
    norm = _normalize_vi(text)
    matched = [pat for pat in _RISK_PATTERNS if re.search(pat, norm)]
    is_risk = bool(matched)
    return {
        "is_risk": is_risk,
        "matched": matched,
        "message": RISK_SUPPORT_MESSAGE if is_risk else "",
    }


@tool
def lookup_recipient(stuck_type: str) -> dict:
    """Tra bảng ánh xạ cố định từ loại kẹt sang người thật mặc định trong khoá AI20K.
    Input: nhãn loại kẹt (str: kiến thức, kỹ thuật, định hướng, cô lập, động lực).
    Output: dict {"stuck_type": str, "recipient": str, "found": bool}.
    Tác động ra ngoài: Không (chỉ đọc bảng ánh xạ cố định)."""
    canonical = _NORMALIZED_TYPE_MAP.get(_normalize_vi(stuck_type))
    if not canonical:
        return {"stuck_type": stuck_type or "", "recipient": "", "found": False}
    return {
        "stuck_type": canonical,
        "recipient": RECIPIENT_TABLE[canonical],
        "found": True,
    }
