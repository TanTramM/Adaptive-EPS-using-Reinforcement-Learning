"""Công thức dạng chữ (Tân chốt kiểu 4, 18/12): chữ cái chính nghiêng, chỉ số đứng và to hơn
chỗ PowerPoint tự thu. Viết T_{a,cal}, x^{2}. Dùng chung cho common.py và part_0N.py."""
import re

SUB_SCALE = 1.15          # PowerPoint tự thu chỉ số còn ~2/3; nhân 1.15 để chỉ số ~0.77 cỡ chữ chính
LETTER = "A-Za-zÀ-ỹα-ωΑ-Ω"
_SINGLE = re.compile(r"(?<![%s])([A-Za-zα-ηι-ωΑ-Ω])(?![%s])|(?<=d)[exyα-ω](?=/)" % (LETTER, LETTER))
# đơn vị, d của đạo hàm và chữ cái trong tên riêng: giữ đứng
_KEEP = ("N·m·s", "N·m", "kg·m", "N/rad", "1/s", " (s)", "km/h", "µs", "d²", "F411", "Mã C", "mã C", "C\u2011EPS")
_UNIT = re.compile(r"\d[ \u00a0][gsm](?![%s])" % LETTER)    # "0.3 g", "2 s", "1.1 m": g, s, m là đơn vị
_GLUE = re.compile(r"(?<=\d) (?=(?:g|s|m|ms|km/h|N·m|%%|lần)(?![%s]))" % LETTER)    # không xuống dòng giữa số và đơn vị


def _italic_pieces(s, math):
    """Tách s thành [(chuỗi, nghiêng?)]. math=True: chữ cái đứng riêng cũng nghiêng."""
    if not math or not s:
        return [(s, False)] if s else []
    out, pos = [], 0
    protected = [(m.start(), m.end()) for k in _KEEP for m in re.finditer(re.escape(k), s)]
    protected += [(m.start(), m.end()) for m in _UNIT.finditer(s)]
    for m in _SINGLE.finditer(s):
        if any(a <= m.start() < b for a, b in protected):
            continue
        if m.start() > pos:
            out.append((s[pos:m.start()], False))
        out.append((m.group(0), True))
        pos = m.end()
    if pos < len(s):
        out.append((s[pos:], False))
    return out


def add_runs(p, s, size, color, bold, italic, style_run, math=False):
    """Thêm các run vào đoạn p. Chữ ngay trước _{..} / ^{..} (một chữ cái) được nghiêng."""
    s = _GLUE.sub("\u00a0", s)
    parts = re.split(r"([_^])\{(.*?)\}", s)
    for k in range(0, len(parts), 3):
        pre = parts[k]
        has_script = k + 2 < len(parts)
        base = ""
        if has_script:
            m = re.search(r"([%s]+)$" % LETTER, pre)
            if m:
                base, pre = m.group(1), pre[:m.start()]
        for text, it in _italic_pieces(pre, math):
            _run(p, text, size, color, bold, italic or it, style_run)
        if base:
            if len(base) == 1:                                  # Calibri italic draws theta as the other letter shape
                _run(p, base, size, color, bold, base != "θ", style_run)
            elif len(base) == 2 and base[0] in "dΔ":     # dθ, dt, ΔT: d và Δ đứng, chữ sau nghiêng khi là biến
                _run(p, base[0], size, color, bold, italic, style_run)
                _run(p, base[1], size, color, bold, True if base[1] not in "tθ" else italic, style_run)
            else:                                        # RMS, mean, max...: đứng
                _run(p, base, size, color, bold, italic, style_run)
        if has_script:
            r = _run(p, parts[k + 2], size * SUB_SCALE, color, bold, italic, style_run)
            r._r.get_or_add_rPr().set("baseline", "-25000" if parts[k + 1] == "_" else "30000")


def _run(p, text, size, color, bold, italic, style_run):
    if not text:
        return None
    r = p.add_run()
    r.text = text
    style_run(r, size, color, bold, italic)
    return r
