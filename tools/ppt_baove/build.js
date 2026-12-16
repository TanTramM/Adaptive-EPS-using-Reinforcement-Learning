const pptxgen = require("pptxgenjs");
const fs = require("fs");
const SKILL = fs.readdirSync("/root/.claude/skills/synced").map(d => "/root/.claude/skills/synced/" + d + "/pptx").find(p => fs.existsSync(p));
const { applyTheme } = require(SKILL + "/scripts/apply_theme.js");
const SIZES = JSON.parse(fs.readFileSync("/tmp/ppt/sizes.json", "utf8"));
const IMG = "/tmp/ppt/img/", EQ = "/tmp/ppt/eq/";
const OUT = process.argv[2] || "/tmp/ppt/BaoVe_LuanVan_TramMinhTan.pptx";

// ---------- theme ----------
const HEX = {
  ink: "1E2B37", petrol: "23415A", white: "FFFFFF", tint: "EEF2F5",
  map: "0072BD", pid: "D95319", mappid: "77AC30", red: "B03A2E", grey: "6B7A86", amber: "B7791F",
  line: "D3DBE2", tint2: "E4ECF2", ok: "3E7A1E"
};
const THEME = {
  name: "BaoVe CEPS",
  headFontFace: "Cambria",
  bodyFontFace: "Calibri",
  colors: {
    dk1: HEX.ink, lt1: HEX.white, dk2: HEX.petrol, lt2: HEX.tint,
    accent1: HEX.map, accent2: HEX.pid, accent3: HEX.mappid, accent4: HEX.red,
    accent5: HEX.grey, accent6: HEX.amber, hlink: HEX.map, folHlink: HEX.grey
  }
};

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = "Bù trợ lực cho C-EPS trong điều kiện mặt đường thay đổi";
pres.author = "Trầm Minh Tân";
const C = pres.SchemeColor;
const COL = { Map: C.accent1, PID: C.accent2, MapPID: C.accent3 };

// ---------- layouts ----------
pres.defineSlideMaster({
  title: "TITLE_DARK",
  background: { color: HEX.petrol },
  objects: [],
});
pres.defineSlideMaster({
  title: "CONTENT",
  background: { color: HEX.white },
  margin: [0.5, 0.5, 0.6, 0.5],
  objects: [
    { placeholder: { options: { name: "tag", type: "body", x: 0.5, y: 0.14, w: 9, h: 0.3, fontSize: 11, bold: true, color: C.accent5, charSpacing: 1, margin: 0, valign: "middle" }, text: "" } },
    { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.42, w: 12.33, h: 0.92, fontFace: "Cambria", fontSize: 24, bold: true, color: C.text2, margin: 0, valign: "middle", align: "left" }, text: "" } },
    { text: { text: "Trầm Minh Tân · Bảo vệ luận văn thạc sĩ · HCMUT", options: { x: 0.5, y: 7.08, w: 7, h: 0.28, fontSize: 10, color: C.accent5, margin: 0 } } },
  ],
  slideNumber: { x: 12.33, y: 7.06, w: 0.5, h: 0.3, fontSize: 10, color: C.accent5, align: "right" },
});

// ---------- helpers ----------
// rich text: _{sub}, ^{sup}, **bold**
function rt(str, base = {}) {
  const runs = [];
  const re = /(_\{[^}]*\}|\^\{[^}]*\}|\*\*[^*]+\*\*)/g;
  let last = 0, m;
  while ((m = re.exec(str)) !== null) {
    if (m.index > last) runs.push({ text: str.slice(last, m.index), options: { ...base } });
    const t = m[0];
    if (t.startsWith("_{")) runs.push({ text: t.slice(2, -1), options: { ...base, subscript: true } });
    else if (t.startsWith("^{")) runs.push({ text: t.slice(2, -1), options: { ...base, superscript: true } });
    else runs.push(...rt(t.slice(2, -2), { ...base, bold: true }));
    last = m.index + t.length;
  }
  if (last < str.length) runs.push({ text: str.slice(last), options: { ...base } });
  return runs.length ? runs : [{ text: "", options: base }];
}
let OBJ = 0;
const nm = (p) => `${p}_${++OBJ}`;

function newSlide(tag, title, section, notes) {
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
  s.addText(tag, { placeholder: "tag" });
  s.addText(rt(title), { placeholder: "title" });
  if (notes) s.addNotes(notes);
  return s;
}
function T(s, str, x, y, w, h, o = {}) {
  const base = { fontSize: o.fontSize || 16, color: o.color || C.text1, bold: o.bold, italic: o.italic, fontFace: o.fontFace };
  const lines = Array.isArray(str) ? str : [str];
  const runs = [];
  lines.forEach((ln, i) => {
    const r = rt(ln, base);
    r.forEach(run => {
      if (o.bullet) run.options.bullet = o.bullet === true ? { indent: 15 } : o.bullet;
      if (o.paraSpaceAfter !== undefined) run.options.paraSpaceAfter = o.paraSpaceAfter;
      else if (lines.length > 1) run.options.paraSpaceAfter = 6;
    });
    if (i < lines.length - 1) r[r.length - 1].options.breakLine = true;
    runs.push(...r);
  });
  s.addText(runs, { x, y, w, h, isTextBox: true, margin: o.margin !== undefined ? o.margin : 0.05, valign: o.valign || "top", align: o.align || "left", objectName: nm("text"), fit: "none", lineSpacingMultiple: o.lsm || 1.0 });
}
function card(s, x, y, w, h, fill = C.background2, o = {}) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: fill, transparency: o.transparency || 0 }, line: o.line ? { color: o.line, width: 1.25 } : { type: "none" }, objectName: nm("card") });
}
function badge(s, n, x, y, d = 0.46, fill = C.text2) {
  s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: fill }, line: { type: "none" }, objectName: nm("badge") });
  s.addText(String(n), { x, y, w: d, h: d, align: "center", valign: "middle", fontSize: d > 0.42 ? 16 : 13, bold: true, color: C.background1, margin: 0, isTextBox: true, objectName: nm("badgeText") });
}
function img(s, key, x, y, w, h, align = "center", valign = "top") {
  const p = IMG + key;
  const [pw, ph] = SIZES[p];
  const ar = pw / ph;
  let W = w, H = w / ar;
  if (H > h) { H = h; W = h * ar; }
  const X = align === "center" ? x + (w - W) / 2 : align === "right" ? x + w - W : x;
  const Y = valign === "middle" ? y + (h - H) / 2 : valign === "bottom" ? y + h - H : y;
  s.addImage({ path: p, x: X, y: Y, w: W, h: H, objectName: nm("fig"), altText: key });
  return { x: X, y: Y, w: W, h: H };
}
function eq(s, key, x, y, scale = 0.8, align = "left", boxW = 0) {
  const p = EQ + key + ".png";
  const [pw, ph] = SIZES[p];
  const W = pw / 300 * scale, H = ph / 300 * scale;
  const X = align === "center" ? x + (boxW - W) / 2 : x;
  s.addImage({ path: p, x: X, y, w: W, h: H, objectName: nm("eq"), altText: "công thức " + key });
  return { w: W, h: H };
}
function stat(s, big, label, x, y, w, h, color = C.text2, o = {}) {
  card(s, x, y, w, h, o.fill || C.background2);
  T(s, big, x + 0.2, y + 0.12, w - 0.4, o.bigH || 0.62, { fontSize: o.bigSize || 30, bold: true, color, fontFace: "Cambria", valign: "middle" });
  T(s, label, x + 0.2, y + 0.12 + (o.bigH || 0.62), w - 0.4, h - 0.24 - (o.bigH || 0.62), { fontSize: o.labelSize || 14, color: C.text1 });
}
function cell(text, o = {}) {
  return { text: rt(String(text), { fontSize: o.fontSize || 14, bold: o.bold, color: o.color || C.text1 }), options: { fill: o.fill ? { color: o.fill } : undefined, align: o.align || "center", valign: "middle", bold: o.bold, color: o.color || C.text1, fontSize: o.fontSize || 14 } };
}
function table(s, rows, x, y, w, colW, o = {}) {
  const fs = o.fontSize || 14;
  const data = rows.map((r, i) => r.map((c, j) => {
    if (c && typeof c === "object" && c.text !== undefined && c.options) return c;
    const head = i === 0 && !o.noHeader;
    return cell(c, { fontSize: fs, bold: head || (o.boldFirstCol && j === 0), color: head ? C.background1 : C.text1, fill: head ? (o.headFills ? o.headFills[j] : C.text2) : (o.zebra && i % 2 === 0 ? C.background2 : undefined), align: (j === 0 && o.leftFirst) ? "left" : (o.leftAll ? "left" : "center") });
  }));
  s.addTable(data, { x, y, w, colW, rowH: o.rowH || 0.42, border: { type: "solid", pt: 0.75, color: HEX.line }, fontFace: "Calibri", fontSize: fs, margin: o.margin || [0.04, 0.08, 0.04, 0.08], valign: "middle", objectName: nm("table") });
}
function arrowR(s, x, y, w = 0.3, h = 0.3, color = C.accent5) {
  s.addShape(pres.shapes.RIGHT_ARROW, { x, y, w, h, fill: { color }, line: { type: "none" }, objectName: nm("arrow") });
}
function caption(s, str, x, y, w, h = 0.3) { T(s, str, x, y, w, h, { fontSize: 11, color: C.accent5, italic: true }); }
const chartBase = (extra) => Object.assign({
  catAxisLabelFontFace: "+mn-lt", valAxisLabelFontFace: "+mn-lt", dataLabelFontFace: "+mn-lt", legendFontFace: "+mn-lt", titleFontFace: "+mn-lt",
  catAxisLabelFontSize: 12, valAxisLabelFontSize: 11, dataLabelFontSize: 10, legendFontSize: 12, titleFontSize: 14,
  catAxisLabelColor: HEX.ink, valAxisLabelColor: HEX.grey, titleColor: HEX.petrol, dataLabelColor: HEX.ink,
  valGridLine: { color: "E3E8EC", size: 0.75 }, catGridLine: { style: "none" },
  catAxisLineShow: true, valAxisLineShow: false,
}, extra);

// =====================================================================
// A. ĐẶT VẤN ĐỀ
// =====================================================================
pres.addSection({ title: "A. Đặt vấn đề" });
{
  const s = pres.addSlide({ masterName: "TITLE_DARK", sectionTitle: "A. Đặt vấn đề" });
  T(s, "LUẬN VĂN THẠC SĨ · NGÀNH KỸ THUẬT CƠ ĐIỆN TỬ", 0.7, 0.75, 7.0, 0.35, { fontSize: 13, bold: true, color: "B9CBD8" });
  T(s, "Bù trợ lực cho hệ thống trợ lực điện cột lái (C-EPS) trong điều kiện mặt đường thay đổi", 0.7, 1.35, 6.9, 2.6, { fontSize: 34, bold: true, color: C.background1, fontFace: "Cambria", lsm: 1.05 });
  T(s, "Giữ bản đồ trợ lực sẵn có, mắc song song một nhánh PID bám mô-men lái mục tiêu", 0.7, 4.05, 6.6, 0.8, { fontSize: 17, italic: true, color: "D6E2EA" });
  T(s, ["Học viên: **Trầm Minh Tân**", "Giảng viên hướng dẫn: **TS. Phùng Thanh Huy**", "Trường Đại học Bách Khoa – ĐHQG-HCM · 12/2026"], 0.7, 5.25, 6.6, 1.3, { fontSize: 15, color: C.background1, paraSpaceAfter: 4 });
  s.addShape(pres.shapes.RECTANGLE, { x: 7.95, y: 0.95, w: 4.75, h: 3.56, fill: { color: HEX.white }, line: { type: "none" }, objectName: "photoFrame" });
  img(s, "H1_1.jpg", 8.0, 1.0, 4.65, 3.46);
  T(s, "Cụm cột lái trợ lực điện (Hình 1.1). Ảnh gốc: Samf4u, Wikimedia Commons, CC BY-SA 4.0", 7.95, 4.6, 4.75, 0.5, { fontSize: 10, color: "B9CBD8", italic: true });
  s.addNotes("Kính chào Hội đồng. Em là Trầm Minh Tân, học viên ngành Kỹ thuật Cơ điện tử, xin trình bày luận văn: Bù trợ lực cho hệ thống trợ lực điện cột lái trong điều kiện mặt đường thay đổi, do TS. Phùng Thanh Huy hướng dẫn. Phần lớn thời gian em dành cho mô hình, thuật toán, cách chọn tham số và kết quả đánh giá.");
}
{
  const s = newSlide("A · ĐẶT VẤN ĐỀ VÀ MỤC TIÊU", "Trên đường trơn, bản đồ trợ lực vẫn cấp mức như đường khô nên vô-lăng nhẹ bất thường", "A. Đặt vấn đề",
    "Hơn 77 % va chạm liên quan thời tiết xảy ra khi trời mưa hoặc mưa phùn (FHWA [9]). ECU tra bản đồ theo mô-men thanh xoắn và vận tốc, không biết mặt đường. Khi mu giảm, mô-men phản lực giảm, bản đồ chỉ bù một phần, nên vô-lăng nhẹ đi: đó là trợ lực thừa. Các hướng trước: hiệu chỉnh theo mặt đường thì cần ước lượng mu; phản hồi mô-men lái thì hoặc bám chính đầu ra bản đồ [3], hoặc thay hẳn bản đồ [7,8]. Luận văn giữ bản đồ và mắc song song nhánh PID (MapPID), so với Map và PID trên cùng mô hình, cùng quy trình chọn tham số. Chỉ tiêu đạt: |eps_w| ≤ 10 % ở các đoạn giữ cua khi mu giảm, không dùng mu. Mốc 10 % lấy từ JND của Deborne [21]: 14.8 % ở 1 N·m, 11.2 % ở 3 N·m, 10.2 % ở 5 N·m. Chuyển: để thấy vì sao mu làm vô-lăng nhẹ đi, em đi qua mô hình hệ thống.");
  const cols = [
    ["Vấn đề", ["ECU tra bản đồ trợ lực theo T_{s} và v, không có thông tin mặt đường", "μ giảm thì mô-men phản lực T_{r} giảm, bản đồ chỉ bù một phần", "Vô-lăng nhẹ bất thường: **trợ lực thừa**"]],
    ["Khoảng trống", ["Hiệu chỉnh theo mặt đường [1, 10, 11, 13]: cần ước lượng μ", "Phản hồi mô-men lái [3, 7, 8]: bám đầu ra bản đồ, hoặc bỏ hẳn bản đồ", "Chưa có so sánh đồng bộ ba cấu trúc trên lốp phi tuyến"]],
    ["Mục tiêu", ["**MapPID**: mắc song song nhánh PID với bản đồ sẵn có", "So với Map và PID trên cùng mô hình, cùng quy trình chọn tham số", "Mô phỏng, đối chiếu dữ liệu xe thật, chạy trên vi điều khiển"]],
  ];
  const w = (12.33 - 0.7) / 3;
  cols.forEach((c, i) => {
    const x = 0.5 + i * (w + 0.35);
    card(s, x, 1.55, w, 3.95);
    badge(s, i + 1, x + 0.25, 1.75);
    T(s, c[0], x + 0.85, 1.73, w - 1.0, 0.5, { fontSize: 19, bold: true, color: C.text2, fontFace: "Cambria", valign: "middle" });
    T(s, c[1], x + 0.25, 2.45, w - 0.45, 2.95, { fontSize: 15, bullet: true, paraSpaceAfter: 10 });
  });
  card(s, 0.5, 5.8, 12.33, 1.05, C.background1, { line: HEX.petrol });
  T(s, "≤ 10 %", 0.7, 5.88, 2.0, 0.9, { fontSize: 32, bold: true, color: C.accent3, fontFace: "Cambria", valign: "middle" });
  T(s, ["**Chỉ tiêu đạt:** |ε_{w}| ≤ 10 % ở các đoạn giữ cua khi μ giảm, và không dùng thông tin μ.", "Mốc lấy từ ngưỡng phân biệt JND (Just Noticeable Difference) đo trên vô-lăng [21]: 10.2 đến 18 % tùy mức mô-men."], 2.75, 5.9, 9.9, 0.9, { fontSize: 15, valign: "middle", paraSpaceAfter: 2 });
}

