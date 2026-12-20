# -*- coding: utf-8 -*-
"""2026-12-20 14:55 — 프로필 README에 Gumroad 라이브 5종 · 스티커 현황(Stipop 26 · OGQ Vol.25 진행 중) 반영."""
import io

P = "README.md"
s = io.open(P, encoding="utf-8").read()
orig = s

G = "https://gomgomhimusic.gumroad.com/l/"


def sub(old, new):
    global s
    n = s.count(old)
    if n == 0:
        assert new in s, "anchor missing: %r" % old[:90]
        return
    assert n == 1, "anchor count %d: %r" % (n, old[:90])
    s = s.replace(old, new, 1)


sub("| 겨울·눈·온천·힐링 16종 · Winter Snow & Onsen | [Payhip](https://payhip.com/b/AptBj) · Gumroad 2026-12-20 12:10 KST 예약 | `WINTER99` → US$0.99 |",
    "| 겨울·눈·온천·힐링 16종 · Winter Snow & Onsen | [Payhip](https://payhip.com/b/AptBj) · [Gumroad](" + G + "cou-panda-winter-snow-onsen-sticker-pack) | `WINTER99` → US$0.99 |")
sub("| 군대·충성 16종 · Military & Salute | [Payhip](https://payhip.com/b/9JMaV) · Gumroad 2026-12-20 12:15 KST 예약 | `MILITARY99` → US$0.99 |",
    "| 군대·충성 16종 · Military & Salute | [Payhip](https://payhip.com/b/9JMaV) · [Gumroad](" + G + "cou-panda-pastel-military-salute-sticker-pack) | `MILITARY99` → US$0.99 |")
sub("Payhip에는 12종 모두 라이브, Gumroad에는 10종이 라이브이며 겨울·군대 2종은 2026-12-20 12:10·12:15 KST 자동 출간 예약입니다.",
    "Payhip·Gumroad 모두 12종 라이브입니다(겨울·온천 2026-12-20 12:20 KST · 군대·충성 14:40 KST 게시 · 공개 페이지 curl 200).")

# 12-19 digital packs table → Gumroad links
sub("| US$9.99 · `MEGA399` → US$3.99 | [Payhip](https://payhip.com/b/1quLU) |",
    "| US$9.99 · `MEGA399` → US$3.99 | [Payhip](https://payhip.com/b/1quLU) · [Gumroad](" + G + "cou-panda-all-in-one-mega-bundle) |")
sub("| US$2.99 · `WALL99` → US$0.99 | [Payhip](https://payhip.com/b/E76AB) |",
    "| US$2.99 · `WALL99` → US$0.99 | [Payhip](https://payhip.com/b/E76AB) · [Gumroad](" + G + "cou-panda-aesthetic-wallpapers-30-pack) |")
sub("| US$6.99 · `PLAN2027` → US$2.99 | [Payhip](https://payhip.com/b/w6rWK) |",
    "| US$6.99 · `PLAN2027` → US$2.99 | [Payhip](https://payhip.com/b/w6rWK) · [Gumroad](" + G + "2027-cou-panda-digital-planner) |")
sub("| US$3.99 · `CHECK99` → US$0.99 | [Payhip](https://payhip.com/b/SE69R) |",
    "| US$3.99 · `CHECK99` → US$0.99 | [Payhip](https://payhip.com/b/SE69R) · [Gumroad](" + G + "used-iphone-30-second-defect-check) |")

# VN classroom
sub("· Payhip <https://payhip.com/b/wmyIf> · 정가 US$14.99 · 런칭 코드 `VNCLASS99` → **US$9.99**(선착순 100명) · ZIP 3MB.",
    "· Payhip <https://payhip.com/b/wmyIf> · Gumroad <" + G + "cou-panda-hangul-classroom-pack-vietnamese> · 정가 US$14.99 · 런칭 코드 `VNCLASS99` → **US$9.99**(선착순 100명) · ZIP 3MB.")

