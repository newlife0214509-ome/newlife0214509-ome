# -*- coding: utf-8 -*-
"""2026-12-21 11:30 회차 — 프로필 README에 12-21 오전 동기화분 반영(멱등).

- 『초설 : 에센셜』(1237183 · 2,900원) 판매 중 · UCI(ECN) 발급 신청
- KDP 3종 인하($0.99 · $0.99 · ¥99) + 10:22~10:37 KST KDP 재게시 메일 3통
- LINE 64팩 審査待ち · Stipop 45팩 · OGQ 30팩
- Payhip 새싹 쿠우 5종 라이브(런칭 코드 5종)
- 픽스유 전용 YouTube 채널 @officialfixu + 쿠팡 쇼핑쇼츠 5편 공개
- 가격 정정: CHOSEOL Kindle $2.99→$0.99, 初雪 ¥680→¥99, 필사 노트 영문 $3.99→$2.99, 유페이퍼 12→13종
"""
import io

P = "README.md"
s = io.open(P, encoding="utf-8").read()


def sub(old, new):
    global s
    if new in s and old not in s:
        return
    n = s.count(old)
    assert n == 1, "anchor count %d: %r" % (n, old[:100])
    s = s.replace(old, new, 1)


# 1) 시집 판본표 — Kindle $0.99 / 初雪 ¥99
sub("| Kindle · English eBook | **출간 완료 (Live)** · $2.99 · ASIN B0HTKHCX8T",
    "| Kindle · English eBook | **출간 완료 (Live)** · **$0.99**(2026-12-21 $2.99→$0.99 인하 · amazon.com 실측 11:05 KST) · ASIN B0HTKHCX8T")

sub("· Amazon.co.jp · ¥680 · 70% 인세 · KDP Select 등록 · Title ID A3M06XH7ATK2IU · **ASIN B0HV2Z85FP** · KDP 「Your book is available in the Kindle Store!」 메일 확인(Naver Mail uid 2099) |",
    "· Amazon.co.jp · **¥680 → ¥99**(2026-12-21 인하 · @ome5 라이브 반영 확인) · 70% 인세 · KDP Select 등록 · Title ID A3M06XH7ATK2IU · **ASIN B0HV2Z85FP** · KDP 「Your book is available in the Kindle Store!」 메일 확인(Naver Mail uid 2099 · 2026-12-21 10:37 KST 재게시 확인) |")

# 2) 『초설 : 에센셜』 행 추가
sub("| 전자책 · Korean eBook | **판매 중 (2026-12-18 14:50 승인)** · 유페이퍼 · EPUB 2.0 · 4,900원(12-13 6,500원에서 인하) · 책키 356229 · <https://loveinus.upaper.kr/content/1233232> |",
    "| 전자책 · Korean eBook | **판매 중 (2026-12-18 14:50 승인)** · 유페이퍼 · EPUB 2.0 · 4,900원(12-13 6,500원에서 인하) · 책키 356229 · <https://loveinus.upaper.kr/content/1233232> |\n"
    "| **보급판 전자책 『초설 : 에센셜』** | **판매 중 (2026-12-21 08:25 승인)** · 유페이퍼 · 132편 중 가장 사랑받은 40편 · 6부 · 68쪽 · **2,900원** · 책키 1237183 · UCI(ECN) 발급 신청 2026-12-21 11:01 KST(1,000원 U캐쉬 · 승인 대기) · <https://loveinus.upaper.kr/content/1237183> |")

# 3) 가격 문단 정정
sub("가격은 2026-12-13(KST) 아마존 미국 정가를 반영한 값입니다(Kindle $2.99 · Paperback $8.99). Kindle판은 US$2.99(2026-12-19 기준)입니다. 이전에 적힌 $4.99·$12.99·$9.99는 낡은 값입니다.",
    "가격은 2026-12-21(KST) 기준입니다 — Kindle **$0.99**(2026-12-21 $2.99→$0.99 인하 · amazon.com 실측 11:05 KST) · Paperback $8.99 · 初雪 Kindle Amazon.co.jp **¥99**(¥680→¥99 인하). 이전에 적힌 $4.99·$2.99·$12.99·$9.99·¥680은 낡은 값입니다.")