// =====================================================================
// B. MÔ HÌNH HÓA
// =====================================================================
pres.addSection({ title: "B. Mô hình hóa" });
{
  const s = newSlide("B · MÔ HÌNH HÓA HỆ THỐNG", "μ không đo được, chỉ tác động vào khối lốp và lên tay lái qua mô-men phản lực T_{r}", "B. Mô hình hóa",
    "Em đi theo dòng nhân quả trên Hình 3.1. (1) Góc vô-lăng theta1 là đầu vào cho trước. (2) Thanh xoắn bị xoắn, sinh mô-men thanh xoắn T_s = K(theta1 − theta2): đây là mô-men người lái cảm nhận và cũng là tín hiệu ECU đo. (3) Trục lái dưới quay theta2, bánh trước bẻ delta_f = theta2/16. (4) Lốp có góc trượt, sinh lực ngang; xe quay vòng sinh a_y và gamma. (5) Lực ngang nhân cánh tay đòn tạo T_r đẩy ngược lên cột lái. (6) ECU đo T_s, v, a_y và cấp T_a. Hệ có 4 biến trạng thái theta2, theta2_dot, beta, gamma. Đầu vào là góc vô-lăng chứ không phải lực tay, vì nếu đặt lực tay thì T_s xác lập luôn bằng lực tay, không phụ thuộc trợ lực, và hiện tượng trợ lực thừa sẽ không nhìn thấy được. Đổi lại, mô hình chưa có phản xạ của người lái. Xuyên suốt phần này em dùng một điểm làm việc: 60 km/h, 0.3 g.");
  img(s, "H3_1.png", 0.5, 1.45, 12.33, 4.15);
  const steps = ["Góc vô-lăng θ_{1} đặt trước", "Thanh xoắn: T_{s} = K(θ_{1} − θ_{2})", "Bánh trước: δ_{f} = θ_{2} / 16", "Lốp: góc trượt α_{f} → lực ngang F_{yf}", "F_{yf} × cánh tay đòn → T_{r}", "ECU đo T_{s}, v, a_{y} → cấp T_{a}"];
  const w = (12.33 - 5 * 0.15) / 6;
  steps.forEach((t, i) => {
    const x = 0.5 + i * (w + 0.15);
    card(s, x, 5.75, w, 1.1, i === 3 ? C.background2 : C.background2, i === 3 ? { line: HEX.amber } : {});
    badge(s, i + 1, x + 0.1, 5.85, 0.38, i === 3 ? C.accent6 : C.text2);
    T(s, t, x + 0.52, 5.8, w - 0.58, 1.0, { fontSize: 14, valign: "middle" });
  });
}
{
  const s = newSlide("B · MÔ HÌNH HÓA · CỘT LÁI", "Cột lái: ở trạng thái đứng yên T_{s} = T_{r} − T_{a}, trợ lực càng nhiều thì tay lái càng nhẹ", "B. Mô hình hóa",
    "Phương trình (3.1) là cân bằng mô-men trên trục lái dưới: mô-men tay lái T_s, mô-men động cơ T_a, trừ mô-men phản lực mặt đường T_r, trừ cản nhớt và ma sát khô. Ma sát khô làm trơn bằng tanh với c = 100 s/rad để bộ giải ổn định; số hạng này lát nữa giải thích phần lớn sai lệch của Map. Ba ví dụ: K = 143.24 N·m/rad nên T_s = 2.8 N·m chỉ làm thanh xoắn xoắn khoảng 1.1 độ. Ở 60 km/h, 0.3 g, đường khô, T_r = 7.64 N·m; muốn người lái chỉ cảm nhận 2.80 N·m thì động cơ phải cấp 4.84 N·m. Chu kỳ riêng 0.174 s, tỉ số cản chỉ 0.17: cột lái tắt dần chậm, dễ dao động, nên Map cần khâu bù sớm pha. Thông số cột lái lấy từ nhận dạng trên xe thật của Lee và cộng sự [2].");
  img(s, "H2_1.png", 0.5, 1.45, 3.5, 5.0);
  caption(s, "Hình 2.1: sơ đồ cơ khí cột lái", 0.5, 6.5, 3.5);
  card(s, 4.35, 1.45, 8.48, 0.75, C.background2);
  eq(s, "col", 4.35, 1.6, 0.95, "center", 8.48);
  const rows = [["Số hạng", "Ý nghĩa", "Giá trị"],
    ["T_{s}", "mô-men tay lái (thanh xoắn), ECU đo được", "—"],
    ["T_{a}", "mô-men trợ lực của động cơ", "≤ T_{a,max}(v)"],
    ["T_{r}", "mô-men phản lực từ mặt đường", "từ mô hình lốp"],
    ["C_{col}·dθ_{2}/dt", "cản nhớt", "1.35 N·m·s/rad"],
    ["T_{f}·tanh(c·dθ_{2}/dt)", "ma sát khô bánh răng [2]", "T_{f} = 2 N·m, c = 100"]];
  table(s, rows, 4.35, 2.4, 8.48, [2.4, 3.83, 2.25], { rowH: 0.36, leftFirst: true });
  const w = (8.48 - 0.6) / 3;
  stat(s, "≈ 1.1°", "thanh xoắn xoắn khi T_{s} = 2.8 N·m (K = 143.24 N·m/rad)", 4.35, 4.85, w, 1.95);
  stat(s, "4.84 N·m", "trợ lực cần ở 60 km/h, 0.3 g: 7.64 − 2.80, từ T_{s} = T_{r} − T_{a}", 4.35 + w + 0.3, 4.85, w, 1.95, C.accent6);
  stat(s, "ζ = 0.17", "tỉ số cản, chu kỳ riêng 0.174 s: dễ dao động, cần khâu bù", 4.35 + 2 * (w + 0.3), 4.85, w, 1.95, C.accent4);
}
{
  const s = newSlide("B · MÔ HÌNH HÓA · LỐP", "Ở cùng gia tốc ngang, μ giảm làm vệt lốp co lại nên T_{r} giảm, dù lực ngang không đổi", "B. Mô hình hóa",
    "Đây là chỗ μ đi lên tay lái. Lực ngang theo Magic Formula có đỉnh D = μF_z. Vệt lốp t_p (3.2) có μ ở mẫu số, nên μ càng nhỏ thì t_p co càng nhanh khi góc trượt tăng. T_r = (e_c + t_p)F_yf / n_st. Ví dụ 60 km/h, 0.3 g: cân bằng quay vòng cố định F_yf = 2729 N cho mọi μ. Ở μ = 0.35, lốp đã dùng tới 86 % khả năng bám (2729/3184), góc trượt tăng từ 1.00 lên 1.28 độ, vệt lốp co từ 21.8 xuống 15.7 mm, cánh tay đòn ngắn lại nên T_r giảm 13.7 %, từ 7.64 xuống 6.59 N·m. So sánh: ở 0.1 g, T_r gần như không đổi (2.67, 2.63, 2.59) vì lốp còn xa giới hạn bám, nên trợ lực thừa rõ khi cua mạnh. Cơ chế thứ hai: khi giữ nguyên góc lái (kịch bản SLIP), đỉnh μF_z giảm nên lực ngang, a_y và T_ref cùng giảm. Rút gọn: bỏ chuyển tải, camber, trượt dọc; C = 1.3, E = −1 là bộ minh họa của Pacejka [18]; t_0, e_c tự chọn nên có phân tích độ nhạy ở mục 4.8. Lưu ý: các số góc trượt, vệt lốp và hàng μ = 0.5 là tính thêm từ phương trình luận văn; 7.64, 6.59, 2.67 có trong luận văn.");
  img(s, "H2_3.png", 0.5, 1.45, 5.9, 3.17, "left");
  caption(s, "Hình 2.3: vệt lốp co lại khi góc trượt lớn", 0.5, 4.62, 5.9);
  eq(s, "tp", 0.5, 5.0, 0.78);
  eq(s, "tr", 4.25, 5.02, 0.78);
  T(s, "C_{αf} = 160 000 N/rad, t_{0} = 25 mm, e_{c} = 23 mm, n_{st} = 16. μ nằm ở mẫu số: μ càng nhỏ, t_{p} co càng nhanh.", 0.5, 5.85, 5.9, 0.95, { fontSize: 14 });
  T(s, "Ví dụ: 60 km/h, 0.3 g → F_{yf} = 2729 N với mọi μ", 6.75, 1.45, 6.08, 0.4, { fontSize: 16, bold: true, color: C.text2 });
  const hi = (t) => ({ text: rt(t, { fontSize: 14, bold: true, color: C.accent4 }), options: { align: "center", valign: "middle" } });
  table(s, [["μ", "μF_{zf} (N)", "α_{f}", "t_{p} (mm)", "T_{r} (N·m)"],
    ["0.8 (khô)", "7278", "1.00°", "21.8", "7.64"],
    ["0.5", "4549", "1.06°", "19.6", "7.26"],
    ["0.35", "3184", "1.28°", hi("15.7"), hi("6.59")]], 6.75, 1.95, 6.08, [1.2, 1.3, 1.0, 1.2, 1.38], { rowH: 0.42 });
  card(s, 6.75, 3.85, 6.08, 0.75, C.background1, { line: HEX.amber });
  T(s, "T_{r} giảm **13.7 %** chỉ vì vệt lốp co lại (21.8 → 15.7 mm)", 6.95, 3.9, 5.7, 0.65, { fontSize: 16, valign: "middle" });
  const w = (6.08 - 0.3) / 2;
  card(s, 6.75, 4.85, w, 1.95); card(s, 6.75 + w + 0.3, 4.85, w, 1.95);
  T(s, "Cua nhẹ 0.1 g", 6.95, 4.95, w - 0.4, 0.4, { fontSize: 16, bold: true, color: C.text2 });
  T(s, "T_{r} = 2.67 / 2.63 / 2.59 N·m: gần như không đổi. Trợ lực thừa rõ khi cua mạnh.", 6.95, 5.38, w - 0.4, 1.35, { fontSize: 14 });
  T(s, "Giữ nguyên góc lái", 6.95 + w + 0.3, 4.95, w - 0.4, 0.4, { fontSize: 16, bold: true, color: C.text2 });
  T(s, "Đỉnh μF_{z} giảm nên F_{y}, a_{y} và T_{ref} cùng giảm (kịch bản SLIP).", 6.95 + w + 0.3, 5.38, w - 0.4, 1.35, { fontSize: 14 });
}
{
  const s = newSlide("B · MÔ HÌNH HÓA · THÂN XE, ĐỘNG CƠ, CẢM BIẾN", "Thân xe, động cơ và cảm biến được mô hình hóa để nhiễu đo đi vào vòng kín như trên xe thật", "B. Mô hình hóa",
    "Thân xe dùng mô hình xe đạp hai trạng thái beta, gamma với lực lốp phi tuyến; tải tĩnh cầu trước 9097 N, cầu sau 6334 N (xe 1573 kg theo Rajamani [17]); hợp lệ khi góc bánh và góc trượt hông không quá 10 độ, a_y không quá 0.4 g. Động cơ là khâu quán tính bậc nhất 1.592 ms (băng thông 100 Hz theo [2]). Cảm biến có nhiễu Gauss, lượng tử hóa và giữ mẫu: T_s 0.01 N·m mỗi 1 ms, v 1 km/h mỗi 10 ms, a_y 0.01 g mỗi 10 ms. Vì sao cần cảm biến: nhiễu T_s khoảng 0.01 N·m đi vào bộ điều khiển; bộ nào độ lợi cao thì T_a rung nhiều hơn. Đó chính là chỉ tiêu độ ồn S, và là lý do bản đồ có vùng chết 0.3 N·m. Nói thẳng: bộ thông số tổng hợp từ [2], [17], [18] và vài giá trị em chọn, không thuộc một xe cụ thể, nên kết quả định lượng chỉ gắn với mô hình này.");
  const w = (12.33 - 0.7) / 3;
  const xs = [0.5, 0.5 + w + 0.35, 0.5 + 2 * (w + 0.35)];
  const heads = ["Thân xe: mô hình xe đạp", "Động cơ trợ lực", "Chuỗi cảm biến"];
  xs.forEach((x, i) => { card(s, x, 1.5, w, 4.05); badge(s, i + 1, x + 0.25, 1.68); T(s, heads[i], x + 0.85, 1.66, w - 1.0, 0.5, { fontSize: 18, bold: true, color: C.text2, fontFace: "Cambria", valign: "middle" }); });
  eq(s, "ay", xs[0] + 0.3, 2.35, 0.7); eq(s, "beta", xs[0] + 0.3, 2.8, 0.7); eq(s, "gam", xs[0] + 0.3, 3.25, 0.7);
  T(s, ["F_{zf} = 9097 N, F_{zr} = 6334 N (m = 1573 kg [17])", "Hợp lệ: |δ_{f}|, |β| ≤ 10°, a_{y} ≤ 0.4 g"], xs[0] + 0.25, 3.8, w - 0.45, 1.65, { fontSize: 14, bullet: true });
  eq(s, "motor", xs[1] + 0.3, 2.4, 0.8);
  T(s, ["τ_{m} = 1.592 ms (băng thông 100 Hz [2])", "Độ lợi tĩnh bằng 1", "Giới hạn lệnh bằng T_{a,max}(v), chung cho ba bộ"], xs[1] + 0.25, 3.05, w - 0.45, 2.4, { fontSize: 14, bullet: true });
  eq(s, "sensor", xs[2] + 0.3, 2.3, 0.66);
  table(s, [["Tín hiệu", "Δ = σ", "Chu kỳ"], ["T_{s}", "0.01 N·m", "1 ms"], ["v", "1 km/h", "10 ms"], ["a_{y}", "0.01 g", "10 ms"]], xs[2] + 0.25, 3.05, w - 0.5, [1.05, 1.3, w - 0.5 - 2.35], { rowH: 0.38 });
  T(s, "Nhiễu Gauss + lượng tử hóa + giữ mẫu", xs[2] + 0.25, 4.7, w - 0.45, 0.6, { fontSize: 14, italic: true, color: C.accent5 });
  card(s, 0.5, 5.8, 12.33, 1.05, C.background1, { line: HEX.petrol });
  T(s, ["**Vì sao cần cảm biến:** nhiễu T_{s} ≈ 0.01 N·m đi vào bộ điều khiển; độ lợi càng cao thì T_{a} càng rung. Đó là chỉ tiêu độ ồn S và lý do bản đồ có vùng chết 0.3 N·m.", "Bộ thông số tổng hợp từ [2], [17], [18] và vài giá trị tự chọn, không thuộc một xe cụ thể."], 0.7, 5.85, 11.95, 0.95, { fontSize: 14, valign: "middle", paraSpaceAfter: 2 });
}
{
  const s = newSlide("B · MÔ HÌNH HÓA · MỤC TIÊU VÀ GIỚI HẠN", "Cả ba bộ dùng chung mô-men lái mục tiêu T_{ref}(v, a_{y}) và giới hạn trợ lực T_{a,max}(v)", "B. Mô hình hóa",
    "T_ref lấy từ bảng mô-men vô-lăng ưa thích của Li và Xia [13], chỉ cần v và a_y có sẵn trên xe. Luận văn bổ sung: điểm 0 tại a_y = 0, nội suy PCHIP thành bảng 17×17, đối xứng lẻ, kẹp ngoài dải. T_ref dùng cho ba việc: dựng bản đồ, làm giá trị đặt cho phản hồi và chấm điểm. Giới hạn trợ lực bằng nhu cầu lớn nhất trên đường khô cộng T_f: lớn nhất 9.8 N·m ở 30 km/h, 8.5 N·m ở 100 km/h, 5.7 N·m ở 20 km/h; mức này suy từ mô hình, không phải động cơ thật. Ví dụ: ở 60 km/h, a_y từ 0.1 lên 0.3 g thì mục tiêu chỉ tăng 2.1 lên 2.8 N·m, trong khi T_r tăng 2.67 lên 7.64 N·m. Phần chênh là trợ lực bộ điều khiển phải cấp, và dẫn sang slide bản đồ.");
  T(s, "Mô-men vô-lăng ưa thích (N·m), Li và Xia [13], Bảng 2.1", 0.5, 1.45, 5.9, 0.4, { fontSize: 15, bold: true, color: C.text2 });
  const vals = [[1.0, 1.7, 2.1, 2.3, 2.6], [1.5, 2.0, 2.4, 2.8, 3.0], [1.6, 2.3, 2.8, 3.1, 3.3], [1.8, 2.4, 2.9, 3.3, 3.4]];
  const shade = (v) => { const t = (v - 1.0) / 2.4; const a = [0xE6, 0xEE, 0xF3], b = [0x23, 0x41, 0x5A]; return a.map((c, i) => Math.round(c + (b[i] - c) * t).toString(16).padStart(2, "0")).join("").toUpperCase(); };
  const rows = [["a_{y} \\ v", "20", "40", "60", "80", "100 km/h"]];
  ["0.1 g", "0.2 g", "0.3 g", "0.4 g"].forEach((g, i) => rows.push([cell(g, { bold: true }), ...vals[i].map(v => ({ text: rt(v.toFixed(1), { fontSize: 15, bold: true, color: v > 2.2 ? C.background1 : C.text1 }), options: { fill: { color: shade(v) }, align: "center", valign: "middle" } }))]));
  table(s, rows, 0.5, 1.95, 5.9, [1.15, 0.9, 0.9, 0.9, 0.9, 1.15], { rowH: 0.5 });
  T(s, ["Thêm điểm 0 tại a_{y} = 0, nội suy PCHIP thành bảng 17 × 17", "Đối xứng lẻ khi đảo chiều lái, kẹp ngoài 20–100 km/h, 0–0.4 g", "Một mục tiêu cho ba việc: dựng bản đồ, giá trị đặt, chấm điểm"], 0.5, 4.6, 5.9, 2.2, { fontSize: 14, bullet: true });
  card(s, 6.75, 1.45, 6.08, 2.0, C.background2);
  eq(s, "tref", 6.75, 1.65, 0.78, "center", 6.08);
  eq(s, "tamax", 6.75, 2.45, 0.74, "center", 6.08);
  const w = (6.08 - 0.6) / 3;
  [["9.8", "N·m ở 30 km/h"], ["8.5", "N·m ở 100 km/h"], ["5.7", "N·m ở 20 km/h"]].forEach((a, i) => stat(s, a[0], a[1], 6.75 + i * (w + 0.3), 3.65, w, 1.2, C.text2, { bigSize: 26, bigH: 0.5 }));
  card(s, 6.75, 5.05, 6.08, 1.8, C.background1, { line: HEX.amber });
  T(s, ["**Ví dụ ở 60 km/h:** a_{y} tăng 0.1 → 0.3 g", "T_{ref} chỉ tăng 2.1 → 2.8 N·m, nhưng T_{r} tăng 2.67 → 7.64 N·m", "Phần chênh là trợ lực bộ điều khiển phải cấp"], 6.95, 5.15, 5.7, 1.6, { fontSize: 15, paraSpaceAfter: 4 });
}

