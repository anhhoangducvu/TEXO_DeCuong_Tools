# -*- coding: utf-8 -*-
"""Vẽ sơ đồ cho đề cương QLDA: sơ đồ tổ chức, lưu đồ theo bên thực hiện, biểu đồ huy động nhân sự.
Người xây dựng: Hoàng Đức Vũ – Trưởng phòng Kỹ thuật, Công ty CP TEXO Tư vấn và Đầu tư."""
import io
import os
from PIL import Image, ImageDraw, ImageFont

S = 2                                   # hệ số nét
NAVY, BLUE, LB, GR, TX, OR = (31, 56, 100), (46, 84, 150), (234, 241, 250), (150, 160, 175), (35, 35, 35), (190, 105, 20)
_CAND = {False: ["times.ttf", "Times New Roman.ttf", "LiberationSerif-Regular.ttf", "DejaVuSerif.ttf"],
         True: ["timesbd.ttf", "Times New Roman Bold.ttf", "LiberationSerif-Bold.ttf", "DejaVuSerif-Bold.ttf"]}
_DIRS = ["", "C:/Windows/Fonts/", "/usr/share/fonts/truetype/liberation/", "/usr/share/fonts/truetype/dejavu/", "/Library/Fonts/", "/System/Library/Fonts/Supplemental/"]
_cache = {}


def F(sz, b=False):
    if (sz, b) not in _cache:
        for d in _DIRS:
            for n in _CAND[b]:
                try:
                    _cache[(sz, b)] = ImageFont.truetype(d + n, sz * S)
                    return _cache[(sz, b)]
                except OSError:
                    pass
        raise RuntimeError("Không tìm thấy phông chữ có dấu tiếng Việt (Times New Roman, Liberation, DejaVu).")
    return _cache[(sz, b)]


class Ve:
    def __init__(self, w, h):
        self.im = Image.new("RGB", (int(w * S), int(h * S)), "white")
        self.d = ImageDraw.Draw(self.im)

    def wrap(self, t, f, w):
        out = []
        for para in t.split("\n"):
            cur = ""
            for x in para.split():
                if cur and self.d.textlength(cur + " " + x, font=f) > w * S:
                    out.append(cur); cur = x
                else:
                    cur = (cur + " " + x).strip()
            out.append(cur)
        return out

    def box(self, x, y, w, h, title="", lines=(), fill="white", ec=NAVY, ts=20, ls=18, pad=8, lw=2):
        self.d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=fill, outline=ec, width=lw * S)
        T = self.wrap(title, F(ts, True), w - 2 * pad) if title else []
        L = [z for l in lines for z in self.wrap(l, F(ls), w - 2 * pad)]
        tot = len(T) * (ts + 4) + len(L) * (ls + 4)
        yy = y + (h - tot) / 2
        for t in T:
            self.d.text(((x + w / 2) * S, yy * S), t, font=F(ts, True), fill=NAVY, anchor="ma"); yy += ts + 4
        for t in L:
            self.d.text(((x + w / 2) * S, yy * S), t, font=F(ls), fill=TX, anchor="ma"); yy += ls + 4

    def cao(self, title, lines, w, ts=20, ls=18, pad=8):
        T = self.wrap(title, F(ts, True), w - 2 * pad) if title else []
        L = [z for l in lines for z in self.wrap(l, F(ls), w - 2 * pad)]
        return len(T) * (ts + 4) + len(L) * (ls + 4) + 18

    def line(self, pts, c=NAVY, dash=False, arrow=False, lw=2):
        for (a, b), (e, g) in zip(pts, pts[1:]):
            if dash:
                n = max(1, int(max(abs(e - a), abs(g - b)) / 11))
                for i in range(n):
                    p, q = i / n, (i + .6) / n
                    self.d.line([(a + (e - a) * p) * S, (b + (g - b) * p) * S, (a + (e - a) * q) * S, (b + (g - b) * q) * S], fill=c, width=lw * S)
            else:
                self.d.line([a * S, b * S, e * S, g * S], fill=c, width=lw * S)
        if arrow:
            (a, b), (e, g) = pts[-2:]
            k, m = 10, 6
            if abs(e - a) < .5:
                s = 1 if g > b else -1
                P = [(e, g), (e - m, g - s * k), (e + m, g - s * k)]
            else:
                s = 1 if e > a else -1
                P = [(e, g), (e - s * k, g - m), (e - s * k, g + m)]
            self.d.polygon([(x * S, y * S) for x, y in P], fill=c)

    def text(self, x, y, t, sz=18, b=False, c=TX, anchor="la"):
        self.d.text((x * S, y * S), t, font=F(sz, b), fill=c, anchor=anchor)

    def png(self):
        o = io.BytesIO(); self.im.save(o, "PNG"); o.seek(0)
        return o