# 4) 책 선반 — Kindle $0.99 + 에센셜 행 + 필사 노트 $2.99 정정
sub("| *CHOSEOL: The First Snow* | Kindle | US$2.99 | <https://www.amazon.com/dp/B0HTKHCX8T> |",
    "| *CHOSEOL: The First Snow* | Kindle | US$0.99 (2026-12-21 인하) | <https://www.amazon.com/dp/B0HTKHCX8T> |")

sub("| 『초설』 | 전자책 · EPUB 2.0 (2026-12-18 승인) | 4,900원 | <https://loveinus.upaper.kr/content/1233232> |",
    "| 『초설』 | 전자책 · EPUB 2.0 (2026-12-18 승인) | 4,900원 | <https://loveinus.upaper.kr/content/1233232> |\n"
    "| 『초설 : 에센셜』 | 보급판 전자책 · 40편 · 6부 · 68쪽 (2026-12-21 판매 중) | 2,900원 | <https://loveinus.upaper.kr/content/1237183> |")

sub("| *CHOSEOL — A Transcription Notebook* | Printable PDF · 30 poems | US$3.99 | <https://gomgomhimusic.gumroad.com/l/choseol-transcription-notebook> |",
    "| *CHOSEOL — A Transcription Notebook* | Printable PDF · 30 poems | US$2.99 | <https://gomgomhimusic.gumroad.com/l/choseol-transcription-notebook> |")

sub("Korean ebooks are also sold through Upaper (12 titles: the two books above, the transcription notebook, and nine COU Hangul workbooks).",
    "Korean ebooks are also sold through Upaper (13 titles: the two books above, the abridged 에센셜 edition, the transcription notebook, and nine COU Hangul workbooks).")

# 5) 공식 채널 표 — @officialfixu 행
sub("| YouTube (자작시·노래) · songs | <https://www.youtube.com/@gomgomhi_music> |",
    "| YouTube (자작시·노래) · songs | <https://www.youtube.com/@gomgomhi_music> |\n"
    "| YouTube (픽스유 매장) · FIX U repair shorts | <https://www.youtube.com/@officialfixu> |")