// =====================================================================
// C. THUẬT TOÁN
// =====================================================================
pres.addSection({ title: "C. Thuật toán" });
{
  const s = newSlide("C · THUẬT TOÁN · MAP", "Map: bản đồ tính ngược từ đường khô, bị cắt độ dốc ở K_{max} và có khâu bù sớm – trễ pha", "C. Thuật toán",
    "Bản đồ dựng ba bước, minh họa ở 60 km/h trên Hình 3.3. Bước 1: tính ngược trên đường khô, T_s,cal = T_ref và T_a,cal = T_r − T_ref, chính là phép tính 7.64 − 2.80 = 4.84 N·m lúc nãy, lặp trên lưới 17 vận tốc. Bước 2: vùng chết 0.3 N·m (gấp 28.8 lần độ lệch chuẩn nhiễu) và trần độ dốc K_max, vì độ dốc bản đồ chính là độ lợi vòng kín. Độ dốc tự nhiên cần 7.87 đến 16.22, trần chọn được 6.77, nên ở 60 km/h, 0.4 g bản đồ chỉ cấp 5.46 thay vì 7.02 N·m (vùng cam trên hình). Bước 3: bảng tra hai chiều, đối xứng lẻ. Khâu bù: sớm pha (29.8 / 1.49 ms) giúp cột lái tỉ số cản 0.17 bớt dao động; trễ pha (35.6 / 93.6 ms) giảm khuếch đại nhiễu; cả hai có độ lợi tĩnh bằng 1 nên không đổi đặc tính tĩnh của bản đồ.");
  img(s, "H3_3.png", 0.5, 1.45, 5.7, 4.95, "left");
  caption(s, "Hình 3.3: dựng bản đồ ở 60 km/h; vùng cam là phần thiếu trợ lực", 0.5, 6.45, 5.9);
  const X = 6.6, W = 6.23;
  badge(s, 1, X, 1.5, 0.4); T(s, "Tính ngược trên đường khô (μ = 0.8)", X + 0.55, 1.47, W - 0.55, 0.45, { fontSize: 16, bold: true, color: C.text2, valign: "middle" });
  eq(s, "cal", X + 0.55, 1.98, 0.62);
  badge(s, 2, X, 2.5, 0.4); T(s, "Vùng chết 0.3 N·m và trần độ dốc K_{max}", X + 0.55, 2.47, W - 0.55, 0.45, { fontSize: 16, bold: true, color: C.text2, valign: "middle" });
  eq(s, "cap", X + 0.55, 2.98, 0.6);
  badge(s, 3, X, 3.5, 0.4); T(s, "Bảng tra 17 vận tốc × |T_{s}|, đối xứng lẻ", X + 0.55, 3.47, W - 0.55, 0.45, { fontSize: 16, bold: true, color: C.text2, valign: "middle" });
  card(s, X, 4.1, W, 1.15, C.background1, { line: HEX.amber });
  T(s, ["**K_{max} = 6.77** < độ dốc tự nhiên 7.87–16.22", "Ở 60 km/h, 0.4 g bản đồ cấp 5.46 thay vì 7.02 N·m"], X + 0.2, 4.15, W - 0.4, 1.05, { fontSize: 15, valign: "middle", paraSpaceAfter: 3 });
  card(s, X, 5.45, W, 1.4);
  T(s, "Khâu bù sớm – trễ pha", X + 0.2, 5.52, 3.0, 0.4, { fontSize: 15, bold: true, color: C.text2 });
  eq(s, "leadlag", X + 3.2, 5.55, 0.6);
  T(s, "Sớm pha 29.8 / 1.49 ms giảm dao động; trễ pha 35.6 / 93.6 ms giảm nhiễu; độ lợi tĩnh bằng 1", X + 0.2, 5.95, W - 0.4, 0.85, { fontSize: 14 });
}
{
  const s = newSlide("C · THUẬT TOÁN · GIỚI HẠN CỦA MAP", "Với bản đồ có trần độ dốc hữu hạn, khi μ giảm vô-lăng chắc chắn nhẹ đi", "C. Thuật toán",
    "Đây là slide then chốt. Lấy hiệu hai trạng thái cân bằng T_s + M(v, T_s) = T_r ở cùng v, a_y, ta được ΔT_s = ΔT_r / (1 + s̄), với s̄ là độ dốc trung bình của bản đồ, nằm giữa 0 và K_max. Vì K_max hữu hạn nên khi mặt đường trơn, T_s luôn giảm ít nhất ΔT_r/(1 + K_max): trợ lực thừa tất yếu xảy ra. Ví dụ 60 km/h, 0.3 g, μ 0.8 xuống 0.35: T_r giảm 1.047 N·m; bản đồ bù được 85 %; tay lái còn nhẹ đi 0.158 N·m, bằng 5.6 % mục tiêu. Muốn giảm thì phải tăng K_max, nhưng K_max là độ lợi vòng kín, vướng ổn định và nhiễu. Nếu phản hồi sai số qua một khâu tích phân thì sai lệch xác lập về 0 bất kể độ dốc bản đồ. Đó là lý do có PID và MapPID.");
  card(s, 0.5, 1.5, 6.1, 1.3);
  eq(s, "static", 0.5, 1.78, 1.0, "center", 6.1);
  T(s, "Ví dụ: 60 km/h, 0.3 g, μ từ 0.8 xuống 0.35", 0.5, 3.0, 6.1, 0.4, { fontSize: 16, bold: true, color: C.text2 });
  const bw = 1.75;
  const boxes = [["−1.047 N·m", "T_{r} giảm 13.7 %"], ["85 %", "phần bản đồ bù lại"], ["−5.6 %", "tay lái nhẹ đi 0.158 N·m"]];
  boxes.forEach((b, i) => {
    const x = 0.5 + i * (bw + 0.425);
    stat(s, b[0], b[1], x, 3.5, bw, 1.5, i === 2 ? C.accent4 : C.text2, { bigSize: 20, bigH: 0.5 });
    if (i < 2) arrowR(s, x + bw + 0.07, 4.1, 0.28, 0.3);
  });
  card(s, 0.5, 5.25, 6.1, 1.6, C.background1, { line: HEX.petrol });
  T(s, ["Tăng K_{max} thì vướng ổn định và khuếch đại nhiễu", "**Cần khâu tích phân:** sai lệch xác lập về 0 bất kể độ dốc bản đồ"], 0.7, 5.32, 5.7, 1.45, { fontSize: 15, bullet: true, valign: "middle", paraSpaceAfter: 6 });
  img(s, "H3_4.png", 6.95, 1.5, 5.88, 4.8);
  caption(s, "Hình 3.4: T_{s} xác lập của Map ở ba hệ số bám, 60 km/h", 6.95, 6.4, 5.88);
}
{
  const s = newSlide("C · THUẬT TOÁN · PID", "PID bám trực tiếp T_{ref}: khâu tích phân khử sai lệch xác lập nhưng phải tự tạo toàn bộ trợ lực", "C. Thuật toán",
    "PID bám trực tiếp mô-men lái mục tiêu, sai số e_T = T_s,m − T_ref. Ba cải tiến thực tế: vi phân chỉ lấy trên mô-men đo, không đạo hàm T_ref; lọc vi phân bậc nhất tau_f = T_d/N; chống bão hòa tính ngược với K_aw = 1/căn(T_i T_d). Chỉ bốn tham số chỉnh: K_p, T_i, T_d, N. Lý do chọn PID: đã có tiền lệ trong vòng mô-men EPS [3,7], gọn, ghép song song được. Nói thẳng: PID không phải bộ phản hồi tối ưu nhất, [7] cho thấy lead-lag tốt hơn PID; trọng tâm luận văn là cấu trúc ghép song song. Nhược điểm: ở xác lập khâu tích phân phải gánh toàn bộ trợ lực T_r − T_ref.");
  img(s, "H3_5.png", 0.5, 1.45, 8.3, 2.95, "left");
  card(s, 9.1, 1.45, 3.73, 2.9, C.background2);
  T(s, "4 tham số chỉnh", 9.3, 1.55, 3.4, 0.4, { fontSize: 16, bold: true, color: C.text2 });
  T(s, "K_{p}, T_{i}, T_{d}, N", 9.3, 2.0, 3.4, 0.7, { fontSize: 26, bold: true, color: C.accent2, fontFace: "Cambria" });
  T(s, ["K_{i} = K_{p} / T_{i}", "K_{d} = K_{p} T_{d}"], 9.3, 2.75, 3.4, 1.5, { fontSize: 15, paraSpaceAfter: 4 });
  eq(s, "pid", 0.5, 4.55, 0.7);
  eq(s, "kaw", 6.25, 4.65, 0.72);
  const w = (12.33 - 0.7) / 3;
  [["Vi phân chỉ trên T_{s,m}", "không đạo hàm T_{ref}, tránh giật khi mục tiêu đổi"], ["Lọc vi phân bậc nhất", "τ_{f} = T_{d} / N, giới hạn khuếch đại nhiễu"], ["Chống bão hòa tính ngược", "ΔT_{a} = T_{a,lim} − T_{a,cmd} đưa về khâu tích phân"]].forEach((c, i) => {
    const x = 0.5 + i * (w + 0.35);
    card(s, x, 5.4, w, 1.45); badge(s, i + 1, x + 0.2, 5.55, 0.4, C.accent2);
    T(s, c[0], x + 0.75, 5.5, w - 0.9, 0.45, { fontSize: 15, bold: true, valign: "middle" });
    T(s, c[1], x + 0.75, 5.95, w - 0.9, 0.85, { fontSize: 14 });
  });
}
{
  const s = newSlide("C · THUẬT TOÁN · MAPPID ĐỀ XUẤT", "MapPID giữ nguyên bản đồ và khâu bù; nhánh PID song song chỉ gánh phần bản đồ không làm được", "C. Thuật toán",
    "MapPID: lệnh trợ lực là tổng đầu ra bản đồ (giữ nguyên) và nhánh PID. Ở xác lập, khi vòng ổn định và động cơ không bão hòa, khâu tích phân chỉ dừng khi e_T = 0, và u_PID,ss = T_r(μ) − T_ref − M(v, T_ref). Ba trường hợp: trên đường khô, ở chỗ bản đồ khớp điểm hiệu chỉnh, u_PID,ss = 0, bản đồ gánh trợ lực nền. Khi μ giảm, u_PID,ss = T_r(μ) − T_r(0.8) < 0: nhánh PID rút bớt đúng lượng trợ lực thừa. Ở vùng bản đồ bị cắt dốc, u_PID,ss > 0: bù phần trợ lực bản đồ thiếu. So với PID độc lập (M = 0), khâu tích phân không phải gánh toàn bộ trợ lực. Mặt trái (mục 3.5.2): gần giới hạn bám, a_y bão hòa nên T_ref đứng yên, nhánh PID giữ T_s, có thể che tín hiệu vô-lăng nhẹ báo sắp trượt; luận văn chưa khảo sát vùng này. Lắp lên xe có sẵn cần hai bước: lập bảng mục tiêu khớp bản đồ đường khô của xe, và chỉnh bốn tham số nhánh PID.");
  img(s, "H3_6.png", 0.5, 1.45, 12.33, 3.25);
  card(s, 0.5, 4.8, 12.33, 0.6, C.background2);
  eq(s, "mappid", 0.8, 4.89, 0.72);
  T(s, "ở xác lập:", 3.0, 4.85, 1.2, 0.5, { fontSize: 15, italic: true, color: C.accent5, valign: "middle" });
  eq(s, "uss", 4.2, 4.89, 0.72);
  const w = (12.33 - 0.7) / 3;
  [["Đường khô, bản đồ khớp", "u_{PID,ss} = 0: bản đồ gánh trợ lực nền", C.text2], ["μ giảm", "u_{PID,ss} = T_{r}(μ) − T_{r}(0.8) < 0: rút đúng lượng trợ lực thừa", C.accent3], ["Vùng bản đồ bị cắt dốc", "u_{PID,ss} > 0: bù phần trợ lực bản đồ thiếu", C.accent6]].forEach((c, i) => {
    const x = 0.5 + i * (w + 0.35);
    card(s, x, 5.6, w, 1.25, C.background1, { line: HEX.line });
    T(s, c[0], x + 0.2, 5.65, w - 0.4, 0.4, { fontSize: 15, bold: true, color: c[2] });
    T(s, c[1], x + 0.2, 6.05, w - 0.4, 0.78, { fontSize: 14 });
  });
}
{
  const s = newSlide("C · THUẬT TOÁN · SO SÁNH CẤU TRÚC", "Ba bộ dùng chung giới hạn, động cơ và cảm biến; chỉ khác cách tính lệnh trợ lực", "C. Thuật toán",
    "Bảng 3.3. Ba bộ dùng chung khâu giới hạn, động cơ và cảm biến, nên mọi khác biệt ở chương 4 chỉ đến từ cách tính lệnh trợ lực. Map không khử được sai lệch tĩnh khi μ giảm, PID và MapPID khử được. Để so sánh công bằng thì ba bộ phải được chọn tham số theo cùng một quy trình: đó là phần tiếp theo.");
  const H = (t, c) => ({ text: rt(t, { fontSize: 16, bold: true, color: C.background1 }), options: { fill: { color: c }, align: "center", valign: "middle" } });
  const rows = [[H("Tiêu chí", C.text2), H("Map", C.accent1), H("PID", C.accent2), H("MapPID", C.accent3)],
    ["Tín hiệu đo", "T_{s,m}, v_{m}", "T_{s,m}, v_{m}, a_{y,m}", "T_{s,m}, v_{m}, a_{y,m}"],
    ["Bản đồ + khâu bù sớm – trễ pha", "Có", "Không", "Có, như Map"],
    ["Khâu tích phân, chống bão hòa", "Không", "Có", "Có, trên toàn lệnh"],
    ["Tham số phải chỉnh", "K_{max}, g_{min}", "K_{p}, T_{i}, T_{d}, N", "K_{p}, T_{i}, T_{d}, N (bản đồ cố định)"],
    ["ΔT_{s} khi μ giảm, cùng a_{y}", "ΔT_{r} / (1 + s̄)", "0", "0"],
    ["Trợ lực xác lập đường khô do", "Bản đồ", "Khâu tích phân", "Bản đồ; nhánh PID bù phần dư"]];
  table(s, rows, 0.5, 1.5, 12.33, [3.6, 2.7, 2.7, 3.33], { rowH: 0.55, leftFirst: true, boldFirstCol: true });
  card(s, 0.5, 5.75, 12.33, 1.1, C.background1, { line: HEX.petrol });
  T(s, "**Khác biệt duy nhất là cách tính T_{a,cmd}.** Để so sánh công bằng, cả ba bộ được chọn tham số theo cùng một quy trình.", 0.75, 5.8, 11.85, 1.0, { fontSize: 16, valign: "middle" });
}