SEC = """
## Gumroad 라이브 5종 · 스티커 현황 (2026-12-20 14:55)

2026-12-20 Gumroad 예약분 5종이 정식 출간됐습니다(이쪽 curl 200 · 공개 페이지 is_published:true · 정가 → 런칭 코드 할인 · 첫 100명). 스티커·이모티콘 심사 현황도 Stipop 26팩 · OGQ Vol.25 진행 중으로 갱신합니다.

| 상품 / Product | 가격 · 코드 / Price · code | 링크 / Link |
|---|---|---|
| 📱 쿠우 배경화면 30종 팩 · Cou Panda Aesthetic Wallpapers 30-Pack | 정가 $2.99 → `WALL99` **$0.99** ($2 off) · ZIP 16.7MB | <""" + G + """cou-panda-aesthetic-wallpapers-30-pack> |
| 🛠️ 픽스유 중고 아이폰 30초 불량 감별 체크리스트 · Used iPhone 30-Second Defect Check | 정가 $3.99 → `CHECK99` **$0.99** ($3 off) · ZIP 439KB | <""" + G + """used-iphone-30-second-defect-check> |
| 🇻🇳 쿠우 한글 교실 패키지 · 베트남어판 · Cou Panda Hangul Classroom Pack (Vietnamese Edition) | 정가 $14.99 → `VNCLASS99` **$9.99** ($5 off) · ZIP 2.9MB | <""" + G + """cou-panda-hangul-classroom-pack-vietnamese> |
| 📓 2027 쿠우 디지털 플래너 & 시 다이어리 · 2027 Cou Panda Digital Planner & Poem Diary | 정가 $6.99 → `PLAN2027` **$2.99** ($4 off) · 14:29 KST · ZIP 9.1MB | <""" + G + """2027-cou-panda-digital-planner> |
| 🪖 쿠우 군대·충성 16종 · Cou Panda Pastel Military & Salute | 정가 $2.99 → `MILITARY99` **$0.99** ($2 off) · 14:40 KST · ZIP 12.0MB | <""" + G + """cou-panda-pastel-military-salute-sticker-pack> |

**스티커·이모티콘 심사 현황 (2026-12-20 14:55 기준)**

- LINE Creators Market: **50팩 심사 대기**(審査待ち) · 12월 20일 35~50호 추가(35호 2030 여성 직장인 50371503 · 36호 405060 가족 50371901 · 37호 1020 Z세대 50372563 · 38호 게이머 50372779 · 39호 쇼핑 50373015 · 40호 반려동물 집사 50373434 · 41호 힐링·딥슬립 50373656 · 42호 예스·노 50373871 · 43호 미안해·사과 50374106 · 44호 삐짐·화남 50374383 · 45호 오열·눈물 50374895 · 46호 굿모닝·굿나잇 50375144 · 47호 수줍·고마워 50375363 · 48호 주식·코인 50376824 · 49호 병원·검진 50377253 · 50호 드라이브·주차 50377477) · 오늘 30/30회 한도 소진 · 51호부터 12-21 00:00 리셋 뒤
- Stipop Studio: **26팩 Reviewing** (30321 · 30346 · 30373 · 31101 · 31109 · 31133 · 31158 · 31168 · 31182 · 31191 · 31205 · 31213 · 31223 · 31248 · 31266 Mexico · 31279 Sprout Humor · 31289 203040 Men · 31301 Office Woman · 31332 405060 Family · 31341 1020 Gen Z · 31397 Clinic & Recovery(23차 14:16) · 31408 Drive & Parking(24차 14:25) · 31424 World Food Tour(25차 14:35) · 31433 Dessert & Eats(26차 14:43))
- NAVER OGQ Market: **Vol.1~24 발송 완료 · Vol.25 발송 진행 중**(각 24종 · Vol.25 개발자·IT 12 + 자취·집안일·분리수거 12 = 24종) · 승인된 팩 0

- 공식 사이트: <https://newlife0214509-ome.github.io/cou-stickers.html> · <https://newlife0214509-ome.github.io/#cou> · <https://newlife0214509-ome.github.io/books.html#cou-digital-packs-1219> · <https://newlife0214509-ome.github.io/en-books.html#cou-digital-packs-1219> · <https://newlife0214509-ome.github.io/books.html#cou-vn-classroom-1220> · <https://newlife0214509-ome.github.io/books.html#fixu-checklists-1219> · <https://newlife0214509-ome.github.io/channels.html#sab-1220-morning>

"""
if "## Gumroad 라이브 5종 · 스티커 현황 (2026-12-20 14:55)" not in s:
    anchor = "## 공식 채널 · Official channels"
    assert s.count(anchor) == 1
    s = s.replace(anchor, SEC.lstrip("\n") + anchor, 1)

if s != orig:
    io.open(P, "w", encoding="utf-8", newline="\n").write(s)
    print("README.md updated", len(orig), "->", len(s))
else:
    print("README.md unchanged")
