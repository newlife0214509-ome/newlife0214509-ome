# -*- coding: utf-8 -*-
"""2026-12-20 15:45 — 프로필 README에 KDP Live ASIN 3종 · Payhip 쿠우 스티커팩 3종(누적 32팩) · 스티커 현황(Stipop 30 · OGQ Vol.26 발송 완료) 반영."""
import io

P = "README.md"
s = io.open(P, encoding="utf-8").read()
orig = s


def sub(old, new):
    global s
    n = s.count(old)
    if n == 0:
        assert new in s, "anchor missing: %r" % old[:90]
        return
    assert n == 1, "anchor count %d: %r" % (n, old[:90])
    s = s.replace(old, new, 1)


# 初雪 Japanese edition shelf row — add ASIN
sub("| 初雪 · Japanese–Korean bilingual Kindle | **출간 완료 (Live, 2026-12-20 11:12:45 KST)** · Amazon.co.jp · ¥680 · 70% 인세 · KDP Select 등록 · Title ID A3M06XH7ATK2IU ·",
    "| 初雪 · Japanese–Korean bilingual Kindle | **출간 완료 (Live, 2026-12-20 11:12:45 KST)** · Amazon.co.jp · ¥680 · 70% 인세 · KDP Select 등록 · Title ID A3M06XH7ATK2IU · **ASIN B0HV2Z85FP** ·")

# 14:05 section KDP bullets — add ASIN (fill-or-skip)
sub("- 『초설(初雪)』 한일대역 일본어판 · Kindle · Amazon.co.jp **¥680** · 70% 인세 · KDP Select 등록 확정 · **Live** (11:12:45 KST · Naver Mail uid 2099) · Title ID `A3M06XH7ATK2IU`\n- MacBook & iPad Used Buyer Field Kit · Kindle eBook · **$3.99** · 70% 인세 $2.77 · KDP Select 미가입(비독점) · **Live** (11:42:45 KST · uid 2102) · Title ID `A2RR7445OEFFK0`\n- 『Hangul Warm-Ups』 · Paperback 8.5×11 110쪽 · ISBN 9798154427736 · **$12.99** · 60% 인세 $4.95 · **Live** (12:17:15 KST KDP 「Your paperback book has been published!」 메일 · uid 2109 · Amazon.com 재고 표시까지 최대 3일) · Title ID `0796NTK99EQ`",
    "- 『초설(初雪)』 한일대역 일본어판 · Kindle · Amazon.co.jp **¥680** · 70% 인세 · KDP Select 등록 확정 · **Live** (11:12:45 KST · Naver Mail uid 2099) · Title ID `A3M06XH7ATK2IU` · ASIN **B0HV2Z85FP**\n- MacBook & iPad Used Buyer Field Kit · Kindle eBook · **$3.99** · 70% 인세 $2.77 · KDP Select 미가입(비독점) · **Live** (11:42:45 KST · uid 2102) · Title ID `A2RR7445OEFFK0` · ASIN **B0HTQT9R3Y**\n- 『Hangul Warm-Ups』 · Paperback 8.5×11 110쪽 · ISBN 9798154427736 · **$12.99** · 60% 인세 $4.95 · **Live** (12:17:15 KST KDP 「Your paperback book has been published!」 메일 · uid 2109 · Amazon.com 재고 표시까지 최대 3일) · Title ID `0796NTK99EQ` · ASIN **B0HWZNKHXS**")