// =====================================================================
// D. HIỆU CHỈNH
// =====================================================================
pres.addSection({ title: "D. Hiệu chỉnh" });
{
  const s = newSlide("D · PHƯƠNG PHÁP HIỆU CHỈNH · QUY TRÌNH", "Một quy trình hiệu chỉnh chung cho cả ba bộ; tham số khóa xong mới đánh giá", "D. Hiệu chỉnh",
    "Quy trình chung cho cả ba bộ: cùng kịch bản, cùng chỉ tiêu, cùng ràng buộc, cùng quy tắc chọn. (1) Tìm trên lưới thô rồi mịn, mỗi bộ một seed cục bộ riêng. (2) Sàng lọc nhanh trên 68 mô hình tuyến tính hóa. (3) Mô phỏng CALIB 140 s trên 5 seed chung 99990–99994. (4) Tính R̄, S̄ và e_rel,max. (5) Lập hai mặt Pareto safe và full. (6) Phép thử nhiễu loạn phi tuyến: nhân đôi độ lợi động cơ và thêm 1 ms trễ. (7) Chọn điểm có J = R̄·S̄ nhỏ nhất. (8) Khóa tham số rồi mới đánh giá trên 3 kịch bản mới với 5 seed mới 99995–99999. Biến chỉnh: Map có K_max và g_min (bốn hằng số thời gian khâu bù tính theo hai biến này); PID và MapPID mỗi bộ bốn biến; MapPID giữ nguyên bản đồ của Map.");
  const steps = ["Lưới thô → mịn, seed cục bộ riêng từng bộ", "Sàng lọc tuyến tính: 68 điểm làm việc", "Mô phỏng CALIB 140 s, 5 seed chung", "Tính R̄, S̄ và e_{rel,max}", "Lập mặt Pareto safe và full", "Thử nhiễu loạn phi tuyến: ×2 độ lợi, +1 ms trễ", "Chọn điểm J = R̄·S̄ nhỏ nhất", "Khóa tham số → đánh giá 3 kịch bản, 5 seed mới"];
  const w = 2.62, gap = (12.33 - 4 * w) / 3;
  steps.forEach((t, i) => {
    const r = Math.floor(i / 4), c = i % 4;
    const x = 0.5 + c * (w + gap), y = 1.55 + r * 1.95;
    const last = i === 7;
    card(s, x, y, w, 1.5, last ? C.text2 : C.background2);
    badge(s, i + 1, x + 0.15, y + 0.15, 0.42, last ? C.accent6 : C.text2);
    T(s, t, x + 0.15, y + 0.65, w - 0.3, 0.8, { fontSize: 14, bold: last, color: last ? C.background1 : C.text1 });
    if (c < 3) arrowR(s, x + w + (gap - 0.3) / 2, y + 0.6, 0.3, 0.3);
  });
  const w2 = (12.33 - 0.35) / 2;
  card(s, 0.5, 5.6, w2, 1.25, C.background1, { line: HEX.line });
  T(s, ["**Biến chỉnh.** Map: K_{max}, g_{min} (khâu trễ pha)", "PID và MapPID: K_{p}, T_{i}, T_{d}, N"], 0.7, 5.65, w2 - 0.4, 1.15, { fontSize: 14, valign: "middle", paraSpaceAfter: 4 });
  card(s, 0.5 + w2 + 0.35, 5.6, w2, 1.25, C.background1, { line: HEX.line });
  T(s, ["**Tách seed.** Hiệu chỉnh: 99990–99994", "Đánh giá: 99995–99999, kịch bản khác hẳn CALIB"], 0.7 + w2 + 0.35, 5.65, w2 - 0.4, 1.15, { fontSize: 14, valign: "middle", paraSpaceAfter: 4 });
}
{
  const s = newSlide("D · PHƯƠNG PHÁP HIỆU CHỈNH · KỊCH BẢN CALIB", "Kịch bản hiệu chỉnh CALIB 140 s phủ ba chế độ: giữ cua, lái liên tục và đổi μ", "D. Hiệu chỉnh",
    "CALIB do luận văn tự thiết kế để chọn tham số, tách riêng khỏi các kịch bản đánh giá. Chín khối vận tốc 20 đến 100 km/h. Nhóm static: giây cuối mỗi đoạn giữ cua 0.10, 0.20, 0.30 g (26 cửa sổ). Nhóm dyn: 2 s vào mỗi mức, cộng sin chu kỳ 2 s (0.3 g) và 1 s (0.15 g) từ 40 km/h (40 cửa sổ). Nhóm mu: ở 60 km/h, 0.3 g, μ 0.8 xuống 0.35 rồi về 0.8 (2 cửa sổ). Sin 2 s và 1 s tức 0.5 và 1 Hz, nằm trong dải lái thường 0.2 đến 2 Hz [15].");
  const xs = [], ys = [];
  [[20, 2, 8], [30, 11, 20], [40, 23, 38], [50, 38, 53], [60, 53, 78], [70, 78, 93], [80, 93, 108], [90, 108, 123], [100, 123, 138]].forEach(b => { xs.push(b[1], b[2]); ys.push(b[0], b[0]); });
  s.addChart(pres.charts.SCATTER, [{ name: "t", values: xs }, { name: "Vận tốc (km/h)", values: ys }], chartBase({
    x: 0.5, y: 1.45, w: 12.33, h: 2.55, lineSize: 2.5, lineDataSymbol: "none", chartColors: [HEX.petrol], showLegend: false,
    showTitle: true, title: "Vận tốc theo thời gian trong CALIB (9 khối, mỗi khối gồm các mức giữ cua và đoạn sin)",
    valAxisMinVal: 0, valAxisMaxVal: 110, valAxisMajorUnit: 20, catAxisMinVal: 0, catAxisMaxVal: 140, catAxisMajorUnit: 10,
    showValAxisTitle: true, valAxisTitle: "km/h", valAxisTitleFontSize: 11, valAxisTitleColor: HEX.grey, showCatAxisTitle: true, catAxisTitle: "Thời gian (s)", catAxisTitleFontSize: 11, catAxisTitleColor: HEX.grey, objectName: "calibChart"
  }));
  const H = (t) => ({ text: rt(t, { fontSize: 15, bold: true, color: C.background1 }), options: { fill: { color: C.text2 }, align: "center", valign: "middle" } });
  table(s, [[H("Nhóm"), H("Nội dung"), H("Cửa sổ")],
    ["static", { text: rt("Giây cuối của mỗi đoạn giữ cua 0.10 / 0.20 / 0.30 g, 9 vận tốc 20–100 km/h", { fontSize: 14 }), options: { align: "left", valign: "middle" } }, "26"],
    ["dyn", { text: rt("2 s vào mỗi mức + sin chu kỳ 2 s (0.30 g) và 1 s (0.15 g) từ 40 km/h", { fontSize: 14 }), options: { align: "left", valign: "middle" } }, "26 + 14"],
    ["mu", { text: rt("60 km/h, góc ứng 0.30 g, μ = 0.8 → 0.35 → 0.8 (2 s sau mỗi lần đổi)", { fontSize: 14 }), options: { align: "left", valign: "middle" } }, "2"]],
    0.5, 4.25, 12.33, [1.6, 9.03, 1.7], { rowH: 0.48, boldFirstCol: true });
  T(s, "Sin chu kỳ 2 s và 1 s (0.5 và 1 Hz) nằm trong dải lái thường 0.2–2 Hz [15]. Thời lượng: dyn 87 s, static 26 s, mu 4 s.", 0.5, 6.35, 12.33, 0.5, { fontSize: 14, italic: true, color: C.accent5 });
}
{
  const s = newSlide("D · PHƯƠNG PHÁP HIỆU CHỈNH · CHỈ TIÊU", "Hai chỉ tiêu đối nghịch, sai số bám R và độ ồn trợ lực S, cộng điều kiện giữ cua e_{rel} ≤ 10 %", "D. Hiệu chỉnh",
    "R đo sai số bám theo phần trăm mục tiêu cho từng nhóm static, dyn, mu, rồi gộp bằng trung bình nhân có sàn 1 %. Vì sao trung bình nhân: nhóm dyn dài 87 s, static 26 s, mu chỉ 4 s; nếu cộng thì nhóm mu gần như bị bỏ qua. Với trung bình nhân, giảm bất kỳ nhóm nào 10 % thì R giảm 3.4 %. S là RMS của phần T_a nằm trên 5 Hz (lọc thông thấp bậc nhất tau = 31.83 ms), gồm cả nhiễu và phần tần số cao khi đảo lái gấp. Điều kiện giữ cua e_rel: độ lệch trung bình tương đối lớn nhất trên 26 cửa sổ static, lấy seed xấu nhất, phải ≤ 10 %, cùng mốc với chỉ tiêu đánh giá. Mỗi ứng viên chạy 5 seed rồi lấy trung bình R̄, S̄.");
  const w = (12.33 - 0.7) / 3;
  const xs = [0.5, 0.5 + w + 0.35, 0.5 + 2 * (w + 0.35)];
  const heads = [["Sai số bám R", C.text2], ["Độ ồn trợ lực S", C.text2], ["Giữ cua e_{rel}", C.text2]];
  xs.forEach((x, i) => { card(s, x, 1.5, w, 4.75); badge(s, i + 1, x + 0.25, 1.68); T(s, heads[i][0], x + 0.85, 1.66, w - 1.0, 0.5, { fontSize: 18, bold: true, color: heads[i][1], fontFace: "Cambria", valign: "middle" }); });
  eq(s, "Rg1", xs[0], 2.4, 0.62, "center", w); eq(s, "R", xs[0], 3.05, 0.62, "center", w);
  T(s, ["Gộp static, dyn, mu bằng trung bình nhân, sàn 1 %", "Ví dụ: giảm nhóm bất kỳ 10 % ⇒ R giảm 3.4 %, dù mu chỉ dài 4 s"], xs[0] + 0.25, 3.75, w - 0.45, 2.4, { fontSize: 14, bullet: true, paraSpaceAfter: 8 });
  eq(s, "S", xs[1], 2.5, 0.6, "center", w);
  T(s, ["Lọc thông thấp bậc nhất 5 Hz (τ_{S} = 31.83 ms) trên T_{a} thực", "Phần dư là dao động ngoài dải thao tác của người lái", "Gồm cả nhiễu và phần tần số cao khi đảo lái gấp"], xs[1] + 0.25, 3.2, w - 0.45, 2.95, { fontSize: 14, bullet: true, paraSpaceAfter: 8 });
  eq(s, "erel", xs[2], 2.4, 0.52, "center", w);
  T(s, ["26 cửa sổ static, lấy seed xấu nhất", "Phát hiện độ lệch kéo dài mà RMS dễ trộn với dao động", "Cùng mốc 10 % với chỉ tiêu đánh giá"], xs[2] + 0.25, 3.2, w - 0.45, 2.95, { fontSize: 14, bullet: true, paraSpaceAfter: 8 });
  T(s, "Mỗi ứng viên chạy 5 seed nhiễu chung, lấy trung bình R̄ và S̄. Hai chỉ tiêu đối nghịch: độ lợi cao bám tốt nhưng ồn hơn.", 0.5, 6.4, 12.33, 0.45, { fontSize: 14, italic: true, color: C.accent5 });
}
{
  const s = newSlide("D · PHƯƠNG PHÁP HIỆU CHỈNH · RÀNG BUỘC", "Ứng viên phải qua ba lớp ràng buộc: cấu trúc, tuyến tính hóa và nhiễu loạn phi tuyến", "D. Hiệu chỉnh",
    "Lớp 1, cấu trúc: T_d < T_i để hằng số chống bão hòa căn(T_i T_d) nằm giữa; ở 2 Hz, khâu trễ pha và bộ lọc vi phân phải giữ biên độ ít nhất 1/căn 2, tức tau_f ≤ 79.6 ms. Lớp 2, tuyến tính hóa: 68 mô hình, 17 vận tốc nhân 4 điểm làm việc, có động cơ và 1 ms trễ dự phòng; dự trữ pha ≥ 30 độ, dự trữ độ lợi ≥ 2, ở cận dưới dải khuyến nghị [22]; khâu bù Map yêu cầu dự trữ pha ≥ 45 độ theo [2]. Lớp 3, phi tuyến: chạy lại CALIB với độ lợi động cơ gấp đôi và thêm 1 ms trễ, R không được tăng quá 2 lần. Trễ đo trên vi điều khiển là 2.1 đến 2.8 ms, lớn hơn 1 ms, nên em chạy thêm trễ tới 10 ms: cả ba vẫn ổn định, rho_delay ≤ 1.45.");
  const layers = [
    ["Cấu trúc", ["T_{d} < T_{i}, để T_{t} = √(T_{i}T_{d}) nằm giữa T_{d} và T_{i}", "Ở 2 Hz, khâu trễ pha và lọc vi phân giữ biên độ ≥ 1/√2 ⇒ τ_{f} ≤ 79.6 ms"]],
    ["Tuyến tính hóa", ["68 mô hình: 17 vận tốc × 4 điểm làm việc, có động cơ và 1 ms trễ dự phòng", "Dự trữ pha ≥ 30°, dự trữ độ lợi ≥ 2 ([22]: 30–45°, 1.7–4.0); khâu bù Map: ≥ 45° [2]"]],
    ["Nhiễu loạn phi tuyến", ["Chạy lại CALIB với độ lợi động cơ × 2 và thêm 1 ms trễ", "Thêm: trễ tới 10 ms, cả ba vẫn ổn định, ρ_{delay} ≤ 1.45"]],
  ];
  layers.forEach((L, i) => {
    const y = 1.5 + i * 1.8;
    card(s, 0.5, y, 12.33, 1.55, i === 2 ? C.background2 : C.background2);
    badge(s, i + 1, 0.75, y + 0.52, 0.5);
    T(s, L[0], 1.45, y + 0.4, 2.6, 0.75, { fontSize: 19, bold: true, color: C.text2, fontFace: "Cambria", valign: "middle" });
    T(s, L[1], 4.15, y + 0.12, i === 2 ? 5.0 : 8.5, 1.3, { fontSize: 15, bullet: true, valign: "middle", paraSpaceAfter: 6 });
  });
  eq(s, "rho", 9.3, 1.5 + 3.6 + 0.4, 0.62);
}
{
  const s = newSlide("D · PHƯƠNG PHÁP HIỆU CHỈNH · CHỌN THIẾT KẾ", "Chọn trên mặt Pareto theo J = R̄·S̄: không cần trọng số, giảm R 10 % ngang với giảm S 10 %", "D. Hiệu chỉnh",
    "Hình 4.1: mặt Pareto ba bộ; điểm đặc là mặt full, điểm rỗng là safe, vòng tròn đen là điểm chọn. Tìm trên lưới thô rồi mịn vì hàm mục tiêu có điểm gãy không khả vi (vùng chết, bão hòa, điều kiện loại cứng) và cần kết quả tái lập được. Mặt safe chỉ có ràng buộc ổn định, bền vững; mặt full thêm e_rel,max ≤ 10 %. Chọn trên full; full rỗng mới lùi về safe. Quy tắc J = R̄·S̄: không phụ thuộc đơn vị, không cần trọng số; trên đồ thị log-log, điểm chọn là tiếp điểm của mặt Pareto với đường dốc −1. Trong 3 % quanh J nhỏ nhất xem như hòa, ưu tiên dự trữ pha lớn hơn. Bảng đếm: Map có 17 ứng viên qua điều kiện giữ cua nhưng đều trượt phép thử phi tuyến, nên mặt full của Map rỗng.");
  img(s, "H4_1.png", 0.5, 1.45, 6.0, 4.95, "left");
  caption(s, "Hình 4.1: mặt Pareto; điểm đặc là full, rỗng là safe, vòng đen là điểm chọn", 0.5, 6.45, 6.2);
  const X = 6.85, W = 5.98;
  T(s, ["Lưới thô → mịn: tái lập được, chịu được điểm gãy (vùng chết, bão hòa)", "Mặt **safe**: chỉ ổn định, bền vững. Mặt **full**: thêm e_{rel,max} ≤ 10 %", "Chọn trên full; full rỗng mới lùi về safe"], X, 1.45, W, 2.05, { fontSize: 15, bullet: true, paraSpaceAfter: 8 });
  card(s, X, 3.55, W, 1.0, C.background1, { line: HEX.amber });
  eq(s, "J", X + 0.2, 3.65, 0.72);
  T(s, "trong 3 % xem như hòa, ưu tiên dự trữ pha lớn hơn", X + 2.15, 3.6, W - 2.3, 0.9, { fontSize: 14, valign: "middle" });
  const H = (t, c) => ({ text: rt(t, { fontSize: 14, bold: true, color: C.background1 }), options: { fill: { color: c }, align: "center", valign: "middle" } });
  table(s, [[H("Bộ", C.text2), H("Qua giữ cua", C.text2), H("Mặt safe", C.text2), H("Mặt full", C.text2)],
    [cell("Map", { bold: true, color: C.accent1 }), "17", "58", { text: rt("0", { fontSize: 14, bold: true, color: C.accent4 }), options: { align: "center", valign: "middle" } }],
    [cell("PID", { bold: true, color: C.accent2 }), "99", "44", "31"],
    [cell("MapPID", { bold: true, color: C.accent3 }), "142", "33", "22"]], X, 4.8, W, [1.6, 1.5, 1.4, 1.48], { rowH: 0.42 });
}
{
  const s = newSlide("D · PHƯƠNG PHÁP HIỆU CHỈNH · KẾT QUẢ", "PID và MapPID chọn được trên mặt full; độ lệch 26.2 % của Map chủ yếu do ma sát khô cột lái", "D. Hiệu chỉnh",
    "Bảng 4.2 và 4.3. MapPID có R̄ nhỏ nhất 2.53 % và J nhỏ nhất 2.01; Map êm nhất S̄ = 0.440 nhưng R̄ 12.1 % và e_rel,max 26.2 %. Vì sao Map lệch 26.2 % khi tính tĩnh chỉ 5.73 %: đặt T_f = 0 thì còn 6.0 %; giữ cua 2 s, 3 s, 4 s cho 25.4, 11.1, 5.9 % (phép thử không nhiễu ở 30 km/h, 0.3 g). Ma sát làm cột lái hồi chậm, hằng số thời gian khoảng c·T_f/K = 1.4 s, cùng bậc với đoạn giữ 2 s. Đổi c = 30, 300, 1000 s/rad cho 6.0, 56.0, 75.7 %, trong khi PID và MapPID không quá 3.6 %. Phần do bản đồ chỉ khoảng 6 %, dưới ngưỡng. Khâu tích phân của PID và MapPID tự bù ma sát mà không cần biết T_f. Lưu ý trung thực: T_d của PID và MapPID nằm sát cận dưới 20 ms của miền tìm.");
  const H = (t, c) => ({ text: rt(t, { fontSize: 15, bold: true, color: C.background1 }), options: { fill: { color: c }, align: "center", valign: "middle" } });
  const B = (t, c = C.text1) => ({ text: rt(t, { fontSize: 14, bold: true, color: c }), options: { align: "center", valign: "middle", fill: { color: C.background2 } } });
  table(s, [[H("Đại lượng", C.text2), H("Map", C.accent1), H("PID", C.accent2), H("MapPID", C.accent3)],
    ["K_{max}", "6.77", "—", "6.77"],
    ["K_{p}", "—", "2.90", "2.08"],
    ["T_{i} / T_{d} (ms)", "—", "34.2 / 23.3", "24.0 / 23.3"],
    ["N", "—", "19.3", "14.2"],
    ["R̄ (%)", "12.1", "3.22", B("2.53")],
    ["S̄ (N·m)", B("0.440"), "0.778", "0.795"],
    ["J = R̄·S̄", "5.31", "2.51", B("2.01")],
    ["e_{rel,max} (%)", B("26.2", C.accent4), "2.09", "1.81"],
    ["Mặt chọn", "safe", "full", "full"]], 0.5, 1.5, 6.3, [1.9, 1.35, 1.5, 1.55], { rowH: 0.45, leftFirst: true, boldFirstCol: true });
  T(s, "T_{d} của PID và MapPID sát cận dưới 20 ms của miền tìm.", 0.5, 6.15, 6.3, 0.6, { fontSize: 12, italic: true, color: C.accent5 });
  T(s, "Vì sao Map lệch 26.2 %? Độ lệch giữ cua (%) của Map", 7.15, 1.45, 5.68, 0.4, { fontSize: 16, bold: true, color: C.text2 });
  s.addChart(pres.charts.BAR, [{ name: "e_rel Map", labels: ["Giữ 2 s", "Giữ 3 s", "Giữ 4 s", "Tf = 0", "Tính tĩnh"], values: [25.4, 11.1, 5.9, 6.0, 5.73] }], chartBase({
    x: 7.15, y: 1.85, w: 5.68, h: 2.85, barDir: "col", chartColors: [HEX.map], showLegend: false, showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "0.0", valAxisMinVal: 0, valAxisMaxVal: 30, valAxisMajorUnit: 10, barGapWidthPct: 60, objectName: "mapFrictionChart"
  }));
  card(s, 7.15, 4.85, 5.68, 2.0, C.background1, { line: HEX.amber });
  T(s, ["Ma sát làm cột lái hồi chậm: c·T_{f}/K ≈ 1.4 s, cùng bậc đoạn giữ 2 s", "Đổi c = 30 / 300 / 1000 s/rad: 6.0 / 56.0 / 75.7 %", "Phần do bản đồ ≈ 6 %; PID, MapPID tự bù, ≤ 3.6 %"], 7.3, 4.92, 5.4, 1.88, { fontSize: 14, bullet: true, valign: "middle", paraSpaceAfter: 5 });
}

