# -*- coding: utf-8 -*-
"""Standalone thesis section 5.2 (controllers on the STM32F411: PIL compared with MIL) -> Documents/Thesis/Verification/muc5_2_PIL.txt.

Every measured number comes from PIL/results/*.csv and Documents/Thesis/figures/pil_5_2_numbers.csv (made by tools/make_fig_thesis_pil.m).
Section, figure, table and equation numbers follow the six-chapter thesis (draft/v3); section 5.1 is assumed to keep tables 5.1-5.3 and
figure 5.1 (as in the standalone muc_5_1_xacthuc of 27/11).

Run:  matlab -batch tools/make_fig_thesis_pil.m (figures and pil_5_2_numbers.csv first), then
      python -I -X utf8 tools/make_thesis_5_2.py
      python -I -X utf8 tools/txt2docx.py <txt> <docx> --thesis
      python -I -X utf8 tools/docx2pdf_word.py <docx> <pdf> --fields --save-docx
"""
import csv
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, 'PIL', 'results')
FIG = 'Documents/Thesis/figures'
OUT = os.path.join(ROOT, 'Documents', 'Thesis', 'Verification', 'muc5_2_PIL.txt')
DATE = '27/11/2026'
CTRLS = ['Map', 'PID', 'MapPID']
CASES = ['STEADY', 'SLIP', 'WEAVE']

# Size of the Release firmware that was measured (arm-none-eabi-size PIL/f411/Release/f411.elf: text 20476, data 12, bss 2004).
FLASH_BYTES = 20476 + 12
RAM_BYTES = 12 + 2004
FLASH_TOTAL = 512 * 1024
RAM_TOTAL = 128 * 1024
MINUTES_PER_CASE = 4          # closed-loop PIL of 25/11: 2102 s for nine 100 s runs (PIL/build/pil_run_progress.log)