# 6) 12-21 동기화 절 (공식 채널 절 앞)
SEC = """## 2026-12-21 동기화 — 『초설 : 에센셜』 2,900원 판매 중 · KDP 3종 인하($0.99·¥99) · LINE 64팩 · Payhip 새싹 5종 · 픽스유 새 YouTube @officialfixu

2026-12-21 오전 확인분입니다(공식 사이트 커밋 `9b6c2bb` · 11:00 KST 동기화 · 11:30 누락·구멍 회차에서 프로필 반영).

**『초설 : 에센셜』 · KDP 3종 인하 · 유페이퍼 13종**

- **『초설 : 에센셜』** — 132편 중 가장 사랑받은 40편 · 6부 · 68쪽 · EPUB · **2,900원** · 유페이퍼 책키 **1237183** · **2026-12-21 08:25 판매 승인** · 공개 페이지 11:00 KST HTTP 200(102,892B) · <https://loveinus.upaper.kr/content/1237183> · UCI(ECN) 발급 신청 2026-12-21 11:01 KST(1,000원 U캐쉬 · 승인 대기, 통상 약 7일) · 제휴사 12곳은 ECN 발급 후 자동 전송
- **Amazon KDP 3종 가격 인하 — 스토어 반영 확인(2026-12-21 11:05 KST)**: 『CHOSEOL: The First Snow』 Kindle $2.99→**$0.99**(ASIN B0HTKHCX8T · amazon.com curl 실측) · 『MacBook & iPad Used Buyer Field Kit』 Kindle $3.99→**$0.99**(ASIN B0HTQT9R3Y · amazon.com curl 실측) · 『初雪』 일본어판 Kindle Amazon.co.jp ¥680→**¥99**(ASIN B0HV2Z85FP · @ome5 라이브 반영 보고) · KDP 「Your book is available in the Kindle Store!」 재게시 메일 3통 10:22~10:37 KST(Naver Mail uid 2134·2135·2136)
- **『初雪』 KDP Select 무료 프로모션** 2026-12-22~12-26(미국 태평양시간 · KST 12-22 17:00~12-27 16:59) 예약

**쿠우 스티커·이모티콘 심사 현황 (2026-12-21 11:00 기준)**

- **LINE Creators Market: 64팩 審査待ち** — 12-19 13팩 + 12-20 37팩 + 12-21 51~64호 14팩(51호 새싹 애니 1탄 일상·리액션 50409530 · 52호 새싹 애니 2탄 설렘·로맨스 50409622 · 53호 새싹 애니 3탄 굿모닝·굿나잇 50409728 · 54호 월드푸드 50409856 · 55호 카페·디저트 50409994 · 56호 생활·쇼핑·뷰티·케어 50410103 · 57호 문화·캠퍼스·자연·우주 50410194 · 58호 개발자·IT·AI 50410304 · 59호 자취·집안일·요리 50410472 · 60호 비행기·해외여행 50410644 · 61호 교회·신앙·감사·축복 50410876 · 62호 성당·로사리오·평화 50410974 · 63호 사찰·명상·연꽃 50411097 · 64호 평화·위로·마음챙김 50411197) · 12-21 요청 14/30回
- **Stipop Studio: 45팩 Reviewing**(정지 41 + 애니메이션 4) · 승인 0
- **NAVER OGQ Market: Vol.1~30 발송·업로드 완료 · 심사중 30팩(720종)** · 반려 0건 · 승인 0
- **Payhip 새싹 쿠우 5종 라이브(정가 US$2.99 → 런칭 코드 US$0.99 · 선착순 100명)**: 글로벌 Yes/No·OK·좋아요 <https://payhip.com/b/R6UcO> `YESNO99` · 사과·미안·고개숙임 <https://payhip.com/b/NOvfi> `SORRY99` · 힐링·딥슬립·마음챙김 <https://payhip.com/b/IKUr2> `SLEEP99` · 화남·삐짐·짜증 <https://payhip.com/b/1YdMh> `ANGRY99` · 눈물·감동·응원 <https://payhip.com/b/pSLw0> `CRY99` (@ome5 등록·검증 보고)

**픽스유 전용 YouTube 채널 @officialfixu (2026-12-21 개설)**

- 채널 **픽스유 천안 아산 아이폰수리** · 핸들 **@officialfixu** · <https://www.youtube.com/@officialfixu> · 채널 ID `UC4cktkntX-smEiBRjiMH1UQ` (`newlife0214509@gmail.com` 산하 브랜드 채널 · 기존 @gomgomhi_music은 그대로)
- **쿠팡 쇼핑쇼츠 5편 공개 업로드(2026-12-21 10:03 KST 확인 · 대가성 문구 첫 줄 + 쿠팡 파트너스 링크)**: 01 배터리 수명 깎는 최악의 충전 습관 3가지 <https://youtube.com/shorts/2-WrrUSCtb0> · 02 중고 아이폰 살 때 사기 안 당하는 30초 점검 3가지 <https://youtube.com/shorts/o5nvQvm7aMQ> · 03 겨울철 아이폰 갑자기 꺼짐·배터리 광탈 예방법 3가지 <https://youtube.com/shorts/BWO6QqL6GGw> · 04 아이폰 충전 단자 고장 나는 진짜 이유 <https://youtube.com/shorts/H84KgoyVIjU> · 05 아이폰 물에 빠졌을 때 절대 하면 안 되는 행동 <https://youtube.com/shorts/tEKrZlTQJEQ>
- 5편 모두 댓글 1개 게시됨(고정은 YouTube 일회성 인증 필요) · 프로필 사진은 기본 아바타 유지 · 공개 채널 페이지 HTTP 200 확인(2026-12-21 11:4x KST)

- 공식 사이트: <https://newlife0214509-ome.github.io/cou-stickers.html> · <https://newlife0214509-ome.github.io/books.html> · <https://newlife0214509-ome.github.io/en-books.html> · <https://newlife0214509-ome.github.io/channels.html> · <https://newlife0214509-ome.github.io/book-choseol.html>

"""

anchor = "## 공식 채널 · Official channels"
if "## 2026-12-21 동기화" not in s:
    assert s.count(anchor) == 1, s.count(anchor)
    s = s.replace(anchor, SEC + anchor, 1)

io.open(P, "w", encoding="utf-8", newline="\n").write(s)
print("patched", P, len(s))