// =====================================================================
// E. ĐÁNH GIÁ
// =====================================================================
pres.addSection({ title: "E. Đánh giá" });
{
  const s = newSlide("E · ĐÁNH GIÁ · KỊCH BẢN VÀ CHỈ TIÊU", "Tham số đã khóa được đánh giá trên ba kịch bản 100 s độc lập, mỗi kịch bản 5 seed nhiễu mới", "E. Đánh giá",
    "Ba kịch bản 100 s, không trùng đoạn lái hay chuỗi nhiễu với CALIB. STEADY: đường khô, 11 mức giữ cua ở bốn vận tốc. SLIP: giảm rồi tăng tốc khi đang cua; thang μ 0.8, 0.5, 0.33, 0.24; và vũng nước μ = 0.2 dài 2 s. WEAVE: đánh lái quanh tâm, hai lần chuyển làn đôi (lần hai có vũng 0.4 s), sin chu kỳ ngắn dần tới 0.67 s, và đường μ = 0.3. Chỉ tiêu: E_RMS trên toàn kịch bản (N·m); epsilon_w là độ lệch có dấu từng cửa sổ, âm nghĩa là vô-lăng nhẹ hơn mục tiêu, tức trợ lực thừa; Delta(A,B) so theo từng cặp seed để triệt phần nhiễu chung. 5 seed chỉ thay nhiễu cảm biến trên cùng một xe.");
  const H = (t) => ({ text: rt(t, { fontSize: 15, bold: true, color: C.background1 }), options: { fill: { color: C.text2 }, align: "center", valign: "middle" } });
  const L = (t) => ({ text: rt(t, { fontSize: 14 }), options: { align: "left", valign: "middle" } });
  table(s, [[H("Kịch bản"), H("Nội dung")],
    [cell("STEADY", { bold: true }), L("Đường khô, 11 mức giữ cua ở 25 / 45 / 65 / 85 km/h, 0.15–0.38 g")],
    [cell("SLIP", { bold: true }), L("Giảm, tăng tốc 90 → 45 → 90 km/h; thang μ 0.8 → 0.5 → 0.33 → 0.24 → 0.8 ở 60 km/h; vũng nước μ = 0.2 dài 2 s ở 80 km/h")],
    [cell("WEAVE", { bold: true }), L("Quanh tâm 95 km/h; hai lần chuyển làn đôi (lần hai có vũng 0.4 s); sin chu kỳ ngắn dần đến 0.67 s; μ = 0.3")]],
    0.5, 1.5, 7.6, [1.5, 6.1], { rowH: 1.05 });
  card(s, 0.5, 5.95, 7.6, 0.9, C.background1, { line: HEX.petrol });
  T(s, "5 seed mới 99995–99999, dùng chung cho ba bộ · so theo cặp seed để triệt phần nhiễu chung", 0.7, 6.0, 7.2, 0.8, { fontSize: 14, valign: "middle" });
  const X = 8.45, W = 4.38;
  [["erms", "Sai số bám toàn kịch bản (N·m)", 0.62], ["epsw", "Lệch có dấu từng cửa sổ; âm = vô-lăng nhẹ hơn mục tiêu (trợ lực thừa)", 0.5], ["delta", "Chênh tương đối giữa hai bộ, tính theo cặp seed", 0.55]].forEach((e, i) => {
    const y = 1.5 + i * 1.83;
    card(s, X, y, W, 1.65);
    eq(s, e[0], X, y + 0.12, e[2], "center", W);
    T(s, e[1], X + 0.2, y + 0.95, W - 0.4, 0.68, { fontSize: 14, align: "left" });
  });
}
{
  const s = newSlide("E · ĐÁNH GIÁ · STEADY", "STEADY: trên đường khô, PID và MapPID giữ cua sát mục tiêu; Map êm hơn khi tải nhẹ và đi thẳng", "E. Đánh giá",
    "Hình 4.2. Map: ở 45 km/h, 0.35 g, cuối đoạn giữ 4 s vẫn nặng hơn mục tiêu 32.3 %; tính tĩnh dự báo 29.47 %, nên nguyên nhân là trần độ dốc. Lưu ý 0.35 g nằm ngoài dải hiệu chỉnh 0.1 đến 0.3 g; trong dải đó lệch lớn nhất là 9.53 %. PID và MapPID: |eps_w| < 0.43 % ở cả 11 cửa sổ. Đi thẳng 95 đến 100 s: độ lệch chuẩn T_s của Map 0.003 N·m do vùng chết, của PID 0.11 và MapPID 0.13 N·m. E_RMS khoảng 0.25 N·m của PID và MapPID chủ yếu do một lần chạm trần T_a,max ở giây 9 đến 10 (81 % tổng bình phương); với trần phẳng 40 N·m giá trị này còn 0.112 N·m.");
  img(s, "H4_2.png", 0.5, 1.45, 7.45, 5.0, "left");
  caption(s, "Hình 4.2: T_{s} (liền) và T_{ref} (nét đứt), seed 99999", 0.5, 6.5, 7.45);
  const X = 8.3, W = 4.53;
  stat(s, "+32.3 %", "Map ở 45 km/h, 0.35 g: nặng hơn mục tiêu (trần độ dốc; ngoài dải calib 0.1–0.3 g)", X, 1.5, W, 1.6, C.accent1, { bigSize: 28, bigH: 0.55 });
  stat(s, "< 0.43 %", "PID và MapPID ở cả 11 cửa sổ giữ cua", X, 3.25, W, 1.3, HEX.ok, { bigSize: 28, bigH: 0.55 });
  stat(s, "0.003 N·m", "Map khi đi thẳng (vùng chết), so với 0.11 / 0.13 N·m của PID / MapPID", X, 4.7, W, 1.6, C.accent1, { bigSize: 28, bigH: 0.55 });
  T(s, "E_{RMS} ≈ 0.25 N·m của PID, MapPID chủ yếu do một lần chạm T_{a,max} ở giây 9–10.", X, 6.38, W, 0.5, { fontSize: 12, italic: true, color: C.accent5 });
}
{
  const s = newSlide("E · ĐÁNH GIÁ · SLIP", "SLIP: khi μ giảm, Map để vô-lăng nhẹ đi tới 13.9 % (không đạt); PID và MapPID giữ trong 0.25 %", "E. Đánh giá",
    "Đây là kết quả quan trọng nhất, chấm theo chỉ tiêu ở slide 2. Thang μ ở 60 km/h: Map lệch âm dần −1.52, −6.42, −13.94 %, đúng chiều công thức (3.24): không đạt ở μ = 0.24. PID và MapPID giữ trong 0.25 % ở mọi seed, không dùng μ. Hình 4.4b cho thấy hai bộ phản hồi rút bớt trợ lực đúng như (3.33). Vũng nước μ = 0.2: Map −12.56 %, PID −0.84 %, MapPID −0.51 %. Đoạn tăng giảm tốc: Map lệch +11.6 / −9.3 % theo chiều đổi vận tốc; khi T_f = 0 còn +1.49 / +0.59 %, nên nguyên nhân là ma sát. Trên toàn SLIP, MapPID giảm E_RMS của Map 3.51 lần.");
  img(s, "H4_4.png", 0.5, 1.45, 6.55, 4.3, "left");
  caption(s, "Hình 4.4: thang μ ở 60 km/h. (a) T_{s}, (b) T_{a}: hai bộ phản hồi rút bớt trợ lực, (c) μ", 0.5, 5.8, 6.55, 0.5);
  const H = (t, c) => ({ text: rt(t, { fontSize: 15, bold: true, color: C.background1 }), options: { fill: { color: c }, align: "center", valign: "middle" } });
  const R = (t, c, b = true) => ({ text: rt(t, { fontSize: 15, bold: b, color: c }), options: { align: "center", valign: "middle" } });
  table(s, [[H("ε_{w} (%)", C.text2), H("Map", C.accent1), H("PID", C.accent2), H("MapPID", C.accent3)],
    [cell("μ = 0.5", { bold: true }), R("−1.52", C.text1, false), R("−0.15", C.text1, false), R("−0.16", C.text1, false)],
    [cell("μ = 0.33", { bold: true }), R("−6.42", C.text1, false), R("−0.02", C.text1, false), R("−0.05", C.text1, false)],
    [cell("μ = 0.24", { bold: true }), R("−13.94", C.accent4), R("+0.13", C.text1, false), R("+0.12", C.text1, false)],
    [cell("|ε_{w}| ≤ 10 %", { bold: true }), R("Không đạt", C.accent4), R("Đạt", HEX.ok), R("Đạt", HEX.ok)],
    [cell("Không dùng μ", { bold: true }), R("Đạt", HEX.ok), R("Đạt", HEX.ok), R("Đạt", HEX.ok)]], 7.35, 1.5, 5.48, [1.7, 1.26, 1.26, 1.26], { rowH: 0.5 });
  card(s, 7.35, 4.7, 5.48, 2.15);
  T(s, ["**Vũng nước μ = 0.2:** Map −12.56 %, PID −0.84 %, MapPID −0.51 %", "**Tăng, giảm tốc:** Map +11.6 / −9.3 %; khi T_{f} = 0 còn +1.49 / +0.59 % (do ma sát)"], 7.55, 4.8, 5.1, 1.95, { fontSize: 14, bullet: true, valign: "middle", paraSpaceAfter: 8 });
}
{
  const s = newSlide("E · ĐÁNH GIÁ · WEAVE", "WEAVE: khi lái liên tục, MapPID kém PID khoảng 11 % về sai số nhưng ít ồn hơn 15 %", "E. Đánh giá",
    "Hình 4.5. Ở 70 km/h với chu kỳ 3.33, 1.25, 0.67 s, RMS sai số của Map 1.71, 2.35, 2.64 N·m; PID 0.169, 0.276, 0.462; MapPID 0.182, 0.309, 0.522. Hai bộ phản hồi bám sát hơn Map nhiều. Trên toàn WEAVE, MapPID có E_RMS cao hơn PID 10.9 % nhưng S thấp hơn 15.1 %. Để tách nguyên nhân, em tắt nhánh bản đồ (M = 0): E_RMS còn tăng thêm 1.9 % và cao hơn PID 13.0 % ở cả năm seed, nên khoảng kém do K_p nhánh PID nhỏ hơn (2.08 so với 2.90), không do nhánh bản đồ. Lưu ý: chu kỳ 0.67 s (1.5 Hz) nhanh hơn sin nhanh nhất của CALIB (1 s), nên ở đây hai bộ chạy ngoài dải đã dùng để hiệu chỉnh.");
  img(s, "H4_5.png", 0.5, 1.45, 7.45, 5.0, "left");
  caption(s, "Hình 4.5: T_{s} (liền) và T_{ref} (nét đứt), seed 99999; vùng xám là đường μ = 0.3", 0.5, 6.5, 7.45);
  const X = 8.3, W = 4.53;
  T(s, "RMS sai số ở 70 km/h (N·m)", X, 1.45, W, 0.35, { fontSize: 14, bold: true, color: C.text2 });
  const H = (t, c) => ({ text: rt(t, { fontSize: 14, bold: true, color: C.background1 }), options: { fill: { color: c }, align: "center", valign: "middle" } });
  table(s, [[H("Chu kỳ", C.text2), H("Map", C.accent1), H("PID", C.accent2), H("MapPID", C.accent3)],
    ["3.33 s", "1.71", "0.169", "0.182"], ["1.25 s", "2.35", "0.276", "0.309"], ["0.67 s", "2.64", "0.462", "0.522"]], X, 1.85, W, [1.1, 1.1, 1.1, 1.23], { rowH: 0.4 });
  const w = (W - 0.3) / 2;
  stat(s, "+10.9 %", "E_{RMS} MapPID so với PID", X, 3.6, w, 1.35, C.accent4, { bigSize: 24, bigH: 0.5 });
  stat(s, "−15.1 %", "độ ồn S MapPID so với PID", X + w + 0.3, 3.6, w, 1.35, HEX.ok, { bigSize: 24, bigH: 0.5 });
  card(s, X, 5.1, W, 1.75, C.background1, { line: HEX.amber });
  T(s, ["**Tắt bản đồ (M = 0):** cao hơn PID 13.0 %, nên khoảng kém do K_{p} nhánh PID nhỏ hơn (2.08 so với 2.90)", "0.67 s (1.5 Hz) nằm ngoài dải calib (sin nhanh nhất 1 s)"], X + 0.2, 5.15, W - 0.4, 1.65, { fontSize: 13.5, valign: "middle", paraSpaceAfter: 4 });
}
{
  const s = newSlide("E · ĐÁNH GIÁ · TỔNG HỢP", "MapPID giảm sai số bám của Map 3.5 đến 6.5 lần, đổi lại ồn hơn; so với PID thì êm hơn, sai số tùy kịch bản", "E. Đánh giá",
    "Bảng 4.5 và 4.6. MapPID giảm E_RMS của Map 4.24 lần ở STEADY, 3.51 lần ở SLIP, 6.54 lần ở WEAVE, đổi lại độ ồn S tăng từ 0.20–0.29 lên 0.48–0.76 N·m. So với PID theo cặp seed: E_RMS ngang ở STEADY (+0.09 %, đổi dấu qua các seed), thấp hơn 4.64 % ở SLIP, cao hơn 10.93 % ở WEAVE; S thấp hơn 8.9, 1.6 và 15.1 %. Câu trung thực: khoảng một nửa sai số của Map ở STEADY và WEAVE là phần ma sát khô mà khâu tích phân tự bù. Khi bỏ ma sát ở cả ba bộ, các tỉ số còn 3.46, 2.32 và 3.38 lần: MapPID vẫn tốt hơn Map nhiều lần, nhưng một phần lợi thế không đến từ chuyện μ. Lợi thế SLIP so với PID gắn với các đoạn chạm giới hạn trợ lực: với trần phẳng 40 N·m thì hai bộ hòa.");
  const labels = ["STEADY", "SLIP", "WEAVE"];
  const data = (a, b, c) => [{ name: "Map", labels, values: a }, { name: "PID", labels, values: b }, { name: "MapPID", labels, values: c }];
  const opt = (x, title, max) => chartBase({ x, y: 1.45, w: 6.0, h: 3.65, barDir: "col", barGrouping: "clustered", chartColors: [HEX.map, HEX.pid, HEX.mappid], showLegend: true, legendPos: "t", showTitle: true, title, showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "0.00", valAxisMinVal: 0, valAxisMaxVal: max, barGapWidthPct: 70, objectName: "sumChart" + x });
  s.addChart(pres.charts.BAR, data([1.059, 0.690, 1.451], [0.250, 0.206, 0.200], [0.250, 0.196, 0.222]), opt(0.5, "Sai số bám E_RMS (N·m), trung bình 5 seed", 1.6));
  s.addChart(pres.charts.BAR, data([0.198, 0.203, 0.290], [0.565, 0.490, 0.890], [0.515, 0.482, 0.756]), opt(6.83, "Độ ồn trợ lực S (N·m), trung bình 5 seed", 1.0));
  const w = 2.45;
  [["4.24×", "STEADY"], ["3.51×", "SLIP"], ["6.54×", "WEAVE"]].forEach((a, i) => stat(s, a[0], "MapPID giảm E_{RMS} của Map, " + a[1], 0.5 + i * (w + 0.3), 5.3, w, 1.55, HEX.ok, { bigSize: 26, bigH: 0.5 }));
  const X = 0.5 + 3 * (w + 0.3), W = 12.83 - X;
  card(s, X, 5.3, W, 1.55, C.background1, { line: HEX.amber });
  T(s, ["Bỏ ma sát khô ở cả ba bộ: còn 3.46× / 2.32× / 3.38×", "So với PID: E_{RMS} +0.1 / −4.6 / +10.9 %; S −8.9 / −1.6 / −15.1 %"], X + 0.2, 5.35, W - 0.4, 1.45, { fontSize: 14, bullet: true, valign: "middle", paraSpaceAfter: 5 });
}
{
  const s = newSlide("E · ĐÁNH GIÁ · ĐỘ NHẠY", "Khi cánh tay đòn lốp khác giá trị dựng bản đồ, Map lệch tới 102 %; PID và MapPID vẫn dưới 0.7 %", "E. Đánh giá",
    "Mục 4.8. t_0 và e_c do luận văn tự chọn, nên nhân lần lượt với 0.5, 0.75, 1.25, 1.5 rồi chạy lại ba kịch bản; tham số bộ điều khiển, bảng T_ref và T_a,max giữ nguyên. Độ lệch giữ cua đọc ở tám cửa sổ STEADY đến 0.25 g. Map: chỉ cần t_0 hoặc e_c tăng 25 % là lệch hơn 54 %, ở +50 % khoảng 100 %; giảm 50 % thì vô-lăng nhẹ hơn 13.7 %. PID và MapPID không đổi: 0.70 % và 0.64 % vì khâu tích phân tự bù. E_RMS của PID, MapPID vẫn tăng khi cánh tay đòn dài ra vì chạm T_a,max nhiều hơn, nhưng thứ hạng ba bộ không đổi. Các mức ±25, ±50 % chỉ để xem độ nhạy, không phải dải đo trên xe.");
  const labels = ["Danh định", "t0 −50%", "t0 −25%", "t0 +25%", "t0 +50%", "ec −50%", "ec −25%", "ec +25%", "ec +50%"];
  s.addChart([
    { type: pres.charts.BAR, data: [
    { name: "Map", labels, values: [9.53, 13.69, 6.42, 54.27, 99.53, 13.41, 6.30, 55.60, 102.15] },
    { name: "PID", labels, values: [0.70, 0.70, 0.70, 0.70, 0.70, 0.70, 0.70, 0.70, 0.70] },
    { name: "MapPID", labels, values: [0.64, 0.64, 0.64, 0.64, 0.64, 0.64, 0.64, 0.64, 0.64] }], options: { barGrouping: "clustered", chartColors: [HEX.map, HEX.pid, HEX.mappid], barGapWidthPct: 50 } },
    { type: pres.charts.LINE, data: [{ name: "Ngưỡng 10 %", labels, values: [10, 10, 10, 10, 10, 10, 10, 10, 10] }], options: { chartColors: [HEX.red], lineSize: 2, lineDash: "dash", lineDataSymbol: "none" } }],
    chartBase({ x: 0.5, y: 1.45, w: 8.1, h: 5.4, barDir: "col", barGrouping: "clustered", chartColors: [HEX.map, HEX.pid, HEX.mappid], showLegend: true, legendPos: "t", showTitle: true, title: "Độ lệch giữ cua lớn nhất |ε_w|max (%), STEADY đến 0.25 g", valAxisMinVal: 0, valAxisMaxVal: 110, valAxisMajorUnit: 20, barGapWidthPct: 50, showValue: false, objectName: "sensChart" }));
  const X = 8.95, W = 3.88;
  stat(s, "≥ 54 %", "Map khi t_{0} hoặc e_{c} tăng 25 % (danh định 9.53 %)", X, 1.5, W, 1.6, C.accent1, { bigSize: 30, bigH: 0.6 });
  stat(s, "0.70 / 0.64 %", "PID / MapPID ở mọi biến thể: khâu tích phân tự bù", X, 3.3, W, 1.6, HEX.ok, { bigSize: 26, bigH: 0.6 });
  card(s, X, 5.1, W, 1.75, C.background1, { line: HEX.line });
  T(s, "E_{RMS} của PID, MapPID vẫn tăng khi cánh tay đòn dài ra (chạm T_{a,max} nhiều hơn); thứ hạng ba bộ không đổi.", X + 0.2, 5.15, W - 0.4, 1.65, { fontSize: 14, valign: "middle" });
}