def rows(path):
    with io.open(path, encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def sci(x):
    m, e = ('%.1e' % x).split('e')
    return r'$%s\times10^{%d}$' % (m, int(e))


def signed(x):
    s = '%+.3f' % x
    if s in ('+0.000', '-0.000'):
        return '0.000'
    return s.replace('-', '−')


def thousands(n):
    return '{:,}'.format(n).replace(',', ' ')


replay = rows(os.path.join(RES, 'PIL_replay_summary_s99999.csv'))
closed = rows(os.path.join(RES, 'PIL_closedloop_s99999.csv'))
ranking = rows(os.path.join(RES, 'PIL_ranking_s99999.csv'))
num = {r['Name']: float(r['Value']) for r in rows(os.path.join(ROOT, FIG, 'pil_5_2_numbers.csv'))}

# ---------------------------------------------------------------------------------------------- open-loop replay and timing
op = {}
for c in CTRLS:
    rr = [r for r in replay if r['Ctrl'] == c]
    assert sorted(r['Case'] for r in rr) == sorted(CASES)
    op[c] = dict(err=max(float(r['Max_chip_MIL_Nm']) for r in rr),
                 cmd=max(float(r['MaxAbs_Ta_MIL_Nm']) for r in rr),
                 rel=max(100 * float(r['Max_chip_MIL_Nm']) / float(r['MaxAbs_Ta_MIL_Nm']) for r in rr),
                 tmean=sum(float(r['Time_mean_us']) for r in rr) / len(rr),
                 tmax=max(float(r['Time_max_us']) for r in rr),
                 pct=max(float(r['Time_max_pct_of_1ms']) for r in rr),
                 steps=sum(int(r['N']) for r in rr))
assert len({op[c]['steps'] for c in CTRLS}) == 1
steps = op['Map']['steps']
rel_lag = max(op['Map']['rel'], op['MapPID']['rel'])
assert max(CTRLS, key=lambda c: op[c]['tmax']) == 'MapPID'

# ---------------------------------------------------------------------------------------------- closed loop
cl = {(r['Case'], r['Ctrl'], r['Mode']): r for r in closed}
pil_rows = [(k, cs, c) for k, (cs, c) in enumerate((cs, c) for cs in CASES for c in CTRLS)]
dE = {(cs, c): float(cl[(cs, c, 'pil')]['dE_RMS_pct']) for _, cs, c in pil_rows}
dS = {(cs, c): float(cl[(cs, c, 'pil')]['dS_pct']) for _, cs, c in pil_rows}
iE = max(dE, key=lambda k: abs(dE[k]))
iS = max(dS, key=lambda k: abs(dS[k]))
assert iE == iS, 'the text says both maxima are in the same controller and case'
pil_rank = [r for r in ranking if r['Mode'] == 'pil']
assert len(pil_rank) == 6 and all(r['SameAsMIL'] == '1' for r in pil_rank)

# ---------------------------------------------------------------------------------------------- text
t = []
w = t.append
w('[Bản lẻ của mục 5.2, ngày %s, chưa gộp vào luận văn. Số mục, hình, bảng và phương trình theo bản sáu chương; các mục, bảng và phương trình '
  'ngoài mục 5.2 được nhắc tới là của luận văn.]' % DATE)
w('')
w('5.2. Chạy bộ điều khiển trên vi điều khiển')
w('')
w('5.2.1. Cấu hình thử')
w('')
w('Mục này kiểm chứng việc cài đặt ba bộ điều khiển trên một vi điều khiển: lệnh điều khiển và các chỉ tiêu có giữ như trong mô phỏng không, và '
  'thời gian tính một bước có đủ nhỏ so với chu kỳ điều khiển 1 ms không. Phép thử theo cách PIL (Processor-In-the-Loop, bộ xử lý trong vòng mô '
  'phỏng): bộ điều khiển chạy trên chip, còn đối tượng, mô hình cảm biến, khâu giới hạn trợ lực và động cơ trợ lực vẫn chạy trong Simulink trên '
  'máy tính. Mốc so sánh là MIL (Model-In-the-Loop, mô hình trong vòng mô phỏng), tức cả vòng kín, kể cả bộ điều khiển, được mô phỏng trong '
  'Simulink như ở Chương 4.')
w('Ba bộ điều khiển được viết tay bằng ngôn ngữ C theo đúng phương trình sai phân của các khối Simulink (mục 3.3 đến 3.5), với bảng tra và hệ số '
  'xuất tự động từ tệp tham số của mô hình. Chip là STM32F411VET6 (lõi Cortex-M4 chạy 100 MHz) trên board STM32F411E-Discovery; chip tính bằng '
  'số thực đơn 32 bit, còn Simulink tính bằng số thực kép 64 bit. Máy tính trao đổi dữ liệu với chip qua mạch CP2102, chuyển từ cổng USB sang '
  'cổng nối tiếp UART (Universal Asynchronous Receiver-Transmitter, bộ truyền nhận nối tiếp không đồng bộ) (Hình 5.2). Một '
  'cáp USB thứ hai nối vào mạch ST-LINK trên board để cấp nguồn và nạp chương trình. Hình 5.3 là bố trí thực tế.')
w('')
w('[Hình 5.2: Cấu trúc hệ thử PIL. Đối tượng, mô hình cảm biến, khâu giới hạn trợ lực và động cơ trợ lực chạy trong Simulink; bộ điều khiển chạy '
  'trên vi điều khiển. | %s/Hinh_PIL_CauTruc.png@15.8]' % FIG)
w('')
w('[Hình 5.3: Bố trí thực tế của phép thử. Board STM32F411E-Discovery nối với máy tính qua cáp USB của ST-LINK và qua mạch CP2102 nối với chân '
  'PA2, PA3. | Figures/STM32_PIL.jpg@8.5]')
w('')
w('5.2.2. Vòng trao đổi dữ liệu')
w('')
w('Hình 5.4 mô tả một bước mô phỏng $k$, dài 1 ms. Máy tính lấy $T_{s,m}$, $v_m$ và $a_{y,m}$ từ mô hình cảm biến, đóng chúng cùng $T_{a,lim}$ '
  'vào một gói tin và gửi xuống chip. Mỗi gói có mã kiểm tra, nên chênh lệch giữa PIL và MIL không do lỗi truyền. Chip kiểm tra gói, tính một '
  'bước của bộ điều khiển, rồi gửi trả lệnh $T_{a,cmd}$ kèm số chu kỳ xung nhịp mà bước tính đã dùng. Simulink đưa lệnh qua khâu giới hạn trợ '
  'lực và động cơ trợ lực, tính đối tượng thêm một bước rồi lặp lại. Map chỉ dùng $T_{s,m}$ và $v_m$; PID và MapPID dùng cả bốn tín hiệu.')
w('Simulink chờ nhận được trả lời rồi mới sang bước sau. Vòng kín vì vậy không chạy theo thời gian thực (một kịch bản 100 s mất khoảng %d phút), '
  'và thời gian truyền không tạo thêm trễ trong vòng điều khiển. Riêng $T_{a,lim}$ của một bước chỉ có sau khi lệnh của bước đó đã rời bộ điều '
  'khiển, nên ở bước $k$ chip nhận $T_{a,lim}(k-1)$ và hoàn tất việc cập nhật khâu tích phân có chống bão hòa (3.30), (3.33) của bước trước rồi '
  'mới tính lệnh mới. Thứ tự này cho cùng giá trị tích phân như khối Simulink, nên không tạo thêm khác biệt giữa PIL và MIL.' % MINUTES_PER_CASE)
w('')
w('[Hình 5.4: Vòng trao đổi dữ liệu trong một bước 1 ms. | %s/Hinh_PIL_VongDuLieu.png@15.8]' % FIG)
w('')
w('5.2.3. Lệnh điều khiển và thời gian tính')
w('')
w('Phép so thứ nhất tách riêng phần tính của bộ điều khiển. Tín hiệu vào của khối bộ điều khiển được ghi lại trong lần chạy MIL, sau đó phát lại '
  'cho chip theo từng bước, và lệnh của chip được so với lệnh của MIL ở cùng bước. Hai bên nhận cùng đầu vào nên sai lệch chỉ do cách tính. Dữ '
  'liệu gồm ba kịch bản đánh giá STEADY, SLIP và WEAVE (mục 4.3), mỗi kịch bản 100 s, cảm biến có nhiễu với seed 99999 (số khởi tạo chuỗi '
  'nhiễu), tổng cộng %s bước cho mỗi bộ.' % thousands(steps))
w('')
w('@@W 13 22 18 15 15 17')
w('Bảng 5.4: Sai lệch lệnh giữa PIL và MIL khi nhận cùng đầu vào, và thời gian tính một bước trên chip.')
w(r'Bộ | Sai lệch lớn nhất của $T_{a,cmd}$ (N·m) | $|T_{a,cmd}|$ lớn nhất của MIL (N·m) | Thời gian tính trung bình (µs) | '
  r'Thời gian tính lớn nhất (µs) | Lớn nhất so với chu kỳ 1 ms (%)')
for c in CTRLS:
    o = op[c]
    w('%s | %s | %.1f | %.1f | %.1f | %.2f' % (c, sci(o['err']), o['cmd'], o['tmean'], o['tmax'], o['pct']))
w('')
w('Lệnh của PID trên chip lệch MIL không quá %s N·m. Map và MapPID lệch tới %s và %s N·m, nhiều nhất khoảng %.2f %% của lệnh lớn nhất trong cùng '
  'kịch bản. Hai bộ này có khâu bù sớm – trễ pha (3.22), (3.23) mà PID không có. Ở dạng sai phân, đầu ra của khâu là tổng các tích với hệ số '
  '%.2f, −%.2f và %.2f, trong khi tổng ba hệ số chỉ là %.4f; các tích lớn gần như triệt tiêu nhau, và sai số làm tròn của số thực đơn được '
  'trạng thái chậm của khâu (hằng số thời gian %.0f ms) cộng dồn lại. Giải thích này là ước lượng bậc độ lớn, chưa được tách bằng một phép thử '
  'riêng.' % (sci(op['PID']['err']), sci(op['Map']['err']), sci(op['MapPID']['err']), rel_lag, num['leadlag_b0'], -num['leadlag_b1'],
              num['leadlag_b2'], num['leadlag_bsum'], num['leadlag_tau_slow_ms']))
w('Thời gian tính được đo trên chip bằng bộ đếm chu kỳ xung nhịp, chỉ quanh phần tính của bộ điều khiển, không gồm thời gian truyền. MapPID tốn '
  'nhiều nhất vì chạy cả hai nhánh: trung bình %.1f µs và lớn nhất %.1f µs, tức %.2f %% của chu kỳ 1 ms. Chương trình chứa cả ba bộ dùng %s '
  'byte bộ nhớ Flash (%.1f %% của 512 KB) và %s byte RAM cấp phát tĩnh, gồm cả phần dành cho ngăn xếp và vùng nhớ động (%.1f %% của 128 KB).'
  % (op['MapPID']['tmean'], op['MapPID']['tmax'], op['MapPID']['pct'], thousands(FLASH_BYTES), 100.0 * FLASH_BYTES / FLASH_TOTAL,
     thousands(RAM_BYTES), 100.0 * RAM_BYTES / RAM_TOTAL))
w('')
w('5.2.4. So sánh trong vòng kín')
w('')
w('Phép so thứ hai chạy vòng kín: MIL và PIL chạy cùng ba kịch bản với cùng chuỗi nhiễu, và mỗi lần chạy được chấm bằng sai số bám $E_{RMS}$ '
  r'(4.10) và độ ồn $S$ như ở mục 4.3. Chênh lệch tương đối $\Delta$ tính theo (4.12), với A là PIL và B là MIL; $\Delta$ dương nghĩa là PIL có '
  'chỉ tiêu lớn hơn.')
w('PIL chỉ chạy với seed 99999, một trong năm seed của Chương 4, nên các giá trị trong Bảng 5.5 khác giá trị trung bình năm seed ở Chương 4.')
w('')
w('@@W 15 13 12 12 12 12 12 12')
w('Bảng 5.5: Sai số bám và độ ồn trong vòng kín của MIL và PIL, tính trên khoảng 2 đến 100 s, seed 99999.')
w(r'Kịch bản | Bộ | $E_{RMS}$ của MIL (N·m) | $E_{RMS}$ của PIL (N·m) | $\Delta$ (%) | $S$ của MIL (N·m) | $S$ của PIL (N·m) | $\Delta$ (%)')
for cs in CASES:
    for c in CTRLS:
        a, b = cl[(cs, c, 'mil')], cl[(cs, c, 'pil')]
        w('%s | %s | %.4f | %.4f | %s | %.4f | %.4f | %s' % (cs, c, float(a['E_RMS_Nm']), float(b['E_RMS_Nm']), signed(dE[(cs, c)]),
                                                          float(a['S_Nm']), float(b['S_Nm']), signed(dS[(cs, c)])))
w('')
w('$E_{RMS}$ của PIL lệch MIL không quá %.3f %% và $S$ không quá %.3f %%, cả hai giá trị lớn nhất đều ở %s trong %s (Bảng 5.5). Thứ tự của ba bộ '
  'theo $E_{RMS}$ và theo $S$ trong từng kịch bản giống nhau giữa MIL và PIL.' % (abs(dE[iE]), abs(dS[iS]), iE[1], iE[0]))
w('Hình 5.5 vẽ hiệu giữa mô-men trợ lực của PIL và của MIL, $\\Delta T_a$, cho MapPID trong SLIP. Phần lớn thời gian hiệu này gần bằng không: '
  '%.0f %% số mẫu lệch dưới 0.01 N·m. Phần còn lại chủ yếu là những xung ngắn, lớn nhất %.2f N·m ở khoảng giây 42; sau xung lớn nhất đó hai lần '
  'chạy còn lệch nhau cỡ 0.1 N·m đến khoảng giây 44.' % (num['slip_pct_below_0p01_MapPID'], num['slip_spike_max_MapPID']))
w('Độ cao của các xung phù hợp với việc bộ lượng tử hóa của cảm biến làm tròn sang hai mức khác nhau: khi tín hiệu nằm sát ranh giới giữa hai mức, '
  'một chênh lệch rất nhỏ giữa hai lần chạy cũng đủ để $T_{s,m}$ khác nhau một mức. Một mức 0.01 N·m (Bảng 3.1), qua độ lợi tức thời của bộ điều '
  'khiển và động cơ trợ lực (3.9), làm $T_a$ thay đổi khoảng %.2f N·m, và %d trong %d xung cao hơn 0.15 N·m nằm trong khoảng 0.24 đến 0.32 N·m. '
  'Vì vậy vòng kín được so bằng chỉ tiêu chứ không so từng mẫu.'
  % (num['flip_jump_MapPID'], num['slip_peaks_near_jump_MapPID'], num['slip_peaks_over_0p15_MapPID']))
w('')
w('[Hình 5.5: Hiệu mô-men trợ lực giữa PIL và MIL của MapPID trong SLIP, $\\Delta T_a=T_{a,PIL}-T_{a,MIL}$, seed 99999, bản ghi 10 ms; vùng xám '
  'là các khoảng $\\mu<0.8$. | %s/Hinh_PIL_SLIP.png@15.8]' % FIG)
w('')
w('Phép thử này chỉ kiểm việc cài đặt và thời gian tính của bộ điều khiển. Vòng kín chạy chờ từng bước với một chuỗi nhiễu, chưa có cảm biến, '
  'động cơ hay mạng truyền thông thật trong vòng; những phần đó thuộc thử nghiệm HIL (Hardware-in-the-Loop, phần cứng trong vòng).')
w('')

io.open(OUT, 'w', encoding='utf-8', newline='\n').write('\n'.join(t))
print('wrote', OUT)
for c in CTRLS:
    print(c, {k: (round(v, 6) if isinstance(v, float) else v) for k, v in op[c].items()})
print('max |dE| %.4f at %s, max |dS| %.4f at %s, rel_lag %.4f %%' % (abs(dE[iE]), iE, abs(dS[iS]), iS, rel_lag))