def to_chuc(cdt, gd, qlda, tvgs, ben, tvgs_ten=None):
    """cdt, gd: chuỗi; qlda, tvgs: danh sách dòng; ben: [(tên bên, [dòng])] tối đa 4; tvgs_ten: tên đơn vị TVGS ngoài TEXO."""
    W = 1000
    v = Ve(10, 10)
    ngoai = tvgs_ten is not None
    if ngoai:
        ben = [("TƯ VẤN GIÁM SÁT", [tvgs_ten])] + ben[:3]
    ben = ben[:4]
    wq = 312
    h2 = max(v.cao("BỘ PHẬN QLDA", qlda, wq), 0 if ngoai else v.cao("ĐOÀN TƯ VẤN GIÁM SÁT", tvgs, wq), 90)
    hc = v.cao("CHỦ ĐẦU TƯ", [cdt], 400)
    wb = min(300, (W - 10 - 18 * (len(ben) - 1)) / len(ben))
    hb = max(v.cao(t, l, wb) for t, l in ben)
    y1 = 8 + hc + 40; y2 = y1 + 40; y3 = y2 + 66 + 40; y4 = y3 + h2 + 16; y5 = y4 + 100
    v = Ve(W, y5 + hb + 50)
    v.box(300, 8, 400, hc, "CHỦ ĐẦU TƯ", [cdt], fill=LB)
    v.d.rectangle([165 * S, y1 * S, 835 * S, y4 * S], fill=(248, 250, 253), outline=NAVY, width=2 * S)
    v.text(500, y1 + 8, "CÔNG TY CỔ PHẦN TEXO TƯ VẤN VÀ ĐẦU TƯ", 20, True, NAVY, "ma")
    v.box(340, y2, 320, 66, "GIÁM ĐỐC QUẢN LÝ DỰ ÁN", [gd], fill=LB)
    v.line([(500, 8 + hc), (500, y1)], arrow=True)
    if ngoai:
        v.box(344, y3, wq, h2, "BỘ PHẬN QLDA", qlda); v.line([(500, y2 + 66), (500, y3)], arrow=True); src = [500]
    else:
        v.box(178, y3, wq, h2, "BỘ PHẬN QLDA", qlda); v.box(510, y3, wq, h2, "ĐOÀN TƯ VẤN GIÁM SÁT", tvgs)
        m = y3 - 20
        v.line([(500, y2 + 66), (500, m)]); v.line([(334, m), (666, m)])
        v.line([(334, m), (334, y3)], arrow=True); v.line([(666, m), (666, y3)], arrow=True); src = [334, 666]
    n = len(ben)
    gap = (W - 10 - wb * n) / (n - 1) if n > 1 else 0
    X = [5 + i * (wb + gap) for i in range(n)]
    c1 = [x + wb * .36 for x in X]; c1[-1] = X[-1] + wb * .64
    c2 = [x + wb * .64 for x in X]; c2[-1] = X[-1] + wb * .36
    yh, yo = y5 - 32, y4 + 36
    L_, R_ = min(c1[0], 140), max(c1[-1], 860)
    v.line([(300, 8 + hc / 2), (L_, 8 + hc / 2), (L_, yh)]); v.line([(700, 8 + hc / 2), (R_, 8 + hc / 2), (R_, yh)]); v.line([(L_, yh), (R_, yh)])
    for x in c1: v.line([(x, yh), (x, y5)], arrow=True)
    for x in src: v.line([(x, y4), (x, yo)], OR, True)
    v.line([(min(c2 + src), yo), (max(c2 + src), yo)], OR, True)
    for x in c2: v.line([(x, yo), (x, y5)], OR, True, True)
    for x, (t, l) in zip(X, ben): v.box(x, y5, wb, hb, t.upper(), l)
    y = y5 + hb + 28
    v.line([(120, y), (180, y)]); v.text(190, y, "Quan hệ hợp đồng", 18, anchor="lm")
    v.line([(520, y), (580, y)], OR, True); v.text(590, y, "Theo dõi, kiểm tra, điều phối", 18, anchor="lm")
    return v.png()


TEN = {"CĐT": "Chủ đầu tư", "QLDA": "QLDA", "TVGS": "TVGS", "Thiết kế": "Thiết kế", "Nhà thầu": "Nhà thầu"}
THU_TU = ["Nhà thầu", "TVGS", "QLDA", "Thiết kế", "CĐT"]