// =====================================================================
// F. DỮ LIỆU XE THẬT VÀ VI ĐIỀU KHIỂN
// =====================================================================
pres.addSection({ title: "F. Xe thật và vi điều khiển" });
{
  const s = newSlide("F · THỬ NGHIỆM VỚI DỮ LIỆU ĐO", "Dữ liệu Golf VII ủng hộ cấu trúc mô hình lốp và thân xe, nhưng bộ thông số mô phỏng không phải của xe này", "F. Xe thật và vi điều khiển",
    "Dữ liệu công khai của JKK, Đại học Széchenyi István [20], xe Volkswagen Golf VII lái tự nhiên, đường khô. Mô hình nhận đúng góc bánh và vận tốc đo, so a_y và gamma với số đo. Ba tệp để nhận dạng độ cứng lốp, hai tệp để chấm. Dải gộp 0.1 đến 0.4 g: NRMSE của a_y là 20.6 % với thông số nhận dạng, 35.2 % với thông số luận văn, 67.5 % với mô hình động học bỏ lốp; vậy thành phần lốp là cần thiết. Sai số a_y 0.025 đến 0.029 g qua bốn cách chia tệp. Độ cứng lốp nhận dạng chỉ bằng 40 % và 47 % bộ thông số luận văn. Giới hạn: không đối chiếu được phương trình cột lái và T_r vì dữ liệu không có mô-men trợ lực; chỉ có đường khô. Dùng chữ đối chiếu, không nói kiểm chứng.");
  img(s, "H5_1.png", 0.5, 1.45, 6.2, 4.9, "left");
  caption(s, "Hình 5.1: đoạn 30 s của tệp kiểm tra; a_{y} đo (xám) và mô hình (đỏ)", 0.5, 6.4, 6.2);
  s.addChart(pres.charts.BAR, [{ name: "a_y", labels: ["Thông số nhận dạng", "Thông số luận văn", "Động học, bỏ lốp"], values: [20.6, 35.2, 67.5] }, { name: "γ", labels: ["Thông số nhận dạng", "Thông số luận văn", "Động học, bỏ lốp"], values: [11.9, 8.3, 22.5] }],
    chartBase({ x: 7.0, y: 1.45, w: 5.83, h: 3.0, barDir: "col", barGrouping: "clustered", chartColors: [HEX.petrol, "9AAFBF"], showLegend: true, legendPos: "t", showTitle: true, title: "NRMSE (%), dải 0.1–0.4 g, hai tệp kiểm tra", showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "0.0", valAxisMinVal: 0, valAxisMaxVal: 80, barGapWidthPct: 60, objectName: "golfChart" }));
  T(s, ["Sai số a_{y} 0.025–0.029 g qua 4 cách chia tệp", "Độ cứng lốp nhận dạng chỉ bằng **40 % và 47 %** bộ thông số luận văn", "Chưa đối chiếu được cột lái và T_{r}; chỉ có đường khô"], 7.0, 4.65, 5.83, 2.2, { fontSize: 15, bullet: true, paraSpaceAfter: 8 });
}
{
  const s = newSlide("F · CÀI ĐẶT TRÊN VI ĐIỀU KHIỂN", "Mã C của ba bộ chạy kịp chu kỳ 1 ms trên STM32F411, tính đúng lệnh và giữ nguyên thứ hạng", "F. Xe thật và vi điều khiển",
    "Mã C viết tay của ba bộ chạy trên STM32F411 theo ngắt 1 ms; máy tính mô phỏng xe, cảm biến và động cơ, nối qua UART 921 600 baud. 15 lần chạy, 1 501 408 nhịp, không lỡ nhịp nào; thời gian tính lớn nhất 15.1 µs, khoảng 1.5 % chu kỳ. Trên cùng chuỗi đầu vào, lệnh số thực đơn trên chip lệch bản số thực kép không quá 1.4×10^-3 N·m. Trễ hiệu dụng 2.1 đến 2.8 ms; thứ hạng E_RMS giữ nguyên ở cả 15 lần chạy. Giới hạn: đây là PIL, chưa phải HIL hay xe thật; một seed, một bo mạch.");
  const ph = img(s, "H5_3.jpg", 0.5, 1.45, 5.8, 4.85, "left");
  caption(s, "Hình 5.3: hệ thử PIL (Processor-In-the-Loop)", 0.5, ph.y + ph.h + 0.08, 5.8);
  card(s, 0.5, ph.y + ph.h + 0.5, 5.8, 1.1, C.background1, { line: HEX.amber });
  T(s, "Giới hạn: chip nối với xe mô phỏng trên máy tính, một seed, một bo mạch. Đây là PIL, chưa phải HIL hay thử trên xe.", 0.7, ph.y + ph.h + 0.55, 5.4, 1.0, { fontSize: 14, valign: "middle" });
  img(s, "H5_2.png", 6.65, 1.45, 6.18, 2.46, "left");
  const w = (6.18 - 0.3) / 2;
  [["0", "nhịp lỡ trên 1 501 408 nhịp 1 ms"], ["15.1 µs", "thời gian tính lớn nhất (1.5 % chu kỳ)"], ["1.4×10^{−3} N·m", "lệch lớn nhất so với số thực kép"], ["2.1–2.8 ms", "trễ hiệu dụng; thứ hạng E_{RMS} giữ ở 15 lần chạy"]].forEach((a, i) => {
    const x = 6.65 + (i % 2) * (w + 0.3), y = 4.1 + Math.floor(i / 2) * 1.43;
    stat(s, a[0], a[1], x, y, w, 1.3, C.text2, { bigSize: 22, bigH: 0.45 });
  });
}

