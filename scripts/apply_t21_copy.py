"""T21: 케이스 5개 문구 교체 (tasks/T21-content.md 반영).

방식
- el(prefix, new): prefix가 시작되는 요소의 안쪽 글자를 통째로 new로 바꾼다.
- after(prefix, new): prefix 바로 뒤부터 다음 닫는 태그 앞까지를 new로 바꾼다
  (굵은 이름 <strong>…</strong> 뒤 문장만 바꿀 때).
- raw(old, new): 정확히 그 문자열을 바꾼다. new가 ""이면 그 줄을 지운다.
prefix·old는 파일 안에서 정확히 한 번만 나와야 한다. 하나라도 어긋나면 아무 파일도 저장하지 않는다.
"""
import os, re, sys
sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site", "cases")

def el(p, n): return ("el", p, n)
def after(p, n): return ("after", p, n)
def raw(o, n): return ("raw", o, n)

EDITS = {
"influencer": [
    raw("<title>인플루언서 제안 자동화 | 케이스 스터디</title>", "<title>인플루언서 공구 후보 선별 | 케이스 스터디</title>"),
    raw('content="인플루언서 제안 자동화 | 케이스 스터디"', 'content="인플루언서 공구 후보 선별 | 케이스 스터디"'),
    raw("<span>인플루언서 제안 자동화</span>", "<span>인플루언서 공구 후보 선별</span>"),
    raw('<h1 class="case-title">인플루언서 제안 자동화</h1>', '<h1 class="case-title">인플루언서 공구 후보 선별</h1>'),
    el("팔로워 수 대신 '구매 문의 댓글 비율'로 후보 선별부터", "공구 후보를 '구매 문의 댓글 비율'로 고르고, 제안부터 샘플 출고까지 한 흐름으로 묶었습니다."),
    el("공구 성과는 팔로워 수가 아닌", "공구 매출은 팔로워 수보다 살 사람이 얼마나 모여 있는지에 달려 있었습니다."),
    el("공구 성과는 팔로워 수보다", "루킨스에서 메가 인플루언서 공구 2건으로 13억, 23억을 냈습니다. 그때도 후보를 찾고, 제안하고, 샘플을 보내는 일은 매번 사람이 손으로 반복했습니다."),
    el("단순 팔로워 수 배제", "후보는 댓글로 고르고, 보내는 결정은 사람이 하게 했습니다."),
    el("팔로워 수 대신 <strong", '기준은 <strong class="stage-highlight">구매 문의 댓글 비율</strong>입니다. 최근 릴스 3개에 달린 실제 댓글 가운데 구매를 묻는 댓글이 얼마나 되는지 봅니다.'),
    el("최근 릴스 3개의 실제 댓글을 모아", "이미 제안한 사람은 다시 분석하지 않고, 90일 안에는 다시 제안하지 않습니다. 거절하거나 수신을 거부하면 거기서 닫고 다시 연락하지 않습니다."),
    el("수집·분석 엔진부터 CRM", "댓글 수집부터 대시보드까지 다섯 단계를 AI로 만들었습니다."),
    el("수집·분석 엔진(v2.0, Antigravity)", "수집·분석 엔진(v2.0)은 Antigravity로 만들고, 그 위에 CRM·메일·대시보드(v3.0)를 붙였습니다."),
    after("<strong>발굴:</strong>", " 해시태그에서 프로필, 릴스, 실제 댓글까지 모아 구매 문의 댓글 비율로 점수를 매깁니다."),
    after("<strong>제안:</strong>", " 후보마다 제안 메일과 DM 초안을 씁니다. 보내지는 않습니다."),
    after("<strong>발송:</strong>", " 담당자가 확인한 뒤에 보내고, 90일 재제안 금지는 자동으로 걸립니다."),
    after("<strong>회신 분류:</strong>", " 수락·문의·거절·수신거부로 나누고, 수락하면 샘플 출고로 넘깁니다."),
    after("<strong>보고:</strong>", " 퍼널, 점수 구성, 보낸 메일, 출고, 활동 기록을 한 화면에서 봅니다."),
    el("처음부터 끝까지 한 흐름", "발굴에서 출고까지 끊기지 않고 돌아가는 것을 확인했습니다."),
    el("발굴&rarr;제안&rarr;회신 분류", "자동 테스트 42개를 통과했고 샘플 데이터로 검증했습니다. 실제 운영 수치는 아직 없어 프로토타입으로 표기합니다."),
    el("실운영 수치 미확인 상태 명시", "실제 운영 수치 없음"),
    el("체험형 데모 확인하기", "가상 인플루언서 3명으로 눌러 보는 데모"),
    el("가상 인플루언서 3명으로 단계별", "수집, 제안, 회신 분류, 출고를 한 단계씩 진행해 볼 수 있습니다."),
    el("체험형 데모 페이지로 이동", "데모 열기 &rarr;"),
],
"sj-proof": [
    el("AI가 상세페이지를 빨리 만드는 것이 아니라", "상세페이지 제작기입니다. 받지 않은 사실은 쓰지 않고, 수치마다 시험 조건을 붙입니다."),
    el("시험 수치의 조건은 잘 안 보이고", "상세페이지의 시험 수치는 조건이 잘 보이지 않습니다."),
    el("뷰티 상세의 시험 수치 조건이", "이 제품도 인체적용시험 수치는 모두 '앰플 병행' 조건이었고, 1,332%는 사람이 아닌 인체 피부조직으로 한 효력시험 결과였습니다. 이런 조건은 대개 작은 각주로 들어갑니다."),
    el("디바이스는 의료기기처럼 보이는 말과", "디바이스는 의료기기처럼 읽히는 말이나 피부 속까지 닿는 듯한 그림이 문제가 되기 쉽습니다."),
    el("기존 AI 제작기는 사실을 지어내거나", "기존 AI 제작기는 없는 사실을 만들어 넣거나 조건을 빼 버립니다."),
    el("받지 않은 사실 배제와 5가지", "근거가 없으면 쓰지 않는다는 기준부터 세웠습니다."),
    el("받지 않은 사실은 쓰지 않음 (사실 78개", "받은 자료에 없는 사실은 쓰지 않습니다. 사실 78개 모두 출처 주소를 달았고, 후기가 0건이라 후기 섹션을 넣지 않았으며, 정가가 없어 할인율도 쓰지 않았습니다."),
    el("수치마다 조건 표시", "수치마다 시험 조건을 함께 적습니다."),
    el("공식몰 표현이라도 근거 약하면", "공식몰에 있는 표현이라도 근거가 약한 8건은 뺐습니다."),
    el("사람 얼굴 사진 제외", "사람 얼굴 사진은 쓰지 않았습니다."),
    el("디바이스용 망설임 질문 15개", "디바이스 구매자가 망설이는 질문 15개를 새로 정했습니다."),
    el("공식몰 리서치부터 860px", "자료 수집부터 860px 조립까지 다섯 단계를 AI에게 맡겼습니다."),
    after("<strong>공식몰 리서치:</strong>", " 상품 페이지와 상세 이미지 55장에서 문장과 각주를 모읍니다."),
    after("<strong>사실 목록:</strong>", " 모은 사실 문장마다 공식몰 출처 주소를 붙입니다."),
    after("<strong>기획·문구:</strong>", " 근거 번호가 달린 문장으로 쓰고 설득 장치를 배치합니다."),
    after("<strong>자동 검사:</strong>", " 의료기기로 오인될 표현, 빠진 시험 조건, 레퍼런스와 12자 이상 겹치는 문장을 잡아냅니다."),
    after("<strong>조립·출력:</strong>", " 검사를 통과한 요소만 모아 860px 상세 이미지로 출력합니다."),
    el("출처 주소 100% 검증과", "사실 78개 모두에 출처가 붙었고, 지어낸 자료는 없습니다."),
    el("체험형 데모 확인하기", "뺀 주장과 출처를 직접 보는 데모"),
    el("일부러 뺀 주장 8건과 78개", "일부러 뺀 주장 8건, 사실 78개의 출처 주소, 완성된 860px 페이지를 4단계로 볼 수 있습니다."),
    el("체험형 데모 페이지로 이동", "데모 열기 &rarr;"),
],
"sj-rank": [
    el("진단에서 끝내지 않고 90일 실행 플랜과", "검색 유입 진단 도구입니다. 점검 결과를 나열하는 대신 무엇부터 할지 90일 실행 플랜으로 정리합니다."),
    el("진단 결과만 나열하고", "SEO 도구는 문제를 보여 주지만, 무엇부터 할지는 알려 주지 않습니다."),
    el("외부 채널 의존을 자사몰", "외부 채널에 기대던 매출을 자사몰 수익으로 바꾸려면 검색 유입부터 늘려야 합니다."),
    el("진단에서 끝내지 않고 90일 실행 플랜까지,", "적은 작업으로 1페이지에 올라갈 키워드부터 고르게 했습니다."),
    el("진단에서 끝내지 않고 <strong", '우선순위는 <strong class="stage-highlight">효과×심각도÷작업량</strong>으로 매기고, Google과 Naver를 함께 봅니다.'),
    el("단순 점수 측정을 넘어", "이미 4~20위에 있는 키워드는 조금만 손봐도 1페이지에 들어갈 수 있어 먼저 고릅니다. 그다음 할 일을 주차별 체크리스트로 묶어 90일 플랜을 만듭니다."),
    el("대시보드·사이트 감사·키워드·순위 추적 화면과", "진단 화면 다섯 개와 실제 진단 기능을 만들었습니다."),
    el("대시보드·사이트 감사·키워드·순위 추적 화면,", "실제 진단은 직접 크롤링(무료)과 DataForSEO(1회 약 $0.04)로 돌아갑니다."),
    el("진단부터 실행·발행까지 한 도구", "진단에서 발행까지 한 도구 안에서 돌아갑니다."),
    el("실행 플랜·사이트 감사·키워드·순위 추적·발행까지", "가상 쇼핑몰 데모 데이터로 검증했습니다. 실제 사용 수치는 아직 없어 프로토타입으로 표기합니다."),
    raw('<h2 class="stage-title">화면 둘러보기 데모</h2>', '<h2 class="stage-title">실제 화면 5장 둘러보기</h2>'),
    el("실제 프로그램 화면 5장을 탭으로", "화면을 탭으로 넘기며 화면마다 무엇을 보는지 확인할 수 있습니다. 수치는 가상 쇼핑몰 brand-mall.co.kr의 데모 데이터입니다."),
    el("화면 둘러보기 데모 열기", "데모 열기 &rarr;"),
],
"orchestration": [
    raw("<title>오케스트레이션 | 케이스 스터디</title>", "<title>이 사이트를 만든 방식 | 케이스 스터디</title>"),
    raw('content="오케스트레이션 | 케이스 스터디"', 'content="이 사이트를 만든 방식 | 케이스 스터디"'),
    raw("<span>오케스트레이션</span>", "<span>이 사이트를 만든 방식</span>"),
    raw('<h1 class="case-title">오케스트레이션</h1>', '<h1 class="case-title">이 사이트를 만든 방식</h1>'),
    el("Claude 지휘와 Gemini 제작으로", "제가 정하고, AI가 만들고, 검수에서 걸러 냈습니다. 실패한 기록까지 남겼습니다."),
    el("AI에게 일을 시키면 빠르지만", "AI는 빠르지만, 스스로 '통과'라고 한 결과에도 틀린 곳이 남습니다."),
    el("제작 AI가 스스로 '모든 기준 통과'", "제작 AI가 '모든 기준 통과'라고 보고한 결과에서도 자료에 없는 인과, 확인할 수 없는 숫자, 휴대폰 화면에서 옆으로 넘치는 레이아웃이 나왔습니다."),
    el("역할을 나눈다", "만드는 쪽과 확인하는 쪽을 나눴습니다."),
    el("오너, 지휘자, 제작자의 역할을 나눠", "결정은 제가, 지시와 검수는 Claude가, 제작은 Gemini가 맡았습니다."),
    el("무엇을 만들지, 무엇을 공개할지 정한다", "무엇을 만들고 무엇을 공개할지 정합니다. 질문에 답하고 스펙을 승인합니다."),
    el("질문으로 기획을 정리하고, 지시서를 쓰고", "질문으로 기획을 정리하고 지시서를 씁니다. 결과는 직접 화면에 띄워 검수하고, 한두 줄은 직접 고칩니다."),
    el("지시서 한 장 단위로 파일을 만들고 보고서를 쓴다", "지시서 한 장 단위로 파일을 만들고 보고서를 씁니다. 파일 편집 권한만 있습니다."),
    after("<strong>핵심 원칙:</strong>", " 제작 AI가 '통과'라고 해도, 지휘자가 직접 화면을 띄워 재고 근거와 대조합니다.\n            "),
    el("기획 정리부터 검수·수정까지", "기획부터 보고까지 네 단계로 일했습니다."),
    ("delp", "오너 인터뷰를 통한 기획 정리부터", None),
    el("M1 마일스톤 성과 지표", "제작 지시서 14건 가운데 11건이 한 번에 통과했습니다."),
    el("작업 3개를 거치며 지휘자가", "2026-12-07까지의 작업 기록 기준입니다. 나머지 3건은 수정 지시를 한 번 더 보내 통과시켰고, 실패와 수정 기록은 지우지 않고 남겼습니다."),
    raw('<div class="result-stat-num">3<span class="result-stat-unit">개</span></div>\n                <div class="result-stat-label">작업</div>',
        '<div class="result-stat-num">14<span class="result-stat-unit">건</span></div>\n                <div class="result-stat-label">제작 지시서</div>'),
    raw('<div class="result-stat-num">5<span class="result-stat-unit">회</span></div>\n                <div class="result-stat-label">왕복</div>',
        '<div class="result-stat-num">17<span class="result-stat-unit">회</span></div>\n                <div class="result-stat-label">지시와 검수 왕복</div>'),
    raw('<div class="result-stat-num">1<span class="result-stat-unit">개</span></div>\n                <div class="result-stat-label">한 번에 통과</div>',
        '<div class="result-stat-num">11<span class="result-stat-unit">건</span></div>\n                <div class="result-stat-label">한 번에 통과</div>'),
    raw('<div class="result-stat-num">4<span class="result-stat-unit">줄</span></div>\n                <div class="result-stat-label">지휘자가 직접 고친 줄</div>',
        '<div class="result-stat-num">8<span class="result-stat-unit">곳</span></div>\n                <div class="result-stat-label">지휘자가 직접 고친 곳</div>'),
    el("지휘자가 잡아낸 실제 검수", "검수에서 잡아낸 사례 4건"),
    el("근거 없는 문장 9건을 잡아냈다", "근거 없는 문장 9건을 잡아냈습니다"),
    el("제작 보고서는 '모든 수치와 문장은", "제작 보고서는 '모든 수치와 문장은 근거와 일치 ✅'였지만, 검수해 보니 자료에 없는 인과(&quot;공구 36억이 성장을 견인&quot;), 확인할 수 없는 숫자(&quot;검증된 도구 6종&quot;), 지어낸 설명 문단 등 9건이 나왔습니다."),
    el("문장마다 '지금 → 이렇게'를", "문장마다 '지금 → 이렇게'를 표로 적은 수정 지시서를 다시 보냈습니다."),
    el("2번째 결과에서 통과.", "두 번째 결과에서 통과했습니다. 이후 모든 지시서에 '숫자·사실은 데이터 파일에서만 읽는다'를 넣었습니다."),
    el("'가로 스크롤 없음 ✅'을 직접 재서 뒤집었다", "'가로 스크롤 없음 ✅'을 직접 재서 뒤집었습니다"),
    el("보고서는 반응형 통과였지만", "보고서는 반응형 통과였지만, 휴대폰 폭(375px)으로 띄워 재 보니 1·2단계 화면 폭이 529px로 넘쳤습니다. 후보 카드 3개가 한 줄에 고정된 탓이었습니다."),
    el("넘치는 요소와 수치, 고칠 방법", "넘치는 요소와 수치, 고칠 방법(640px 이하에서는 한 줄에 1개), 확인 방법까지 적어 수정 지시를 보냈습니다."),
    el("375·768·1280px 모든 단계에서 넘침 0으로 통과", "375·768·1280px 모든 단계에서 넘침 0으로 통과했습니다."),
    el("공개하면 안 되는 샘플 데이터를 먼저 걸렀다", "공개하면 안 되는 샘플 데이터를 먼저 걸렀습니다"),
    el("원 프로젝트의 '샘플' 데이터에", "원 프로젝트의 '샘플' 데이터에 실제 도메인 이메일, 전화번호, 실존 건물 주소, 실존 경쟁 브랜드명이 들어 있었습니다."),
    el("제작자에게 원본을 넘기지 않고", "제작자에게 원본을 넘기지 않고, 구조만 남긴 가상 데이터 파일을 지휘자가 직접 만들어 넘겼습니다."),
    el("데모 화면에는 가상 값만 나오고", "데모 화면에는 가상 값만 나오고, 이메일은 표시하지 않습니다."),
    el("제작 도구가 막혀도 멈추지 않았다", "제작 도구가 막혀도 멈추지 않았습니다"),
    el("Gemini CLI가 개인 무료 계정", "Gemini CLI가 개인 무료 계정 지원 종료로 로그인에 실패했습니다. 그다음에는 제작자가 폴더를 만들려고 명령을 실행하다 권한에 막혀 멈췄습니다."),
    el("같은 계정의 Antigravity CLI로", "같은 계정의 Antigravity CLI로 바꾸고(Gemini 3.8 Flash, 파일 편집만 허용), 폴더는 지휘자가 미리 만든 뒤 '명령 없이 파일만 쓰라'고 지시를 고쳤습니다."),
    el("권한을 넓히지 않고 해결.", "권한을 넓히지 않고 해결했습니다. 바꾼 이유는 결정 기록으로 남겼습니다."),
    raw('<h2 class="stage-title">이 사이트 자체가 결과물입니다</h2>', '<h2 class="stage-title">지금 보고 계신 이 사이트가 결과물입니다.</h2>'),
    raw('            <p class="experience-lead">이 사이트 자체가 결과물입니다.</p>\n', ""),
    el("지금 보고 계신 이 웹사이트 전체가", "메인과 케이스 다섯 개, 체험형 데모 세 개를 모두 위 방식으로 만들었습니다."),
    el("인플루언서 제안 자동화 케이스", "인플루언서 공구 후보 선별 &rarr;"),
],
"shortform": [
    raw("<title>숏폼 영상 생성기 | 케이스 스터디</title>", "<title>AI 제품 광고 영상 | 케이스 스터디</title>"),
    raw('content="숏폼 영상 생성기 | 케이스 스터디"', 'content="AI 제품 광고 영상 | 케이스 스터디"'),
    raw("<span>숏폼 영상 생성기</span>", "<span>AI 제품 광고 영상</span>"),
    raw('<h1 class="case-title">숏폼 영상 생성기</h1>', '<h1 class="case-title">AI 제품 광고 영상</h1>'),
    el("원작을 베끼지 않고 컷·자막·사운드", "AI로 만든 20초 제품 광고 3편입니다. 영상마다 어떻게 만들었고 무엇을 판단했는지 기록했습니다."),
    el("주 20~30개 소재를 A/B 하려면", "광고 소재를 매주 시험하려면 영상을 빠르고 싸게 만들어야 합니다."),
    el("생성형 AI로 소재를 사내 제작해", "생성형 AI 소재를 사내에서 만들어 매주 20~30개를 A/B 테스트해 봤습니다. 이번에는 월 1~4편, 편당 AI 비용 $20 이하를 목표로 잡았습니다."),
    el("영상을 베끼지 않고 구조만 배운다", "잘 된 영상에서는 구조만 배우기로 했습니다."),
    el("그래서 세 가지 원칙을 정했습니다.", "원칙은 세 가지입니다."),
    el("레퍼런스의 화면·소리·대사는 절대", "레퍼런스의 화면·소리·대사는 넣지 않습니다"),
    el("남의 영상에서는 만드는 방법만 배웁니다.", "남의 영상에서는 만드는 방법만 가져옵니다."),
    el("구조만 기록한 '청사진'을 만든다", "구조만 적은 '청사진'을 만듭니다"),
    el("장면 길이, 시선 끄는 방식, 자막 배치, 소리 구성을 기록합니다.", "장면 길이, 시선을 끄는 방식, 자막 위치, 소리 구성을 적습니다."),
    el("제품 장면은 실제 제품 사진을 바탕으로", "제품 장면은 실제 제품 사진으로 만듭니다"),
    el("AI가 그린 가짜 제품이 아니라", "AI가 새로 그린 제품은 쓰지 않습니다."),
    after("<strong>약관 먼저:</strong>", " 상업 이용을 막는 도구는 비교용으로만 썼습니다. Google Flow 워터마크는 약관에 따라 지우지 않았습니다.\n                "),
    raw("<strong>제품은 AI가 다시 그리지 않음:</strong>", "<strong>제품은 다시 그리지 않음:</strong>"),
    after("<strong>제품은 다시 그리지 않음:</strong>", " 공식몰 제품 사진 7장 중 4장을 썼고, 유명인 모델 사진은 초상권 때문에 뺐습니다.\n                "),
    raw("<strong>권리 동의를 대신하지 않음 &rarr; 실제 사진에 움직임:</strong>", "<strong>실제 사진에 움직임:</strong>"),
    after("<strong>실제 사진에 움직임:</strong>", " 권리 동의를 AI로 대신할 수 없어, 제품 장면은 실제 사진에 카메라 움직임과 빛 효과를 입혀 PC에서 만들었습니다.\n                "),
    after("<strong>의료 효과 표현 제외:</strong>", " 대본과 화면에서 의료 효과를 떠올리게 하는 표현을 뺐습니다.\n                "),
    el("레퍼런스 영상 분석부터 청사진", "분석, 청사진, 제작을 나눠 AI에게 맡겼습니다."),
    after("<strong>레퍼런스 영상 분석:</strong>", " 잘 된 숏폼의 장면 길이, 자막, 소리 구조를 뜯어봅니다."),
    after("<strong>청사진:</strong>", " 화면·소리·대사는 빼고 구조만 기록합니다."),
    after("<strong>우리 제품 영상 생성:</strong>", " 청사진 구조 위에 실제 제품 사진으로 영상을 만듭니다."),
    raw('<h3 class="subsection-title">역할 분담</h3>', '<h3 class="subsection-title">역할 분담 — 첫 번째 영상(9:16 숏폼)</h3>'),
    el("첫 제품 숏폼 프로토타입 완성", "첫 영상은 AI 현금 비용 $0, 약 61분 만에 나왔습니다."),
    el("완성 영상 확인", "완성 영상 3편"),
],
}