SEC = """
## KDP Live ASIN 3종 · Payhip 쿠우 스티커팩 3종 · 스티커 현황 (2026-12-20 15:45)

2026-12-20 64회차(14:30) 통합 점검에서 KDP 3종의 아마존 ASIN이 확정됐고(이쪽 15:44 KST 아마존 상품 페이지 확인), Payhip에 새싹 쿠우 스티커팩 3종이 라이브됐습니다(이쪽 브라우저 15:41 KST 200 · 정가 US$2.99 → 런칭 코드 US$0.99 · 선착순 100명 · 누적 32팩). 스티커 심사 현황은 Stipop 30팩 · OGQ Vol.26 발송 완료(Vol.27 진행 중)로 갱신합니다.

**Amazon KDP Live ASIN 3종**

| 도서 / Book | 판본 · 가격 | ASIN · 링크 |
|---|---|---|
| 🇯🇵 『初雪: 静かな夜に届く 132の韓国詩』 (일본어판) | Kindle · Amazon.co.jp ¥680 · KDP Select | **B0HV2Z85FP** · <https://www.amazon.co.jp/dp/B0HV2Z85FP> |
| 🛠️ MacBook & iPad Used Buyer Field Kit | Kindle · $3.99 · KDP Select 미가입 | **B0HTQT9R3Y** · <https://www.amazon.com/dp/B0HTQT9R3Y> |
| 📘 Hangul Warm-Ups | Paperback 8.5×11 110쪽 · ISBN 9798154427736 · $12.99 | **B0HWZNKHXS** · <https://www.amazon.com/dp/B0HWZNKHXS> |

K-Culture Calm(Title ID 85K9AQNCX11)은 In review 유지.

**Payhip 쿠우 스티커팩 3종 (새싹 쿠우 · 정가 US$2.99 → 쿠폰 US$0.99 · 선착순 100명)**

| 팩 / Pack | 코드 · 구성 | 링크 |
|---|---|---|
| 🎮 새싹 쿠우: 게이머·밤샘·야식·게임 리액션 16종 (Cou Sprout: Gamer & All-Nighter & Midnight Snack) | `GAMER99` → US$0.99 · ZIP 10MB · LINE 38호 50372779 | <https://payhip.com/b/steWT> |
| 🛍️ 새싹 쿠우: 쇼핑·플렉스·택배 언박싱·짠테크 16종 (Cou Sprout: Shopping Haul & Flex & Smart Thrifty) | `SHOP99` → US$0.99 · ZIP 10MB · LINE 39호 50373015 | <https://payhip.com/b/WfrlG> |
| 🐶 새싹 쿠우: 반려동물·댕냥이 집사 16종 (Cou Sprout: Pet Butler) | `PAW99` → US$0.99 · ZIP 15MB · LINE 40호 50373434 | <https://payhip.com/b/M3XWF> |

**스티커·이모티콘 심사 현황 (2026-12-20 15:45 기준)**

- LINE Creators Market: **50팩 심사 대기**(審査待ち) · 12월 20일 35~50호 추가(35호 2030 여성 직장인 50371503 · 36호 405060 가족 50371901 · 37호 1020 Z세대 50372563 · 38호 게이머 50372779 · 39호 쇼핑 50373015 · 40호 반려동물 집사 50373434 · 41호 힐링·딥슬립 50373656 · 42호 예스·노 50373871 · 43호 미안해·사과 50374106 · 44호 삐짐·화남 50374383 · 45호 오열·눈물 50374895 · 46호 굿모닝·굿나잇 50375144 · 47호 수줍·고마워 50375363 · 48호 주식·코인 50376824 · 49호 병원·검진 50377253 · 50호 드라이브·주차 50377477) · 오늘 30/30회 한도 소진 · 51호부터 12-21 00:00 리셋 뒤
- Stipop Studio: **30팩 Reviewing** (30321 · 30346 · 30373 · 31101 · 31109 · 31133 · 31158 · 31168 · 31182 · 31191 · 31205 · 31213 · 31223 · 31248 · 31266 Mexico · 31279 Sprout Humor · 31289 203040 Men · 31301 Office Woman · 31332 405060 Family · 31341 1020 Gen Z · 31397 Clinic & Recovery · 31408 Drive & Parking · 31424 World Food Tour · 31433 Dessert & Eats · 31442 Life Shopping Care(27차) · 31450 Culture Space(28차) · 31459 Developer IT Meme(29차) · 31468 Solo Home Chores(30차)) · 31~32차(해외여행·공항 · 교회·기독교 안부) 제출 진행 중
- NAVER OGQ Market: **Vol.1~26 발송 완료**(각 24종 · 누적 624종 · Vol.26 해외여행·공항 12 + 교회·기독교 안부 12 = 24종 · 15:35 KST uid 2115 · Vol.27 성당·사찰·평화 24종 진행 중) · 승인된 팩 0

- 공식 사이트: <https://newlife0214509-ome.github.io/cou-stickers.html> · <https://newlife0214509-ome.github.io/#cou> · <https://newlife0214509-ome.github.io/books.html#cou-sticker-packs-1220> · <https://newlife0214509-ome.github.io/en-books.html#cou-sticker-packs-1220> · <https://newlife0214509-ome.github.io/channels.html#sab-1220-morning>

"""

if "## KDP Live ASIN 3종 · Payhip 쿠우 스티커팩 3종 · 스티커 현황 (2026-12-20 15:45)" not in s:
    anchor = "## 공식 채널 · Official channels"
    assert s.count(anchor) == 1
    s = s.replace(anchor, SEC.lstrip("\n") + anchor, 1)

if s != orig:
    io.open(P, "w", encoding="utf-8", newline="\n").write(s)
    print("README.md updated", len(orig), "->", len(s))
else:
    print("README.md unchanged")
