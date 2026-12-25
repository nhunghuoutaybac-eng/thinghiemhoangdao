"""Thí Nghiệm Hoang Đảo - mô phỏng 2 nhóm người trên một hòn đảo trong N năm.

Mô hình theo từng cá nhân, bước 1 năm. Mọi con số và sự kiện trong video lấy từ log của file này.
Luật chơi (công khai trong video):
- Đảo có 3 nguồn thức ăn: hái lượm (rừng), đánh cá (biển), trồng trọt (cần phát minh).
  Rừng và cá tự hồi phục nhưng cạn nếu khai thác quá mức.
- Mỗi người cần 1 suất ăn/năm (trẻ em 0,6). Thiếu ăn làm tăng tỉ lệ chết và giảm sinh.
- Dư thừa được tích trữ; đồ dự trữ hỏng dần trừ khi biết phơi/xông khói, làm gốm.
- Phụ nữ 16-45 tuổi có thể sinh con; tỉ lệ sinh phụ thuộc lương thực.
- Mỗi nhóm có văn hóa: kỹ năng thực hành, hiểu biết lý thuyết, khả năng học, tính tiết kiệm, tinh thần hợp tác.
  Trẻ em thừa hưởng văn hóa cha mẹ; kiến thức truyền miệng bị mai một qua mỗi thế hệ nếu chưa có chữ viết.
- Phát minh được tích lũy qua 'điểm nghiên cứu' (số người lớn x hiểu biết).
- Thiên tai ngẫu nhiên: bão, hạn hán, dịch bệnh.
- Hai nhóm sống ở 2 đầu đảo; gặp nhau khi đi thám hiểm hoặc khi dân số lan rộng.
  Sau đó quan hệ có thể là giao thương, kết hôn chéo, hoặc xung đột khi đói.
"""
import random, math, json, sys
from dataclasses import dataclass, field

# ---------- Cấu hình nhóm ----------
GROUPS = {
    "GZ": dict(name="Gen Z", age=(16, 29), practical=0.35, theory=0.60, learn=0.70,
               saving=0.30, coop=0.60),
    "8X": dict(name="8x", age=(37, 46), practical=0.65, theory=0.55, learn=0.50,
               saving=0.60, coop=0.55),
}

# Luật bổ sung theo tập (mặc định tắt để các tập cũ chạy lại y hệt). Tập 3: "feast" -
# phần dư không cất trữ được ăn tiêu ngay, giúp ăn no hơn nên sinh nhiều con hơn (tối đa +40%).
# Tập 4: "social" - chỉ số 'mingle' (0..1, độ hướng ngoại, di truyền như văn hóa):
#   ghép đôi nhanh hơn, đi thám hiểm gặp làng kia sớm hơn, nhưng dịch bệnh lây mạnh hơn
#   (hệ số 0,4 + 1,2 x mingle) và ít thời gian tập trung nghiên cứu (0,7 + 0,6 x (1 - mingle)).
# Tập 5: "know" - mỗi nhóm mang theo kiến thức nghề từ đất liền (danh sách 'start_inv' trong config nhóm):
#   các phát minh đó có ngay từ năm 0 (vẫn cần đủ kỹ năng thực hành tối thiểu để dùng).
RULES = {}

INVENTIONS = [
    # key, tên, điểm cần, nhu cầu kỹ năng thực hành tối thiểu
    ("traps", "Bẫy cá và lưới đan", 40, 0.30),
    ("smoking", "Phơi khô, xông khói thực phẩm", 70, 0.30),
    ("herbal", "Thuốc thảo dược và đun sôi nước", 90, 0.25),
    ("pottery", "Làm gốm", 160, 0.40),
    ("farming", "Trồng khoai môn và kê", 260, 0.40),
    ("boats", "Thuyền độc mộc đánh cá xa bờ", 420, 0.45),
    ("writing", "Chữ viết khắc trên gỗ", 700, 0.30),
    ("irrigation", "Thủy lợi, ruộng bậc thang", 1100, 0.50),
    ("calendar", "Lịch mùa vụ", 1500, 0.30),
    ("kiln", "Lò nung nhiệt độ cao, gạch", 2400, 0.55),
    ("reforest", "Trồng lại rừng có kế hoạch", 3000, 0.40),
    ("school", "Trường học truyền dạy chữ và kiến thức", 4200, 0.30),
    ("sail", "Thuyền buồm đi biển xa", 6500, 0.60),
]