def luu_do(buoc):
    """Lưu đồ: mỗi cột một bên, mỗi hàng một bước; mũi tên nét đứt là trả lại khi không đạt."""
    lanes = [x for x in THU_TU if any(b["ai"] == x for b in buoc)]
    W, L0 = 1000, 6
    w = (W - 60 - L0) / len(lanes)
    tmp = Ve(10, 10)
    bw = min(w - 40, 230)
    hs = [max(54, tmp.cao("", [f"{i}. {b['viec']}"], bw, ls=19)) for i, b in enumerate(buoc, 1)]
    H = 44 + sum(h + 34 for h in hs) + 40
    v = Ve(W, H)
    cx = {}
    for i, l in enumerate(lanes):
        x = L0 + i * w
        v.d.rectangle([x * S, 0, (x + w) * S, 36 * S], fill=BLUE, outline="white", width=S)
        v.text(x + w / 2, 18, TEN[l].upper(), 18, True, "white", "mm")
        v.d.rectangle([x * S, 36 * S, (x + w) * S, (H - 36) * S], fill=(248, 250, 253) if i % 2 == 0 else "white", outline=(215, 222, 232), width=S)
        cx[l] = x + w / 2
    y = 56; pos = []
    for b, h in zip(buoc, hs):
        pos.append((cx[b["ai"]], y, h)); y += h + 34
    # mũi tên chính
    for (x1, ya, ha), (x2, yb, hb) in zip(pos, pos[1:]):
        if abs(x1 - x2) < 1:
            v.line([(x1, ya + ha), (x1, yb)], arrow=True)
        else:
            m = ya + ha + 15
            v.line([(x1, ya + ha), (x1, m), (x2, m), (x2, yb)], arrow=True)
    # trả lại
    k = 0
    for i, b in enumerate(buoc):
        if b.get("tra"):
            x1, ya, ha = pos[i]; x2, yb, hb = pos[b["tra"] - 1]
            r = W - 46 + (k % 3) * 14; k += 1
            v.line([(x1 + bw / 2, ya + ha / 2), (r, ya + ha / 2), (r, yb + hb / 2 - 8), (x2 + bw / 2, yb + hb / 2 - 8)], OR, True, True)
    for i, (b, (x, ya, h)) in enumerate(zip(buoc, pos), 1):
        v.box(x - bw / 2, ya, bw, h, "", [f"{i}. {b['viec']}"], fill=LB if b.get("tra") else "white", ls=19)
    yy = H - 18
    v.line([(20, yy), (70, yy)], arrow=True); v.text(80, yy, "Chuyển bước tiếp", 17, anchor="lm")
    if k:
        v.line([(330, yy), (380, yy)], OR, True, True); v.text(390, yy, "Trả lại khi chưa đạt", 17, anchor="lm")
        v.d.rectangle([620 * S, (yy - 9) * S, 650 * S, (yy + 9) * S], fill=LB, outline=NAVY, width=S); v.text(660, yy, "Bước có kiểm tra đạt, chưa đạt", 17, anchor="lm")
    return v.png()


def nhan_su(rows, tong, moc=()):
    """rows: [(tên, chức danh, [[từ, đến], …])]; tong: tổng số tháng; moc: [(tên giai đoạn, từ, đến)]."""
    W, x0 = 1000, 330
    c = (W - x0 - 60) / tong
    rh = 44
    H = 34 + 28 * len(moc) + rh * len(rows) + 16
    v = Ve(W, H)
    y = 2
    for i in range(tong):
        v.d.rectangle([(x0 + i * c) * S, y * S, (x0 + (i + 1) * c) * S, (y + 28) * S], fill=BLUE, outline="white", width=S)
        v.text(x0 + (i + .5) * c, y + 14, str(i + 1), 13 if tong > 24 else 15, True, "white", "mm")
    v.text(8, y + 14, "Tháng", 17, True, NAVY, "lm"); v.text(W - 28, y + 14, "Cộng", 16, True, NAVY, "mm")
    y += 32
    for t, a, b in moc:
        v.text(8, y + 13, t, 16, anchor="lm")
        v.d.rectangle([(x0 + (a - 1) * c) * S, (y + 5) * S, (x0 + b * c) * S, (y + 21) * S], fill=(200, 208, 220)); y += 28
    for ten, cd, ks in rows:
        v.d.line([0, y * S, W * S, y * S], fill=(215, 222, 232), width=S)
        v.text(8, y + 12, ten, 18, True, NAVY, "lm"); v.text(8, y + 32, cd, 15, anchor="lm")
        for a, b in ks:
            v.d.rectangle([(x0 + (a - 1) * c) * S, (y + 9) * S, (x0 + b * c) * S, (y + rh - 9) * S], fill=BLUE)
        v.text(W - 28, y + rh / 2, str(sum(b - a + 1 for a, b in ks)), 18, True, NAVY, "mm"); y += rh
    v.d.line([0, y * S, W * S, y * S], fill=(215, 222, 232), width=S)
    return v.png()