// =====================================================================
// G. KẾT LUẬN
// =====================================================================
pres.addSection({ title: "G. Kết luận" });
{
  const s = newSlide("G · KẾT LUẬN", "Nhánh PID song song khử trợ lực thừa mà không cần biết μ và không phải sửa bản đồ", "G. Kết luận",
    "Kết luận: chứng minh bằng cân bằng tĩnh rằng bản đồ có trần độ dốc không tự khử được trợ lực thừa, còn khâu tích phân khử được. Cùng một quy trình hiệu chỉnh trên mặt Pareto, MapPID giảm E_RMS của Map 3.5 đến 6.5 lần và đạt chỉ tiêu 10 % ở mọi bậc μ, không cần biết μ, không sửa bản đồ. So với PID đứng riêng: êm hơn ở cả ba kịch bản; sai số bám ngang ở STEADY, tốt hơn ở SLIP, kém hơn ở WEAVE. Hạn chế: chỉ mô phỏng trên một bộ thông số, góc vô-lăng đặt trước, chưa thử trên xe; Map mốc chưa có khối bù ma sát như ECU thương mại; T_a,max suy từ mô hình. Hướng phát triển: nhận dạng trên một xe cụ thể và thử trên bàn HIL; thêm sin nhanh hơn 1 s vào CALIB để chỉnh lại nhánh PID; nhánh PID thích nghi theo tải và μ. Em xin cảm ơn.");
  const cols = [
    ["Kết luận", HEX.ok, ["Cân bằng tĩnh: bản đồ có trần độ dốc không tự khử được trợ lực thừa; khâu tích phân khử được", "MapPID giảm E_{RMS} của Map 3.5–6.5 lần, đạt ≤ 10 % ở mọi bậc μ, không cần μ, không sửa bản đồ", "So với PID: êm hơn cả ba kịch bản; sai số ngang, tốt hơn hoặc kém hơn tùy kịch bản"]],
    ["Hạn chế", C.accent4, ["Chỉ mô phỏng trên một bộ thông số, góc vô-lăng đặt trước, chưa thử trên xe", "Map mốc chưa có khối bù ma sát như ECU thương mại", "T_{a,max} suy từ mô hình, không phải động cơ thật"]],
    ["Hướng phát triển", C.text2, ["Nhận dạng trên một xe cụ thể, thử MapPID trên bàn HIL", "Thêm sin nhanh hơn 1 s vào CALIB, chỉnh lại nhánh PID", "Nhánh PID thích nghi theo tải và μ"]],
  ];
  const w = (12.33 - 0.7) / 3;
  cols.forEach((c, i) => {
    const x = 0.5 + i * (w + 0.35);
    card(s, x, 1.55, w, 5.3);
    s.addShape(pres.shapes.OVAL, { x: x + 0.25, y: 1.75, w: 0.46, h: 0.46, fill: { color: c[1] }, line: { type: "none" }, objectName: nm("dot") });
    T(s, c[0], x + 0.85, 1.73, w - 1.0, 0.5, { fontSize: 19, bold: true, color: c[1], fontFace: "Cambria", valign: "middle" });
    T(s, c[2], x + 0.25, 2.5, w - 0.45, 4.25, { fontSize: 15, bullet: true, paraSpaceAfter: 12 });
  });
}
{
  const s = pres.addSlide({ masterName: "TITLE_DARK", sectionTitle: "G. Kết luận" });
  T(s, "Em xin cảm ơn quý Thầy Cô đã lắng nghe", 0.9, 2.2, 11.5, 1.0, { fontSize: 36, bold: true, color: C.background1, fontFace: "Cambria" });
  T(s, "Kính mời Hội đồng đặt câu hỏi", 0.9, 3.25, 11.5, 0.6, { fontSize: 22, color: "D6E2EA" });
  T(s, ["Công trình liên quan: M. T. Tram, T. H. Phung, “Plug-in steering-torque feedback for column electric power steering with a calibrated assist map,” bản thảo cho Tạp chí Khoa học và Công nghệ (JSTT), chưa công bố."], 0.9, 5.6, 11.5, 0.9, { fontSize: 13, italic: true, color: "B9CBD8" });
  s.addNotes("Em xin cảm ơn quý Thầy Cô đã lắng nghe, kính mời Hội đồng đặt câu hỏi. Các slide dự phòng phía sau: thông số mô hình, công trình liên quan, miền tìm kiếm, tham số đầy đủ, trần 40 N·m và trễ, bảng Golf và PIL.");
}