@dataclass
class P:
    pid: int
    sex: str
    age: int
    gz: float          # tỉ lệ dòng máu Gen Z (0..1)
    culture: dict      # các chỉ số văn hóa
    partner: int = -1
    alive: bool = True
    side: str = "W"    # W: bờ tây (Gen Z đổ bộ), E: bờ đông (8x đổ bộ)


class Island:
    def __init__(self, seed, years=1000, n_each=100, groups=None):
        global GROUPS
        if groups:
            GROUPS = groups
        self.r = random.Random(seed)
        self.seed = seed
        self.years = years
        self.people = []
        self.by_id = {}
        self.nid = 0
        self.year = 0
        self.events = []
        self.stats = []
        # tài nguyên mỗi bờ: rừng, cá (đơn vị suất ăn có thể khai thác bền vững)
        self.forest = {"W": 1000.0, "E": 1000.0}
        self.forest_cap = {"W": 1000.0, "E": 1000.0}
        self.fish = {"W": 700.0, "E": 700.0}
        self.fish_cap = {"W": 700.0, "E": 700.0}
        self.land_cap = {"W": 520.0, "E": 520.0}
        self.farmland = {"W": 0.0, "E": 0.0}
        self.store = {"W": 0.0, "E": 0.0}
        self.feast = {"W": 0.0, "E": 0.0}
        self.points = {"W": 0.0, "E": 0.0}
        self.inv = {"W": set(), "E": set()}
        self.contact = None
        self.ratio = {}
        self.trust = 0.3
        self.merged = False
        self.first = {}
        for g, side in (("GZ", "W"), ("8X", "E")):
            c = GROUPS[g]
            for i in range(n_each):
                cult = {k: c[k] for k in ("practical", "theory", "learn", "saving", "coop")}
                if RULES.get("social"):
                    cult["mingle"] = c.get("mingle", 0.5)
                self.add(P(self.next(), "F" if i % 2 else "M", self.r.randint(*c["age"]),
                           1.0 if g == "GZ" else 0.0, dict(cult), side=side))
        self.start_inv = {}
        if RULES.get("know"):
            for g, side in (("GZ", "W"), ("8X", "E")):
                ks = [k for k, name, cost, np_ in INVENTIONS if k in GROUPS[g].get("start_inv", []) and GROUPS[g]["practical"] >= np_]
                self.inv[side].update(ks)
                self.start_inv[side] = ks
        self.pair_up()

    def next(self):
        self.nid += 1
        return self.nid

    def add(self, p):
        self.people.append(p)
        self.by_id[p.pid] = p

    def log(self, kind, text, **data):
        self.events.append(dict(year=self.year, kind=kind, text=text, **data))

    def alive(self, side=None):
        return [p for p in self.people if p.alive and (side is None or p.side == side)]

    def lineage(self, side=None):
        a = self.alive(side)
        return sum(p.gz for p in a), sum(1 - p.gz for p in a)

    # ---------- ghép đôi ----------
    def pair_up(self):
        r = self.r
        cross_ok = self.contact is not None and self.trust >= 0.55
        groups = [self.alive()] if (self.merged or cross_ok) else [self.alive("W"), self.alive("E")]
        for pool in groups:
            men = [p for p in pool if p.sex == "M" and p.partner < 0 and 16 <= p.age <= 60]
            women = [p for p in pool if p.sex == "F" and p.partner < 0 and 16 <= p.age <= 50]
            r.shuffle(men)
            r.shuffle(women)
            for f in women:
                for m in men:
                    if m.partner >= 0 or abs(m.age - f.age) > 12:
                        continue
                    cross = m.side != f.side
                    if cross and not self.merged and r.random() > 0.25:
                        continue
                    if RULES.get("social") and r.random() > 0.3 + 0.7 * (f.culture.get("mingle", 0.5) + m.culture.get("mingle", 0.5)) / 2:
                        continue
                    m.partner, f.partner = f.pid, m.pid
                    if cross:
                        m.side = f.side
                    if (m.gz > 0.5) != (f.gz > 0.5) and "mixed_marriage" not in self.first:
                        self.first["mixed_marriage"] = self.year
                        self.log("milestone", f"Đám cưới đầu tiên giữa người gốc {GROUPS['GZ']['name']} và người gốc {GROUPS['8X']['name']}")
                    break

    # ---------- một năm ----------
    def step(self):
        self.year += 1
        r = self.r
        sides = ("W", "E")
        disaster = self.disasters()
        for s in sides:
            pop = self.alive(s)
            if not pop:
                continue
            adults = [p for p in pop if 15 <= p.age <= 62]
            elders = [p for p in pop if 63 <= p.age <= 72]
            cult = self.avg_culture(pop)
            inv = self.inv[s]
            tool = 1.0 + 0.25 * ("traps" in inv) + 0.35 * ("boats" in inv)
            # lao động chia theo nguồn
            n = len(adults) + 0.5 * len(elders)
            farm_share = 0.0
            if "farming" in inv:
                farm_share = 0.45 + 0.15 * ("irrigation" in inv)
            work = n * (0.55 + 0.6 * cult["practical"]) * disaster.get("work", 1.0)
            # trồng trọt
            land_per = 1.6 * (1 + 0.6 * ("irrigation" in inv) + 0.2 * ("calendar" in inv))
            farm_food = min(work * farm_share * land_per, self.land_cap[s] * (1 + 0.6 * ('irrigation' in inv))) * disaster.get("crop", 1.0)
            self.farmland[s] = max(self.farmland[s], work * farm_share)
            # hái lượm + cá: lợi suất giảm khi tài nguyên cạn
            rest = work * (1 - farm_share)
            want_forest = rest * 0.55 * 1.5
            want_fish = rest * 0.45 * 1.5 * tool
            got_forest = min(want_forest, self.forest[s] * 0.6) * disaster.get("forest", 1.0)
            got_fish = min(want_fish, self.fish[s] * 0.6)
            self.forest[s] -= got_forest * 0.8
            self.fish[s] -= got_fish * 0.8
            food = farm_food + got_forest + got_fish
            need = sum(1.0 if p.age >= 12 else 0.6 for p in pop)
            # tích trữ
            spoil = 0.55 - 0.2 * ("smoking" in inv) - 0.2 * ("pottery" in inv)
            self.store[s] *= (1 - spoil)
            self.store[s] *= disaster.get("store", 1.0)
            avail = food + self.store[s]
            ratio = avail / need if need else 1
            eat = min(avail, need)
            surplus = avail - eat
            self.store[s] = surplus * (0.35 + 0.65 * cult["saving"])
            self.feast[s] = min(0.4, surplus * (1 - cult["saving"]) / need) if (RULES.get("feast") and need) else 0.0
            # giao thương sau khi tiếp xúc
            if self.contact and not self.merged and self.trust > 0.4:
                pass
            self.record_hunger(s, ratio)
            self.ratio[s] = ratio
            # nghiên cứu
            if "writing" in inv:
                mem = 1.0
            else:
                mem = 0.996
            focus = (0.7 + 0.6 * (1 - self.mingle(pop))) if RULES.get("social") else 1.0
            self.points[s] = self.points[s] * mem + n * cult["theory"] * (0.4 + cult["learn"]) * 0.12 * min(ratio, 1.2) * focus
            for key, name, cost, need_prac in INVENTIONS:
                if key not in inv and self.points[s] >= cost and cult["practical"] >= need_prac:
                    inv.add(key)
                    who = self.side_name(s)
                    self.log("invention", f"{who} phát minh: {name}", side=s, key=key)
            # nhân khẩu
            self.demography(s, ratio, cult, disaster)
            # hồi phục tài nguyên
            self.forest[s] += 0.5 * self.forest[s] * (1 - self.forest[s] / self.forest_cap[s]) + (5 if 'reforest' not in inv else 45)
            self.fish[s] += 0.6 * self.fish[s] * (1 - self.fish[s] / self.fish_cap[s]) + 5
            self.forest[s] = min(self.forest[s], self.forest_cap[s])
            self.fish[s] = min(self.fish[s], self.fish_cap[s])
        self.culture_drift()
        self.relations()
        self.late_game()
        if self.year % 3 == 0:
            self.pair_up()
        self.snapshot(disaster)

    def side_name(self, s):
        if self.merged:
            return "Cả đảo"
        gz, ex = self.lineage(s)
        return f"Làng {GROUPS['GZ']['name']} (bờ tây)" if s == "W" else f"Làng {GROUPS['8X']['name']} (bờ đông)"

    def mingle(self, pop):
        return sum(p.culture.get("mingle", 0.5) for p in pop) / max(1, len(pop))

    def avg_culture(self, pop):
        keys = ("practical", "theory", "learn", "saving", "coop")
        return {k: sum(p.culture[k] for p in pop) / len(pop) for k in keys}

    def record_hunger(self, s, ratio):
        key = f"famine_{s}"
        if ratio < 0.75:
            if key not in self.first:
                self.first[key] = self.year
                self.log("crisis", f"{self.side_name(s)} trải qua nạn đói đầu tiên (lương thực chỉ đủ {ratio*100:.0f}%)", side=s)
            elif self.r.random() < 0.15:
                self.log("crisis", f"{self.side_name(s)} thiếu ăn, chỉ đủ {ratio*100:.0f}% nhu cầu", side=s)

    def disasters(self):
        r, d = self.r, {}
        if r.random() < 0.06:
            d.update(store=0.3, work=0.85)
            self.log("disaster", "Bão lớn quét qua đảo, cuốn mất phần lớn lương thực dự trữ")
            d["name"] = "bão"
        if r.random() < 0.03:
            d.update(forest=0.5, crop=0.5)
            self.log("disaster", "Hạn hán: rừng và mùa màng giảm một nửa")
            d["name"] = "hạn hán"
        if r.random() < 0.025:
            d["epidemic"] = r.uniform(0.08, 0.25)
            self.log("disaster", "Dịch bệnh bùng phát")
            d["name"] = "dịch bệnh"
        return d

    def demography(self, s, ratio, cult, disaster):
        r = self.r
        pop = self.alive(s)
        inv = self.inv[s]
        hunger = max(0.0, 1 - ratio)
        deaths = 0
        epi = disaster.get("epidemic", 0) * (0.45 if "herbal" in inv else 1.0)
        if RULES.get("social") and epi:
            epi *= 0.4 + 1.2 * self.mingle(pop)
            self.epi_hit = getattr(self, "epi_hit", {})
            self.epi_hit.setdefault(self.year, {})[s] = len(pop)
        for p in pop:
            p.age += 1
            if p.age < 5:
                base = 0.07 * (0.6 if "herbal" in inv else 1.0)
            elif p.age < 50:
                base = 0.008
            else:
                base = 0.008 * math.exp((p.age - 50) / 9.5)
            q = base + hunger * (0.35 if p.age < 5 or p.age > 60 else 0.18) + epi * (1.5 if p.age > 55 or p.age < 5 else 0.6)
            if r.random() < min(q, 0.95):
                p.alive = False
                deaths += 1
                if p.partner >= 0:
                    o = self.by_id.get(p.partner)
                    if o:
                        o.partner = -1
        if RULES.get("social") and epi:
            self.log("epidemic", f"Năm có dịch, {self.side_name(s)} mất {deaths}/{len(pop)} người", side=s, deaths=deaths, pop=len(pop))
        # sinh
        births = 0
        women = [p for p in self.alive(s) if p.sex == "F" and 16 <= p.age <= 45 and p.partner >= 0]
        for f in women:
            m = self.by_id.get(f.partner)
            if not m or not m.alive:
                f.partner = -1
                continue
            fert = 0.30 * (1.0 if f.age < 35 else 0.45 if f.age < 41 else 0.15)
            fert *= min(1.15, max(0.15, ratio)) * (1 + self.feast.get(s, 0.0))
            if r.random() < fert:
                births += 1
                child_c = {}
                for k in f.culture:
                    v = (f.culture[k] + m.culture[k]) / 2
                    child_c[k] = v
                gz = (f.gz + m.gz) / 2
                self.add(P(self.next(), r.choice("MF"), 0, gz, child_c, side=f.side))
        if births and f"birth_{s}" not in self.first:
            self.first[f"birth_{s}"] = self.year
            self.log("milestone", f"Em bé đầu tiên chào đời ở {self.side_name(s)}", side=s)

    def culture_drift(self):
        # kỹ năng thực hành tăng dần nhờ làm việc; lý thuyết mai một nếu chưa có chữ viết
        for p in self.alive():
            inv = self.inv[p.side]
            c = p.culture
            if 8 <= p.age <= 40:
                c["practical"] += (0.9 - c["practical"]) * 0.03 * (0.5 + c["learn"])
            if p.age == 1:  # lúc sinh ra: truyền miệng
                loss = 0.0 if "writing" in inv else 0.06
                c["theory"] = max(0.12, c["theory"] * (1 - loss))
            if "writing" in inv:
                c["theory"] += (0.8 - c["theory"]) * (0.004 if "school" not in inv else 0.02)

    def relations(self):
        r = self.r
        if self.merged:
            return
        W, E = self.alive("W"), self.alive("E")
        if not W or not E:
            gone = GROUPS["8X"]["name"] if not E else GROUPS["GZ"]["name"]
            if "extinct" not in self.first:
                self.first["extinct"] = self.year
                self.log("milestone", f"Làng {gone} không còn ai sống sót")
            return
        if self.contact is None:
            explore = 0.02 + 0.03 * ("boats" in self.inv["W"] or "boats" in self.inv["E"]) + (len(W) + len(E)) / 6000
            if RULES.get("social"):
                explore += 0.03 * (self.mingle(W) + self.mingle(E)) / 2
            if r.random() < explore:
                self.contact = self.year
                self.log("milestone", "Hai nhóm chạm mặt nhau lần đầu tiên trong rừng giữa đảo")
            return
        # quan hệ: đói + thiếu tin tưởng -> xung đột, dư dả -> giao thương
        sw, se = self.store["W"] / max(1, len(W)), self.store["E"] / max(1, len(E))
        cw, ce = self.avg_culture(W)["coop"], self.avg_culture(E)["coop"]
        stress = (self.first.get("famine_W") == self.year) or (self.first.get("famine_E") == self.year)
        hungry = self.ratio.get("W", 1) < 0.9 or self.ratio.get("E", 1) < 0.9
        if hungry and r.random() < 0.3 * (1.1 - self.trust):
            # xung đột: thương vong chia theo sức mạnh tương đối
            k = max(2, int(min(len(W), len(E)) * r.uniform(0.06, 0.18)))
            fw = len(E) / (len(W) + len(E))
            lw = max(1, round(k * fw))
            le = max(1, k - lw)
            for p in r.sample(W, min(lw, len(W))):
                p.alive = False
            for p in r.sample(E, min(le, len(E))):
                p.alive = False
            self.trust = max(0.0, self.trust - 0.15)
            self.log("conflict", f"Xung đột tranh giành lương thực: bờ tây mất {lw} người, bờ đông mất {le} người")
            if "conflict" not in self.first:
                self.first["conflict"] = self.year
        else:
            self.trust = min(1.0, self.trust + 0.012 * (cw + ce))
            # truyền nghề: nhóm kém kỹ năng thực hành học từ nhóm giỏi hơn
            if self.trust > 0.45:
                pw, pe = self.avg_culture(W)["practical"], self.avg_culture(E)["practical"]
                lo, hi = (W, pe) if pw < pe else (E, pw)
                if hi - min(pw, pe) > 0.03:
                    for p in lo:
                        p.culture["practical"] += (hi - p.culture["practical"]) * 0.05
                    if "mentor" not in self.first:
                        self.first["mentor"] = self.year
                        who = f"{GROUPS['8X']['name']} bắt đầu dạy {GROUPS['GZ']['name']}" if lo is W else f"{GROUPS['GZ']['name']} bắt đầu dạy {GROUPS['8X']['name']}"
                        self.log("milestone", f"{who} kỹ năng đi rừng, đánh cá, dựng nhà")
            # giao thương: chia sẻ phát minh
            if self.trust > 0.45 and r.random() < 0.3:
                for a, b in (("W", "E"), ("E", "W")):
                    newk = sorted(k for k in self.inv[a] if k not in self.inv[b])  # sorted: kết quả không phụ thuộc PYTHONHASHSEED
                    if newk:
                        k = r.choice(newk)
                        self.inv[b].add(k)
                        name = dict((x[0], x[1]) for x in INVENTIONS)[k]
                        self.log("trade", f"{self.side_name(b)} học được '{name}' từ làng bên kia")
                if "trade" not in self.first:
                    self.first["trade"] = self.year
            if self.trust > 0.8 and "mixed_marriage" in self.first and r.random() < 0.05:
                self.merged = True
                for p in self.alive():
                    p.side = "W"
                self.inv["W"] |= self.inv["E"]
                self.store["W"] += self.store["E"]
                self.store["E"] = 0
                for k in ("forest", "fish", "forest_cap", "fish_cap", "land_cap"):
                    getattr(self, k)["W"] += getattr(self, k)["E"]
                    getattr(self, k)["E"] = 0
                self.first["merge"] = self.year
                self.log("milestone", "Hai làng hợp nhất thành một cộng đồng chung")

    def late_game(self):
        r = self.r
        for s in ("W", "E"):
            pop = self.alive(s)
            if "sail" in self.inv[s] and len(pop) > 600 and r.random() < 0.008:
                k = r.randint(30, 70)
                young = [p for p in pop if 16 <= p.age <= 35]
                for p in r.sample(young, min(k, len(young))):
                    p.alive = False
                    p.emigrated = True
                self.first.setdefault("colony_n", 0)
                self.first["colony_n"] += 1
                if "colony" not in self.first:
                    self.first["colony"] = self.year
                self.log("milestone", f"Đoàn thuyền buồm thứ {self.first['colony_n']} chở {min(k, len(young))} người rời đảo đi tìm vùng đất mới")
            if len(pop) > 900 and self.ratio.get(s, 1) < 0.85 and r.random() < 0.25:
                k = max(5, int(len(pop) * r.uniform(0.02, 0.06)))
                for p in r.sample(pop, k):
                    p.alive = False
                self.first.setdefault("civil_n", 0)
                self.first["civil_n"] += 1
                if "civil" not in self.first:
                    self.first["civil"] = self.year
                self.log("conflict", f"Nội chiến giữa các dòng họ vì tranh ruộng đất: {k} người thiệt mạng")

    def milestones(self):
        a = self.alive()
        for g, flag in (("GZ", 1.0), ("8X", 0.0)):
            key = f"lastfounder_{g}"
            if key not in self.first and self.year > 5:
                founders = [p for p in a if p.pid <= 200 and p.gz == flag]
                if not founders:
                    self.first[key] = self.year
                    self.log("milestone", f"Người {GROUPS[g]['name']} cuối cùng trong nhóm đổ bộ ban đầu qua đời")
        if "lastfounder_GZ" in self.first and "lastfounder_8X" in self.first and "nowitness" not in self.first:
            self.first["nowitness"] = self.year
            self.log("milestone", "Không còn ai trên đảo từng nhìn thấy thế giới hiện đại")
        for s in ("W", "E"):
            cap = self.forest_cap[s]
            if cap <= 0:
                continue
            if self.forest[s] < 0.15 * cap and f"deforest_{s}" not in self.first:
                self.first[f"deforest_{s}"] = self.year
                self.log("crisis", "Rừng trên đảo bị khai thác cạn kiệt, chỉ còn chưa tới 15%")
            if f"deforest_{s}" in self.first and f"regrow_{s}" not in self.first and self.forest[s] > 0.5 * cap:
                self.first[f"regrow_{s}"] = self.year
                self.log("milestone", "Rừng hồi phục trở lại hơn một nửa")
        for n in (500, 1000, 2000):
            if len(a) >= n and f"pop{n}" not in self.first:
                self.first[f"pop{n}"] = self.year
                self.log("milestone", f"Dân số đảo vượt {n} người")
        th = sum(p.culture["theory"] for p in a) / max(1, len(a))
        if th < 0.3 and "forgot" not in self.first and a:
            self.first["forgot"] = self.year
            self.log("milestone", "Kiến thức hiện đại gần như bị lãng quên: điện thoại, điện, máy móc chỉ còn là truyền thuyết")

    def snapshot(self, disaster):
        self.milestones()
        for p in self.people:
            if not p.alive:
                self.by_id.pop(p.pid, None)
                if p.partner >= 0 and p.partner in self.by_id:
                    self.by_id[p.partner].partner = -1
        self.people = [p for p in self.people if p.alive]
        a = self.people
        gz, ex = self.lineage()
        self.stats.append(dict(
            year=self.year, pop=len(a), popW=len(self.alive("W")), popE=len(self.alive("E")),
            gz_blood=gz, ex_blood=ex,
            mixed=sum(1 for p in a if 0.05 < p.gz < 0.95),
            inventions=len(self.inv["W"] | self.inv["E"]),
            theory=sum(p.culture["theory"] for p in a) / max(1, len(a)),
            practical=sum(p.culture["practical"] for p in a) / max(1, len(a)),
            forest=sum(self.forest.values()), fish=sum(self.fish.values()),
            trust=self.trust, disaster=disaster.get("name", "")))

    def run(self):
        self.log("start", f"100 {GROUPS['GZ']['name']} đổ bộ bờ tây, 100 {GROUPS['8X']['name']} đổ bộ bờ đông")
        names = {k: n for k, n, c, q in INVENTIONS}
        for side, ks in self.start_inv.items():
            if ks:
                self.log("knowhow", f"{self.side_name(side)} mang theo kiến thức: " + ", ".join(names[k] for k in ks), side=side, keys=ks)
        for _ in range(self.years):
            self.step()
            if not self.alive():
                self.log("milestone", "Không còn ai sống sót trên đảo")
                break
        return self


def load_config(path):
    """config.json: {"groups": {"GZ": {...}, "8X": {...}}, "n_each": 100}. Khoá GZ = nhóm bờ tây, 8X = nhóm bờ đông."""
    cfg = json.load(open(path))
    RULES.clear(); RULES.update(cfg.get("rules", {}))
    for g in cfg["groups"].values():
        g["age"] = tuple(g["age"])
    return cfg


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    cfg = load_config(sys.argv[2]) if len(sys.argv) > 2 else {}
    sim = Island(seed, groups=cfg.get("groups"), n_each=cfg.get("n_each", 100)).run()
    for e in sim.events:
        if e["kind"] != "crisis":
            print(e["year"], e["text"])
    print(sim.stats[-1])