def once(html, s, name):
    c = html.count(s)
    if c != 1:
        raise ValueError(f"[{name}] {c}회 발견 (1회여야 함): {s[:40]!r}")
    return html.index(s)

def apply(html, edits, name):
    for e in edits:
        kind, a, b = e
        if kind == "raw":
            once(html, a, name)
            html = html.replace(a, b)
        elif kind == "after":
            i = once(html, a, name) + len(a)
            j = html.index("</", i)
            html = html[:i] + b + html[j:]
        elif kind in ("el", "delp"):
            i = once(html, a, name)
            s = html.rfind(">", 0, i) + 1
            o = html.rfind("<", 0, s)
            tag = re.match(r"<([a-zA-Z0-9]+)", html[o:]).group(1)
            close = html.index(f"</{tag}>", i)
            if kind == "el":
                lead = html[s:i]
                ws = lead if lead.strip() == "" else ""
                tail_ws = re.search(r"\s*$", html[i:close]).group(0)
                html = html[:s] + ws + b + tail_ws + html[close:]
            else:
                ls = html.rfind("\n", 0, o) + 1
                le = html.index("\n", close) + 1
                html = html[:ls] + html[le:]
    return html

def main():
    out = {}
    for name, edits in EDITS.items():
        p = os.path.join(ROOT, name, "index.html")
        html = open(p, encoding="utf-8", newline="").read()
        crlf = "\r\n" in html
        html = html.replace("\r\n", "\n")
        k = html.index("<body")
        head_edits = [e for e in edits if e[0] == "raw" and ("<title>" in e[1] or e[1].startswith('content="'))]
        body_edits = [e for e in edits if e not in head_edits]
        head = apply(html[:k], head_edits, name + "/head")
        body = apply(html[k:], body_edits, name)
        result = head + body
        out[p] = (result.replace("\n", "\r\n") if crlf else result, len(edits))
    for p, (html, n) in out.items():
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write(html)
        print(f"OK {n:2d}건  {os.path.relpath(p, ROOT)}")

if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print("중단 — 저장한 파일 없음:", e)
        sys.exit(1)