// =====================================================================
// DỰ PHÒNG
// =====================================================================
pres.addSection({ title: "Dự phòng" });
{
  const s = newSlide("DỰ PHÒNG · THÔNG SỐ MÔ HÌNH", "Thông số mô hình và nguồn (Bảng 3.2)", "Dự phòng", "Mở khi Hội đồng hỏi về nguồn thông số. Chọn là giá trị do luận văn chọn; tính là tính từ thông số khác.");
  const r1 = [["Ký hiệu", "Giá trị", "Nguồn"], ["K", "143.24 N·m/rad", "[2], PT (14)"], ["J_{col}", "0.11 kg·m²", "[2], PT (14)"], ["C_{col}", "1.35 N·m·s/rad", "[2], PT (14)"], ["T_{f}", "2 N·m", "[2], Bảng III"], ["c", "100 s/rad", "chọn"], ["n_{st}", "16", "chọn, đối chiếu [16]"], ["m", "1573 kg", "[17], tr. 48"], ["I_{z}", "2873 kg·m²", "[17], tr. 48"], ["l_{f} / l_{r}", "1.1 / 1.58 m", "[17], tr. 48"]];
  const r2 = [["Ký hiệu", "Giá trị", "Nguồn"], ["C_{αf} = C_{αr}", "160 000 N/rad", "[17] (2 × 80 000)"], ["C / E", "1.3 / −1", "[18], Bảng 4.2"], ["t_{0}", "0.025 m", "chọn"], ["e_{c} + t_{0}", "0.048 m", "chọn"], ["e_{c}", "0.023 m", "tính"], ["F_{zf} / F_{zr}", "9097 / 6334 N", "tính"], ["f_{m} / τ_{m}", "100 Hz / 1.592 ms", "[2], Bảng III"], ["Δ, σ, T_{u}", "Bảng 3.1", "[24]–[26], giả định"], ["g", "9.81 m/s²", "hằng số"]];
  table(s, r1, 0.5, 1.5, 6.0, [1.6, 2.2, 2.2], { rowH: 0.46 });
  table(s, r2, 6.83, 1.5, 6.0, [1.7, 2.1, 2.2], { rowH: 0.46 });
}
{
  const s = newSlide("DỰ PHÒNG · CÔNG TRÌNH LIÊN QUAN", "Các công trình liên quan và hạn chế đối với bài toán (Bảng 1.1)", "Dự phòng", "Mở khi Hội đồng hỏi về tổng quan.");
  const L = (t) => ({ text: rt(t, { fontSize: 12 }), options: { align: "left", valign: "middle" } });
  const rows = [["Tài liệu", "Hướng", "Phương pháp", "Hạn chế đối với bài toán"],
    ["Li, Xia (2012) [13]", "Hiệu chỉnh trợ lực", "Chọn đường đặc tính theo mặt đường nhận dạng bằng mạng BP", "Cần nhận dạng mặt đường; chỉ mô phỏng"],
    ["Li và cs. (2023) [1]", "Hiệu chỉnh trợ lực", "Nhiều bản đồ theo tải trục trước và hệ số bám", "Cần tải trục và hệ số bám"],
    ["Fan và cs. (2014) [10]", "Bù dòng động cơ", "Hệ số bù mờ từ μ ước lượng, lực lái tăng tối đa 25 %", "Cần ước lượng μ; không gắn mô-men mục tiêu"],
    ["Li và cs. (2020) [11]", "Hiệu chỉnh, bù dòng", "Hệ số trợ lực theo mô-men cản; dòng bù theo μ", "Cần μ; quá độ xấu đi"],
    ["Saifia và cs. (2015) [14]", "Điều khiển mờ", "Mô hình mờ Takagi-Sugeno, ổn định hóa khi dòng bị giới hạn", "Lốp tuyến tính; tập trung ổn định hóa"],
    ["Nguyen và cs. (2025) [15]", "Mờ nơ-ron", "ANFIS kết hợp điều khiển hướng trường", "Tính toán phức tạp; μ ảnh hưởng độ bền vững"],
    ["Zhao và cs. (2011) [3]", "Phản hồi mô-men", "PID bám mô-men trợ lực do đường đặc tính yêu cầu", "Bám đầu ra bản đồ; không xét μ"],
    ["Lee và cs. (2018) [8]", "Phản hồi mô-men", "Điều khiển trượt thích nghi bám mô-men mục tiêu", "Lốp tuyến tính; thay bản đồ"],
    ["Lee và cs. (2021) [7]", "Phản hồi mô-men", "Bám mô-men mục tiêu, bộ quan sát nhiễu", "Thử trên xe đứng yên; thay bản đồ"]].map((r, i) => i === 0 ? r : r.map(L));
  table(s, rows, 0.5, 1.5, 12.33, [2.5, 2.1, 4.33, 3.4], { rowH: 0.5, fontSize: 12 });
}
{
  const s = newSlide("DỰ PHÒNG · MIỀN TÌM KIẾM", "Miền tìm kiếm (Bảng B.1) và số ứng viên qua từng bước", "Dự phòng", "Mở khi Hội đồng hỏi về miền tìm và số lượng mô phỏng.");
  table(s, [["Bộ", "Biến", "Cận dưới", "Cận trên"], ["Map", "K_{max}", "1", "30"], ["Map", "g_{min}", "1/√2", "1"], ["PID, MapPID", "K_{p}", "0.01", "30"], ["PID, MapPID", "T_{i} (s)", "0.002", "10"], ["PID, MapPID", "T_{d} (s)", "0.020", "0.796"], ["PID, MapPID", "N", "8", "20"]], 0.5, 1.5, 5.6, [1.8, 1.2, 1.3, 1.3], { rowH: 0.48 });
  table(s, [["Bộ", "Mô phỏng cục bộ", "Tập seed chung", "Qua giữ cua", "Safe", "Full"], ["Map", "149", "80", "17", "58", "0"], ["PID", "184", "134", "99", "44", "31"], ["MapPID", "225", "187", "142", "33", "22"]], 6.5, 1.5, 6.33, [1.15, 1.3, 1.2, 1.08, 0.8, 0.8], { rowH: 0.55 });
  T(s, "K_{max} cận trên 30 ≈ gấp đôi độ dốc tự nhiên lớn nhất 16.22. Map có vòng trong chọn bốn hằng số thời gian khâu bù để cực tiểu độ lợi tần số cao K_{max}τ_{1,in}τ_{2,in}/(τ_{1,out}τ_{2,out}).", 6.5, 4.0, 6.33, 1.4, { fontSize: 14 });
}
{
  const s = newSlide("DỰ PHÒNG · THAM SỐ ĐẦY ĐỦ", "Tham số của các thiết kế được chọn (Bảng 4.2)", "Dự phòng", "Mở khi Hội đồng hỏi tham số đầy đủ. Sáu hàng đầu trùng nhau giữa Map và MapPID: bản đồ và khâu bù giữ nguyên.");
  table(s, [["Tham số", "Map", "PID", "MapPID"], ["K_{max}", "6.77", "—", "6.77"], ["T_{s0} (N·m)", "0.300", "—", "0.300"], ["τ_{1,in} / τ_{1,out} (ms)", "29.8 / 1.49", "—", "29.8 / 1.49"], ["τ_{2,in} / τ_{2,out} (ms)", "35.6 / 93.6", "—", "35.6 / 93.6"], ["K_{p}", "—", "2.90", "2.08"], ["T_{i} (ms)", "—", "34.2", "24.0"], ["T_{d} (ms)", "—", "23.3", "23.3"], ["N", "—", "19.3", "14.2"], ["K_{i} (1/s)", "—", "84.9", "86.7"], ["K_{d} (s)", "—", "0.0677", "0.0485"], ["τ_{f} (ms)", "—", "1.21", "1.64"], ["K_{aw} (1/s)", "—", "35.4", "42.3"]], 2.5, 1.5, 8.33, [2.9, 1.8, 1.8, 1.83], { rowH: 0.4, leftFirst: true, boldFirstCol: true });
}
{
  const s = newSlide("DỰ PHÒNG · TRẦN TRỢ LỰC VÀ TRỄ", "Kết quả phụ: trần trợ lực phẳng 40 N·m và trễ lệnh", "Dự phòng", "Mở khi Hội đồng hỏi về T_a,max hay trễ. Trần phẳng 40 N·m: sai số PID, MapPID giảm khoảng một nửa và lợi thế SLIP của MapPID so với PID không còn; thứ hạng so với Map không đổi. Trễ: PIL đo 2.1 đến 2.8 ms; MIL một seed tới 10 ms cả ba vẫn ổn định.");
  table(s, [["E_{RMS} (N·m)", "T_{a,max}(v) luận văn", "Trần phẳng 40 N·m"], ["STEADY · PID / MapPID", "0.250 / 0.250", "0.112 / 0.112"], ["SLIP · PID / MapPID", "0.206 / 0.196", "0.106 / 0.104"], ["Δ SLIP MapPID so PID", "−4.64 ± 0.55 %", "−2.0 ± 1.9 % (hòa)"]], 0.5, 1.5, 7.2, [2.8, 2.2, 2.2], { rowH: 0.55, leftFirst: true });
  card(s, 8.1, 1.5, 4.73, 2.2);
  T(s, ["**Trễ lệnh (MIL, CALIB, 1 seed):** tới 10 ms cả ba vẫn ổn định, ρ_{delay} ≤ 1.45", "Khoảng độ ồn S giữa MapPID và PID giãn rõ từ 8 ms"], 8.3, 1.6, 4.35, 2.0, { fontSize: 14, bullet: true, paraSpaceAfter: 6 });
  table(s, [["PIL, RT so với MIL có trễ", "E_{RMS}", "S"], ["Lệch lớn nhất, 15 lần chạy", "≤ 1.7 %", "≤ 2.6 % (trừ Map STEADY 5.6 %)"]], 0.5, 4.2, 7.2, [2.8, 1.6, 2.8], { rowH: 0.6, leftFirst: true });
}
{
  const s = newSlide("DỰ PHÒNG · GOLF VII", "Đối chiếu với dữ liệu Golf VII theo dải gia tốc ngang (Bảng 5.2, 5.3)", "Dự phòng", "Mở khi Hội đồng hỏi chi tiết dữ liệu xe thật.");
  table(s, [["Thông số", "Golf (nhận dạng)", "Luận văn"], ["m (kg)", "1380", "1573"], ["l_{f}; l_{r} (m)", "1.18; 1.45", "1.10; 1.58"], ["I_{z} (kg·m²)", "2362", "2873"], ["C_{αf} (N/rad)", "64 300", "160 000"], ["C_{αr} (N/rad)", "75 700", "160 000"]], 0.5, 1.5, 5.6, [1.9, 1.9, 1.8], { rowH: 0.46 });
  table(s, [["Dải", "Thời lượng (s)", "Thông số xe", "Luận văn", "Động học"], ["< 0.1 g", "2 806", "64.3 (40.5)", "69.8 (48.7)", "94.6 (76.3)"], ["0.1–0.2 g", "181", "26.7 (12.5)", "44.7 (8.8)", "83.9 (23.9)"], ["0.2–0.3 g", "35", "14.6 (10.9)", "25.0 (7.1)", "50.1 (19.1)"], ["0.3–0.4 g", "9", "9.1 (12.1)", "22.1 (9.4)", "45.8 (25.7)"], ["gộp 0.1–0.4 g", "225", "20.6 (11.9)", "35.2 (8.3)", "67.5 (22.5)"]], 6.4, 1.5, 6.43, [1.45, 1.1, 1.3, 1.28, 1.3], { rowH: 0.46 });
  T(s, "NRMSE (%) của a_{y}, trong ngoặc là của γ. Hai kênh đo của xe tự lệch thang nhau 8–15 %.", 6.4, 4.45, 6.43, 0.8, { fontSize: 14, italic: true, color: C.accent5 });
}

(async () => {
  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("written", OUT);
})();
