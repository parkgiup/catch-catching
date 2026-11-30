# CATCH CATCHING PRO V4.0.4 — single file edition
# pip install streamlit
import json


CARDIO_DATA = [{'category': '흉통', 'pattern': '가슴통증', 'count': 1079, 'status': '관찰'},
 {'category': '흉통', 'pattern': '가슴통증호소', 'count': 205, 'status': '관찰'},
 {'category': '흉통', 'pattern': '흉통', 'count': 370, 'status': '관찰'},
 {'category': '흉통', 'pattern': '가슴이아프', 'count': 250, 'status': '관찰'},
 {'category': '흉통', 'pattern': '가슴아프', 'count': 17, 'status': '관찰'},
 {'category': '흉통', 'pattern': '가슴이아파', 'count': 30, 'status': '관찰'},
 {'category': '흉통', 'pattern': '가슴아파', 'count': 6, 'status': '관찰'},
 {'category': '흉통', 'pattern': '가슴통증있', 'count': 24, 'status': '관찰'},
 {'category': '흉통', 'pattern': '흉부통증', 'count': 1, 'status': '관찰'},
 {'category': '흉통', 'pattern': '가슴쪽통증', 'count': 4, 'status': '관찰'},
 {'category': '흉부압박감', 'pattern': '가슴이답답', 'count': 303, 'status': '관찰'},
 {'category': '흉부압박감', 'pattern': '가슴답답', 'count': 174, 'status': '관찰'},
 {'category': '흉부압박감', 'pattern': '흉부답답', 'count': 4, 'status': '관찰'},
 {'category': '흉부압박감', 'pattern': '가슴이조', 'count': 30, 'status': '관찰'},
 {'category': '흉부압박감', 'pattern': '가슴조', 'count': 7, 'status': '관찰'},
 {'category': '흉부압박감', 'pattern': '가슴이쥐어', 'count': 10, 'status': '관찰'},
 {'category': '흉부압박감', 'pattern': '가슴을쥐어', 'count': 4, 'status': '관찰'},
 {'category': '흉부압박감', 'pattern': '가슴이눌', 'count': 0, 'status': '확장 후보'},
 {'category': '흉부압박감', 'pattern': '가슴이뻐근', 'count': 4, 'status': '관찰'},
 {'category': '흉부압박감', 'pattern': '가슴이먹먹', 'count': 1, 'status': '관찰'},
 {'category': '흉부압박감', 'pattern': '가슴이꽉', 'count': 0, 'status': '확장 후보'},
 {'category': '호흡곤란', 'pattern': '호흡곤란', 'count': 986, 'status': '관찰'},
 {'category': '호흡곤란', 'pattern': '숨이차', 'count': 56, 'status': '관찰'},
 {'category': '호흡곤란', 'pattern': '숨차', 'count': 5, 'status': '관찰'},
 {'category': '호흡곤란', 'pattern': '숨이안쉬', 'count': 36, 'status': '관찰'},
 {'category': '호흡곤란', 'pattern': '숨을못쉬', 'count': 73, 'status': '관찰'},
 {'category': '호흡곤란', 'pattern': '숨쉬기힘', 'count': 71, 'status': '관찰'},
 {'category': '호흡곤란', 'pattern': '호흡이힘', 'count': 28, 'status': '관찰'},
 {'category': '호흡곤란', 'pattern': '숨쉬기어렵', 'count': 3, 'status': '관찰'},
 {'category': '호흡곤란', 'pattern': '숨이막', 'count': 3, 'status': '관찰'},
 {'category': '호흡곤란', 'pattern': '숨막', 'count': 0, 'status': '확장 후보'},
 {'category': '호흡곤란', 'pattern': '숨쉬기가힘', 'count': 36, 'status': '관찰'},
 {'category': '호흡곤란', 'pattern': '호흡힘', 'count': 20, 'status': '관찰'},
 {'category': '호흡곤란', 'pattern': '숨이잘안', 'count': 20, 'status': '관찰'},
 {'category': '호흡곤란', 'pattern': '숨못쉬', 'count': 1, 'status': '관찰'},
 {'category': '발한', 'pattern': '식은땀', 'count': 317, 'status': '관찰'},
 {'category': '발한', 'pattern': '진땀', 'count': 1, 'status': '관찰'},
 {'category': '발한', 'pattern': '땀이많', 'count': 10, 'status': '관찰'},
 {'category': '발한', 'pattern': '땀을많', 'count': 12, 'status': '관찰'},
 {'category': '발한', 'pattern': '땀이난', 'count': 22, 'status': '관찰'},
 {'category': '발한', 'pattern': '땀을흘', 'count': 28, 'status': '관찰'},
 {'category': '오심', 'pattern': '오심', 'count': 26, 'status': '관찰'},
 {'category': '오심', 'pattern': '메스껍', 'count': 5, 'status': '관찰'},
 {'category': '오심', 'pattern': '메슥', 'count': 0, 'status': '확장 후보'},
 {'category': '오심', 'pattern': '미식', 'count': 4, 'status': '관찰'},
 {'category': '오심', 'pattern': '울렁', 'count': 8, 'status': '관찰'},
 {'category': '오심', 'pattern': '토할것', 'count': 1, 'status': '관찰'},
 {'category': '오심', 'pattern': '구역', 'count': 5, 'status': '관찰'},
 {'category': '오심', 'pattern': '속이니글', 'count': 0, 'status': '확장 후보'},
 {'category': '구토', 'pattern': '구토', 'count': 118, 'status': '관찰'},
 {'category': '구토', 'pattern': '토했', 'count': 4, 'status': '관찰'},
 {'category': '구토', 'pattern': '토하', 'count': 24, 'status': '관찰'},
 {'category': '구토', 'pattern': '토함', 'count': 3, 'status': '관찰'},
 {'category': '구토', 'pattern': '토를', 'count': 8, 'status': '관찰'},
 {'category': '어지럼', 'pattern': '어지럽', 'count': 140, 'status': '관찰'},
 {'category': '어지럼', 'pattern': '어지러', 'count': 69, 'status': '관찰'},
 {'category': '어지럼', 'pattern': '어지럼', 'count': 107, 'status': '관찰'},
 {'category': '어지럼', 'pattern': '현기증', 'count': 7, 'status': '관찰'},
 {'category': '어지럼', 'pattern': '핑돌', 'count': 1, 'status': '관찰'},
 {'category': '어지럼', 'pattern': '빙빙', 'count': 1, 'status': '관찰'},
 {'category': '실신·쓰러짐', 'pattern': '실신', 'count': 24, 'status': '관찰'},
 {'category': '실신·쓰러짐', 'pattern': '쓰러', 'count': 451, 'status': '관찰'},
 {'category': '실신·쓰러짐', 'pattern': '기절', 'count': 4, 'status': '관찰'},
 {'category': '의식 이상', 'pattern': '의식저하', 'count': 27, 'status': '관찰'},
 {'category': '의식 이상', 'pattern': '의식없', 'count': 82, 'status': '관찰'},
 {'category': '의식 이상', 'pattern': '의식이없', 'count': 18, 'status': '관찰'},
 {'category': '의식 이상', 'pattern': '의식혼미', 'count': 15, 'status': '관찰'},
 {'category': '의식 이상', 'pattern': '반응없', 'count': 14, 'status': '관찰'},
 {'category': '의식 이상', 'pattern': '반응이없', 'count': 2, 'status': '관찰'},
 {'category': '심계항진', 'pattern': '두근', 'count': 67, 'status': '관찰'},
 {'category': '심계항진', 'pattern': '심계항진', 'count': 28, 'status': '관찰'},
 {'category': '심계항진', 'pattern': '심장이빨리', 'count': 52, 'status': '관찰'},
 {'category': '심계항진', 'pattern': '심장이뛴', 'count': 5, 'status': '관찰'},
 {'category': '심계항진', 'pattern': '심장두근', 'count': 4, 'status': '관찰'},
 {'category': '심계항진', 'pattern': '맥박이빠', 'count': 1, 'status': '관찰'},
 {'category': '상복부 불편', 'pattern': '명치', 'count': 74, 'status': '관찰'},
 {'category': '상복부 불편', 'pattern': '체한', 'count': 26, 'status': '관찰'},
 {'category': '상복부 불편', 'pattern': '체했', 'count': 2, 'status': '관찰'},
 {'category': '상복부 불편', 'pattern': '소화불량', 'count': 3, 'status': '관찰'},
 {'category': '상복부 불편', 'pattern': '속이답답', 'count': 10, 'status': '관찰'},
 {'category': '상복부 불편', 'pattern': '속답답', 'count': 1, 'status': '관찰'},
 {'category': '상복부 불편', 'pattern': '상복부', 'count': 2, 'status': '관찰'},
 {'category': '작열감', 'pattern': '타는듯', 'count': 0, 'status': '확장 후보'},
 {'category': '작열감', 'pattern': '화끈', 'count': 1, 'status': '관찰'},
 {'category': '작열감', 'pattern': '불이오른', 'count': 1, 'status': '관찰'},
 {'category': '작열감', 'pattern': '불타', 'count': 2, 'status': '관찰'},
 {'category': '작열감', 'pattern': '쓰리', 'count': 6, 'status': '관찰'},
 {'category': '작열감', 'pattern': '작열', 'count': 0, 'status': '확장 후보'},
 {'category': '통증 양상', 'pattern': '쥐어짜', 'count': 52, 'status': '관찰'},
 {'category': '통증 양상', 'pattern': '쥐어짠', 'count': 3, 'status': '관찰'},
 {'category': '통증 양상', 'pattern': '짓누르', 'count': 2, 'status': '관찰'},
 {'category': '통증 양상', 'pattern': '찌르', 'count': 11, 'status': '관찰'},
 {'category': '통증 양상', 'pattern': '찌릿', 'count': 5, 'status': '관찰'},
 {'category': '통증 양상', 'pattern': '콕콕', 'count': 5, 'status': '관찰'},
 {'category': '통증 양상', 'pattern': '칼로', 'count': 1, 'status': '관찰'},
 {'category': '통증 양상', 'pattern': '찢어', 'count': 24, 'status': '관찰'},
 {'category': '통증 양상', 'pattern': '뻐근', 'count': 6, 'status': '관찰'},
 {'category': '방사 가능 위치', 'pattern': '왼팔', 'count': 3, 'status': '관찰'},
 {'category': '방사 가능 위치', 'pattern': '좌측팔', 'count': 1, 'status': '관찰'},
 {'category': '방사 가능 위치', 'pattern': '어깨', 'count': 43, 'status': '관찰'},
 {'category': '방사 가능 위치', 'pattern': '턱', 'count': 4, 'status': '관찰'},
 {'category': '방사 가능 위치', 'pattern': '등쪽', 'count': 18, 'status': '관찰'},
 {'category': '방사 가능 위치', 'pattern': '등통증', 'count': 18, 'status': '관찰'},
 {'category': '방사 가능 위치', 'pattern': '목뒤', 'count': 1, 'status': '관찰'},
 {'category': '방사 가능 위치', 'pattern': '방사통', 'count': 94, 'status': '관찰'},
 {'category': '급성 발현', 'pattern': '갑자기', 'count': 430, 'status': '관찰'},
 {'category': '급성 발현', 'pattern': '급작', 'count': 0, 'status': '확장 후보'},
 {'category': '급성 발현', 'pattern': '갑작', 'count': 2, 'status': '관찰'},
 {'category': '급성 발현', 'pattern': '방금', 'count': 65, 'status': '관찰'},
 {'category': '지속·반복', 'pattern': '지속', 'count': 53, 'status': '관찰'},
 {'category': '지속·반복', 'pattern': '계속', 'count': 62, 'status': '관찰'},
 {'category': '지속·반복', 'pattern': '간헐', 'count': 7, 'status': '관찰'},
 {'category': '지속·반복', 'pattern': '반복', 'count': 12, 'status': '관찰'},
 {'category': '지속·반복', 'pattern': '왔다갔다', 'count': 5, 'status': '관찰'},
 {'category': '심혈관 병력 단서', 'pattern': '심근경색', 'count': 324, 'status': '관찰'},
 {'category': '심혈관 병력 단서', 'pattern': '협심증', 'count': 379, 'status': '관찰'},
 {'category': '심혈관 병력 단서', 'pattern': '스텐트', 'count': 117, 'status': '관찰'},
 {'category': '심혈관 병력 단서', 'pattern': '심장질환', 'count': 257, 'status': '관찰'},
 {'category': '심혈관 병력 단서', 'pattern': '심장약', 'count': 71, 'status': '관찰'},
 {'category': '심혈관 병력 단서', 'pattern': '부정맥', 'count': 184, 'status': '관찰'},
 {'category': '심혈관 병력 단서', 'pattern': '심부전', 'count': 40, 'status': '관찰'},
 {'category': '위험인자 단서', 'pattern': '고혈압', 'count': 223, 'status': '관찰'},
 {'category': '위험인자 단서', 'pattern': '당뇨', 'count': 187, 'status': '관찰'},
 {'category': '위험인자 단서', 'pattern': '고지혈증', 'count': 52, 'status': '관찰'},
 {'category': '위험인자 단서', 'pattern': '흡연', 'count': 0, 'status': '확장 후보'},
 {'category': '활동·자세 단서', 'pattern': '운동', 'count': 26, 'status': '관찰'},
 {'category': '활동·자세 단서', 'pattern': '걷다가', 'count': 0, 'status': '확장 후보'},
 {'category': '활동·자세 단서', 'pattern': '걸어', 'count': 9, 'status': '관찰'},
 {'category': '활동·자세 단서', 'pattern': '계단', 'count': 3, 'status': '관찰'},
 {'category': '활동·자세 단서', 'pattern': '누우면', 'count': 0, 'status': '확장 후보'},
 {'category': '활동·자세 단서', 'pattern': '누워', 'count': 49, 'status': '관찰'},
 {'category': '활동·자세 단서', 'pattern': '움직', 'count': 56, 'status': '관찰'},
 {'category': '활동·자세 단서', 'pattern': '숨쉴때', 'count': 3, 'status': '관찰'},
 {'category': '활동·자세 단서', 'pattern': '심호흡', 'count': 11, 'status': '관찰'},
 {'category': '활동·자세 단서', 'pattern': '식후', 'count': 1, 'status': '관찰'},
 {'category': '활동·자세 단서', 'pattern': '식사', 'count': 61, 'status': '관찰'},
 {'category': '부정·불확실 단서', 'pattern': '없음', 'count': 469, 'status': '관찰'},
 {'category': '부정·불확실 단서', 'pattern': '없다고', 'count': 67, 'status': '관찰'},
 {'category': '부정·불확실 단서', 'pattern': '없다', 'count': 236, 'status': '관찰'},
 {'category': '부정·불확실 단서', 'pattern': '않음', 'count': 60, 'status': '관찰'},
 {'category': '부정·불확실 단서', 'pattern': '않다', 'count': 20, 'status': '관찰'},
 {'category': '부정·불확실 단서', 'pattern': '않고', 'count': 2, 'status': '관찰'},
 {'category': '부정·불확실 단서', 'pattern': '아니', 'count': 17, 'status': '관찰'},
 {'category': '부정·불확실 단서', 'pattern': '모르', 'count': 30, 'status': '관찰'},
 {'category': '부정·불확실 단서', 'pattern': '같다고', 'count': 40, 'status': '관찰'},
 {'category': '부정·불확실 단서', 'pattern': '것같', 'count': 123, 'status': '관찰'},
 {'category': '부정·불확실 단서', 'pattern': '이상없', 'count': 11, 'status': '관찰'}]

EXPRESSION_DATA = [{'concept_id': 'face',
  'meaning': '안면 비대칭',
  'expression': '입이 돌아갔다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'face',
  'meaning': '안면 비대칭',
  'expression': '입꼬리가 처졌다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'face',
  'meaning': '안면 비대칭',
  'expression': '얼굴 한쪽이 내려앉았다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'face',
  'meaning': '안면 비대칭',
  'expression': '웃으면 입이 비뚤어진다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'face',
  'meaning': '안면 비대칭',
  'expression': '한쪽으로 침이 흐른다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'face',
  'meaning': '안면 비대칭',
  'expression': '입이 삐뚤어졌다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'arm',
  'meaning': '편측 상지 근력저하',
  'expression': '한쪽 팔을 못 든다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'arm',
  'meaning': '편측 상지 근력저하',
  'expression': '오른팔에 힘이 없다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'arm',
  'meaning': '편측 상지 근력저하',
  'expression': '왼팔이 축 늘어졌다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'arm',
  'meaning': '편측 상지 근력저하',
  'expression': '한쪽 손에 힘이 빠졌다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'arm',
  'meaning': '편측 상지 근력저하',
  'expression': '한쪽 팔이 말을 안 듣는다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'leg',
  'meaning': '편측 하지 근력저하',
  'expression': '한쪽 다리가 안 움직인다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'leg',
  'meaning': '편측 하지 근력저하',
  'expression': '오른다리를 질질 끈다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'leg',
  'meaning': '편측 하지 근력저하',
  'expression': '왼다리에 힘이 빠졌다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'leg',
  'meaning': '편측 하지 근력저하',
  'expression': '한쪽 다리가 풀린다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'sensory',
  'meaning': '편측 감각 이상',
  'expression': '몸 한쪽이 저리다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'sensory',
  'meaning': '편측 감각 이상',
  'expression': '한쪽 팔 감각이 없다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'sensory',
  'meaning': '편측 감각 이상',
  'expression': '반쪽 몸이 둔하다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'sensory',
  'meaning': '편측 감각 이상',
  'expression': '한쪽 다리가 남의 살 같다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'dysarthria',
  'meaning': '구음장애',
  'expression': '말이 어눌하다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'dysarthria',
  'meaning': '구음장애',
  'expression': '혀가 꼬인다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'dysarthria',
  'meaning': '구음장애',
  'expression': '발음이 뭉개진다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'dysarthria',
  'meaning': '구음장애',
  'expression': '말이 꼬인다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'dysarthria',
  'meaning': '구음장애',
  'expression': '말이 불분명하다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'aphasia',
  'meaning': '언어장애 가능',
  'expression': '말이 안 나온다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'aphasia',
  'meaning': '언어장애 가능',
  'expression': '말을 못 알아듣는다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'aphasia',
  'meaning': '언어장애 가능',
  'expression': '엉뚱한 말을 한다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'aphasia',
  'meaning': '언어장애 가능',
  'expression': '단어가 생각 안 난다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'aphasia',
  'meaning': '언어장애 가능',
  'expression': '하고 싶은 말을 못 한다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'balance',
  'meaning': '균형 장애',
  'expression': '몸이 한쪽으로 쏠린다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'balance',
  'meaning': '균형 장애',
  'expression': '중심을 못 잡는다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'balance',
  'meaning': '균형 장애',
  'expression': '술 취한 듯 비틀거린다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'balance',
  'meaning': '균형 장애',
  'expression': '똑바로 못 걷는다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'balance',
  'meaning': '균형 장애',
  'expression': '갑자기 서 있지 못한다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'coordination',
  'meaning': '운동실조 가능',
  'expression': '손이 엉뚱한 곳으로 간다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'coordination',
  'meaning': '운동실조 가능',
  'expression': '물건을 제대로 못 집는다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'coordination',
  'meaning': '운동실조 가능',
  'expression': '젓가락질이 갑자기 안 된다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'diplopia',
  'meaning': '복시',
  'expression': '물체가 두 개로 보인다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'diplopia',
  'meaning': '복시',
  'expression': '사람이 겹쳐 보인다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'diplopia',
  'meaning': '복시',
  'expression': '두 눈으로 보면 겹친다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'vision',
  'meaning': '시각 이상',
  'expression': '한쪽 눈이 안 보인다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'vision',
  'meaning': '시각 이상',
  'expression': '앞이 반만 보인다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'vision',
  'meaning': '시각 이상',
  'expression': '한쪽 눈앞이 깜깜하다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'vision',
  'meaning': '시각 이상',
  'expression': '시야 한쪽이 사라졌다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'gaze',
  'meaning': '안구 편위 가능',
  'expression': '눈이 한쪽으로 돌아갔다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'gaze',
  'meaning': '안구 편위 가능',
  'expression': '계속 한쪽만 쳐다본다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'dysphagia',
  'meaning': '연하장애 가능',
  'expression': '물을 못 삼킨다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'dysphagia',
  'meaning': '연하장애 가능',
  'expression': '침을 못 삼킨다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'dysphagia',
  'meaning': '연하장애 가능',
  'expression': '갑자기 사레가 든다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'headache',
  'meaning': '심한 두통',
  'expression': '머리가 터질 것 같다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'headache',
  'meaning': '심한 두통',
  'expression': '머리를 망치로 맞은 것 같다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'headache',
  'meaning': '심한 두통',
  'expression': '갑자기 극심한 두통이 생겼다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'headache',
  'meaning': '심한 두통',
  'expression': '살면서 처음 겪는 두통이다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'vertigo',
  'meaning': '어지럼',
  'expression': '세상이 빙빙 돈다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'vertigo',
  'meaning': '어지럼',
  'expression': '천장이 돌아간다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'vertigo',
  'meaning': '어지럼',
  'expression': '땅이 흔들리는 것 같다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'vertigo',
  'meaning': '어지럼',
  'expression': '어질어질하다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'vertigo',
  'meaning': '어지럼',
  'expression': '핑 돈다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'consciousness',
  'meaning': '의식 변화',
  'expression': '불러도 반응이 없다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'consciousness',
  'meaning': '의식 변화',
  'expression': '깨워도 못 일어난다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'consciousness',
  'meaning': '의식 변화',
  'expression': '멍하게 있다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'consciousness',
  'meaning': '의식 변화',
  'expression': '사람을 못 알아본다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'consciousness',
  'meaning': '의식 변화',
  'expression': '대답이 이상하다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'vomit',
  'meaning': '구토',
  'expression': '토한다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'vomit',
  'meaning': '구토',
  'expression': '게워낸다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'vomit',
  'meaning': '구토',
  'expression': '구역질이 난다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'seizure',
  'meaning': '경련 가능',
  'expression': '몸을 떤다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'seizure',
  'meaning': '경련 가능',
  'expression': '팔다리를 떤다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'seizure',
  'meaning': '경련 가능',
  'expression': '몸이 뻣뻣해졌다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'seizure',
  'meaning': '경련 가능',
  'expression': '경련을 한다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'onset',
  'meaning': '급성 발현',
  'expression': '갑자기 시작됐다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'onset',
  'meaning': '급성 발현',
  'expression': '방금 전부터 그렇다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'onset',
  'meaning': '급성 발현',
  'expression': '갑작스럽게 이상해졌다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'resolved',
  'meaning': '증상 소실 단서',
  'expression': '아까는 그랬는데 지금은 괜찮다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'resolved',
  'meaning': '증상 소실 단서',
  'expression': '증상이 왔다가 사라졌다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'resolved',
  'meaning': '증상 소실 단서',
  'expression': '마비가 풀렸다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'wake',
  'meaning': '기상 시 발견',
  'expression': '자고 일어나니 이상하다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'wake',
  'meaning': '기상 시 발견',
  'expression': '아침에 일어나 보니 그렇다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'wake',
  'meaning': '기상 시 발견',
  'expression': '잠에서 깬 뒤 발견했다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'chest',
  'meaning': '흉부 불편감',
  'expression': '가슴이 아프다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'chest',
  'meaning': '흉부 불편감',
  'expression': '가슴이 꽉 조인다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'chest',
  'meaning': '흉부 불편감',
  'expression': '가슴이 짓눌린다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'chest',
  'meaning': '흉부 불편감',
  'expression': '명치가 답답하다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'chest',
  'meaning': '흉부 불편감',
  'expression': '가슴이 먹먹하다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'dyspnea',
  'meaning': '호흡곤란',
  'expression': '숨이 차다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'dyspnea',
  'meaning': '호흡곤란',
  'expression': '숨이 안 쉬어진다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'dyspnea',
  'meaning': '호흡곤란',
  'expression': '숨쉬기 힘들다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'dyspnea',
  'meaning': '호흡곤란',
  'expression': '숨이 막힌다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'sweat',
  'meaning': '발한',
  'expression': '식은땀이 난다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'sweat',
  'meaning': '발한',
  'expression': '진땀이 난다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'sweat',
  'meaning': '발한',
  'expression': '찬 땀이 난다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'nausea',
  'meaning': '오심',
  'expression': '속이 울렁거린다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'nausea',
  'meaning': '오심',
  'expression': '메스껍다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'nausea',
  'meaning': '오심',
  'expression': '토할 것 같다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'collapse',
  'meaning': '쓰러짐',
  'expression': '갑자기 쓰러졌다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'collapse',
  'meaning': '쓰러짐',
  'expression': '주저앉았다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'collapse',
  'meaning': '쓰러짐',
  'expression': '픽 넘어졌다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'breathing',
  'meaning': '비정상 호흡 가능',
  'expression': '숨을 안 쉰다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'breathing',
  'meaning': '비정상 호흡 가능',
  'expression': '헐떡거리기만 한다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'breathing',
  'meaning': '비정상 호흡 가능',
  'expression': '숨이 멎었다',
  'region': '공통',
  'source_type': '문헌 참고 합성',
  'review': '검토대기'},
 {'concept_id': 'face',
  'meaning': '안면 비대칭',
  'expression': '입이 삐뚤어졌당께',
  'region': '전라',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'},
 {'concept_id': 'arm',
  'meaning': '편측 상지 근력저하',
  'expression': '한쪽 팔에 힘이 없당께요',
  'region': '전라',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'},
 {'concept_id': 'balance',
  'meaning': '균형 장애',
  'expression': '몸이 한쪽으로 쏠린다니까라우',
  'region': '전라',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'},
 {'concept_id': 'chest',
  'meaning': '흉부 불편감',
  'expression': '가슴이 꽉 막힌 것 같당께',
  'region': '전라',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'},
 {'concept_id': 'dysarthria',
  'meaning': '구음장애',
  'expression': '말이 어눌해부렀어요',
  'region': '전라',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'},
 {'concept_id': 'face',
  'meaning': '안면 비대칭',
  'expression': '입이 와 이래 돌아갔노',
  'region': '경상',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'},
 {'concept_id': 'arm',
  'meaning': '편측 상지 근력저하',
  'expression': '한쪽 팔에 힘이 없다 카이',
  'region': '경상',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'},
 {'concept_id': 'dysarthria',
  'meaning': '구음장애',
  'expression': '말이 꼬인다 카더라',
  'region': '경상',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'},
 {'concept_id': 'chest',
  'meaning': '흉부 불편감',
  'expression': '가슴이 답답하다 카는데',
  'region': '경상',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'},
 {'concept_id': 'vertigo',
  'meaning': '어지럼',
  'expression': '머리가 핑 돈다 카네',
  'region': '경상',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'},
 {'concept_id': 'face',
  'meaning': '안면 비대칭',
  'expression': '입이 돌아갔어유',
  'region': '충청',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'},
 {'concept_id': 'arm',
  'meaning': '편측 상지 근력저하',
  'expression': '한쪽 팔에 힘이 없어유',
  'region': '충청',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'},
 {'concept_id': 'dysarthria',
  'meaning': '구음장애',
  'expression': '말이 꼬여유',
  'region': '충청',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'},
 {'concept_id': 'chest',
  'meaning': '흉부 불편감',
  'expression': '가슴이 꽉 막힌 것 같아유',
  'region': '충청',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'},
 {'concept_id': 'balance',
  'meaning': '균형 장애',
  'expression': '중심을 못 잡아유',
  'region': '충청',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'},
 {'concept_id': 'chest',
  'meaning': '흉부 불편감',
  'expression': '가슴이 답답하우다',
  'region': '제주',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'},
 {'concept_id': 'arm',
  'meaning': '편측 상지 근력저하',
  'expression': '한쪽 팔에 힘이 없수다',
  'region': '제주',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'},
 {'concept_id': 'vertigo',
  'meaning': '어지럼',
  'expression': '머리가 어지럽수다',
  'region': '제주',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'},
 {'concept_id': 'arm',
  'meaning': '편측 상지 근력저하',
  'expression': '한쪽 팔에 힘이 없드래요',
  'region': '강원',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'},
 {'concept_id': 'balance',
  'meaning': '균형 장애',
  'expression': '몸이 자꾸 쏠린대요',
  'region': '강원',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'},
 {'concept_id': 'dysarthria',
  'meaning': '구음장애',
  'expression': '말이 꼬인다드래요',
  'region': '강원',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'},
 {'concept_id': 'arm',
  'meaning': '편측 상지 근력저하',
  'expression': '한쪽 팔이 힘이 안 들어가요',
  'region': '수도권',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'},
 {'concept_id': 'aphasia',
  'meaning': '언어장애 가능',
  'expression': '말이 입 밖으로 안 나와요',
  'region': '수도권',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'},
 {'concept_id': 'chest',
  'meaning': '흉부 불편감',
  'expression': '가슴이 꽉 막힌 느낌이래요',
  'region': '수도권',
  'source_type': '방언형 합성 후보',
  'review': '지역 화자 검토대기'}]

PROTOCOL_DATA = {'흉통 / 급성관상동맥증후군 감별': {'source': '표준지침 pp.225–228; 가이드북 p.29',
                       'assessment': ['의식·활력징후·산소포화도, 흉통 발생시간·지속시간·유발/완화·위치·방사·강도',
                                      '발기부전제 복용력, 아스피린 알레르기, 심혈관 위험인자, 폐부종 소견'],
                       'care': ['초기 평가 및 처치, 심전도 검사 및 지속 감시; 12유도 심전도와 전송은 자격 및 지침에 따름',
                                '2023 지침의 산소 목표 94% 이상: 실제 투여는 현행 지침 및 환자 상태 확인',
                                'NTG 및 정맥로 확보, CPAP는 적응증·금기·자격·직접의료지도 기준 확인'],
                       'caution': ['2023 NTG 금기: 수축기혈압 90 이하, 맥박 50 미만, 심부전 없는 빈맥 100 초과, 최근 PDE5 억제제(약물별 24/48시간), '
                                   '우심실경색 의심, 과민반응, 녹내장·두부외상·뇌출혈·중증빈혈; 투여 후 수축기혈압 20 이상 감소 시 추가 금지',
                                   'CPAP 금기: 의식저하/자발호흡 없음, 심한 안면외상, 혈역학 불안정, 기흉 의심',
                                   'ST 상승 시 재관류 가능 병원 및 사전 연락; 불안정 시 의료지도'],
                       'equipment': ['활력징후 측정기 및 산소포화도계',
                                     '심전도 모니터 및 12유도 전극',
                                     'AED',
                                     '산소 및 환기 장비',
                                     '약물·정맥로 세트 (자격/의료지도 확인)',
                                     'CPAP (적응증 해당 시)']},
 '급성 뇌졸중의증': {'source': '표준지침 pp.249–253; 가이드북 pp.20,25',
              'assessment': ['최종 정상 시간(LNT), 최초 이상 발견 시간(FAT), 증상 변화', '활력징후, 의식, 혈당, CPSS 및 CSTAT 평가'],
              'care': ['초기 평가, 필요 시 기도·산소·환기 지원', '심전도 감시, 저혈당 확인 및 해당 지침 적용, 선별검사 양성 시 병원 사전 연락'],
              'caution': ['의식 없는 환자 경구투여 금지; 평가로 이송 지연 금지', '병원 전 임의 혈압 조절 금지; 불필요한 정맥로 확보 지양'],
              'equipment': ['혈당측정기', '활력징후 측정기', '심전도 모니터', '산소 및 환기 장비', '흡인기', '이송 들것']},
 '고온 환경 질환': {'source': '표준지침 pp.383–386',
              'assessment': ['고온 노출, 의식, 체온, 활력징후, 혈당'],
              'care': ['고온 환경에서 이동, 의복 제거 및 냉각', '의식저하 시 열사병 고려, 신속 이송 및 기도·환기 지원, 냉각 지속'],
              'caution': ['의식저하 시 경구 수분 금지; 지속 의식저하는 다른 원인도 고려', '정맥로 및 수액은 자격과 직접의료지도 확인'],
              'equipment': ['체온계', '활력징후 측정기', '혈당측정기', '냉각용 물·선풍기·얼음주머니', '산소 및 환기 장비']},
 '급성 저혈당 의증': {'source': '표준지침 pp.259–260; 가이드북 p.28',
               'assessment': ['혈당, 의식, 식사 및 당뇨약 복용, 활동량'],
               'care': ['초기 평가, 혈당 측정 및 재평가', '의식 명료 및 구역반사 확인 후 경구 포도당 고려; 의식저하 시 자격·의료지도에 따른 정맥 포도당'],
               'caution': ['의식저하 시 경구 투여 금지', '포도당 투여 후 의식 미회복 시 뇌졸중 등 다른 원인 감별 및 의료지도'],
               'equipment': ['혈당측정기', '활력징후 측정기', '포도당 및 정맥로 세트 (자격 확인)', '흡인기', '산소 및 환기 장비']}}

import re,json
from pathlib import Path
from collections import defaultdict

EXTRA={'흉통':['가슴은안아파','가슴이안아파','가슴은아프','가슴이아팠','가슴은안아프','가슴이아프지','가슴이아픈지'],'흉부압박감':['가슴이꽉막','가슴이조여','가슴이답답','가슴은답답'],'호흡곤란':['숨이안쉬어','숨이차지','숨은차지'],'편측 근력저하':['한쪽팔에힘이없','한쪽다리에힘이없','편마비','한쪽팔다리마비','한쪽팔이안올라'],'언어 이상':['말이어눌','발음이어눌','말을못','말이안나','말이꼬'],'안면 이상':['입이돌아','안면마비','얼굴한쪽이처','입꼬리가처'],'두통':['두통','머리가깨','머리가아프'],'고온 노출':['폭염','더운곳','더운환경','더워','여름','햇볕','열사병','고온'],'저혈당 단서':['저혈당','인슐린','공복','밥을못먹','손떨'],'비정상 호흡':['숨을안쉬','호흡없','숨을쉬지않','헐떡','숨이없']}
SKIP={'부정·불확실 단서','활동·자세 단서'}
def norm(s): return re.sub(r'\s+','',s.lower())
def analyze(text):
    groups=defaultdict(set)
    for r in CARDIO_DATA:
        if r['category'] not in SKIP: groups[r['category']].add(r['pattern'])
    for k,v in EXTRA.items(): groups[k].update(v)
    mapping={'face':'안면 이상','arm':'편측 근력저하','leg':'편측 근력저하','dysarthria':'언어 이상','aphasia':'언어 이상','balance':'보행장애','coordination':'보행장애','diplopia':'복시','vision':'시각 이상','sensory':'편측 감각 이상','gaze':'안구편위','dysphagia':'연하장애','headache':'두통','vertigo':'어지럼','consciousness':'의식 이상','seizure':'경련','vomit':'구토','onset':'급성 발현','resolved':'증상 소실','wake':'기상 시 발견','chest':'흉부압박감','dyspnea':'호흡곤란','sweat':'발한','nausea':'오심','collapse':'실신·쓰러짐','breathing':'비정상 호흡'}
    for r in EXPRESSION_DATA:
        if r['concept_id'] in mapping: groups[mapping[r['concept_id']]].add(norm(r['expression']))
    additions={'고온 노출':['날이더워','밭에서일','더운날'],'오심':['미식거','메슥','울렁'],'흉부압박감':['가슴이꽉조','가슴이조이','가슴이쪼이'],'방사 가능 위치':['왼쪽팔까지아프','왼팔까지아프'],'어지럼':['어질어질','어지러','어질허'],'보행장애':['비틀거','중심을못잡','한쪽으로쏠','다리를질질'],'복시':['두개로보','겹쳐보'],'언어 이상':['말도어눌','발음이뭉개','혀가꼬','말이이상'],'급성 발현':['갑자기','방금'],'증상 소실':['지금은괜찮','마비가풀','증상이사라'],'최종 정상 시간 단서':['까지는멀쩡','까지정상','마지막으로정상'],'편측 근력저하':['한쪽팔을못들','오른팔을못들','왼팔을못들'],'두통':['머리를망치로맞','머리가터질'],'발한':['식은땀','진땀']}
    for k,v in additions.items(): groups[k].update(v)
    out=[]
    for clause in re.split(r'[,.!?;\n]|는데|지만|않고|(?<=없고)|(?<=있고)|(?<=나고)|(?<=하고)',text):
        s=norm(clause)
        for cat,patterns in groups.items():
            matches=[]
            for p in sorted(patterns,key=lambda x:(-len(x),x)):
                for m in re.finditer(re.escape(p),s):
                    if any(m.start()<b and m.end()>a for a,b in matches): continue
                    matches.append(m.span()); a,b=m.span(); before=s[max(0,a-8):a]; after=s[b:b+9]; token=m.group()
                    status='현재'
                    if cat=='심혈관 병력 단서': status='병력/언급 확인 필요'
                    if re.search(r'가족력',before+after): status='주체 확인 필요'
                    if re.search(r'과거|예전|작년|병력|이력|앓았|진단받',before+after): status='과거력'
                    if re.search(r'어제|지난|아팠',before+token+after): status='시점 확인 필요'
                    if re.search(r'모르|것같|인지|의심',after): status='불확실'
                    if re.search(r'^(?:은|는|이|가|도|증상|통증|이전혀)*\s*(?:없|아니|않|안아프|안아파|지않)',after) or (cat=='흉통' and re.search(r'안아[프파]',token)) or (cat=='호흡곤란' and re.search(r'차지않',token+after)):
                        if cat not in {'의식 이상','편측 근력저하','비정상 호흡'}: status='부정'
                    if re.search(r'없는건아니|없지는않|마비는없|어눌하지않|비틀거리지않|두개로보이지않',s) and cat in {'편측 근력저하','언어 이상','보행장애','복시'}: status='부정'
                    out.append({'category':cat,'expression':token,'status':status})
    return list({(x['category'],x['expression'],x['status']):x for x in out}.values())


RULES={
'흉통 / 급성관상동맥증후군 감별':{'흉통','흉부압박감','상복부 불편','발한','오심','호흡곤란','심계항진'},
'급성 뇌졸중의증':{'편측 근력저하','언어 이상','안면 이상','두통','어지럼','보행장애','복시','시각 이상','편측 감각 이상','안구편위','연하장애'},
'고온 환경 질환':{'고온 노출'},
'급성 저혈당 의증':{'저혈당 단서','발한','의식 이상'},
}

# V3.2: independent clinical and situational pathways.
import html
EXTRA.setdefault('보행장애',[]).extend(['한쪽으로기울','옆으로기울','한쪽으로넘어','옆으로넘어','몸이쏠','똑바로걷지못','걷지를못','한쪽으로자꾸쏠','한쪽으로자꾸기울'])
EXTRA.setdefault('방사 가능 위치',[]).extend(['왼쪽팔까지아파','왼팔까지아파','팔까지아프','팔까지아파'])
EXTRA.setdefault('연하장애',[]).extend(['밥을흘','음식물을흘','음식을흘','침을흘','침이흘','삼키기힘','삼키지못','삼키질못','밥을자꾸흘','침을자꾸흘'])
EXTRA.setdefault('급성 발현',[]).extend(['평소와다르게','평소랑다르게','갑작스럽','갑자기'])
EXTRA.setdefault('의식 이상',[]).extend(['의식이없','반응이없','깨워도안','정신을잃'])
SITUATIONS={
 '성폭력 피해 가능성': (['성폭행','성폭력','성추행','강간','강제로만','강제로성','옷이벗겨져'], ['현재 안전한 장소에 있나요?','의식·호흡 이상이나 심한 출혈이 있나요?','가해 의심자가 아직 현장에 있나요?'], ['생명 위협 평가·처치 우선','안전 확보 및 경찰 협조 확인','사생활 보호, 불필요한 상세·유도 질문 지양','불필요한 세척·의복 훼손 지양, 환자 동의 존중','진술 그대로 기록, 경찰과 증거 보존 협조'], ['기본 평가·처치 장비','보온포 및 가림용 물품'], '2023 표준지침 pp.425–426'),
 '범죄현장 가능성': (['칼에찔','칼로찔','흉기에찔','총에맞','범죄현장','살인','폭행당','누가때렸'], ['위험 인물이 현장에 있나요?','심한 출혈이나 의식·호흡 이상이 있나요?','경찰이 출동했나요?'], ['현장 안전 확보 및 경찰 공동대응','생명 위협 평가·처치 우선','안전 확보된 중증 환자 이송을 경찰 대기로 지연하지 않음','불필요한 현장 변경 최소화, 불가피한 변경 기록'], ['기본 외상처치 장비','출혈 조절 장비'], '2023 표준지침 pp.431–432'),
 '폭력·흉기 위험': (['흉기','칼을들','칼들고','칼을휘','때리고있','위협하','폭력을휘','죽이겠','난동'], ['위험 인물이 아직 현장에 있나요?','환자와 신고자가 안전한 곳에 있나요?','경찰 공동대응이 필요한가요?'], ['위험 통제 전 진입하지 않음','경찰 공동대응 및 안전한 대기 위치 확인','현장 접근 전 위험 재평가','구급대원 단독 물리적 결박 금지'], ['개인보호장비','통신장비'], '2023 표준지침 pp.431–433'),
 '임신·분만 관련 상황': (['임산부','임신부','임신','양수가터','양수터','진통','분만','아기머리가보','애기머리가보'], ['임신 주수와 진통 간격은 어떻게 되나요?','양막 파열이나 질출혈이 있나요?','아기 머리가 보이거나 힘주고 싶은 느낌이 있나요?'], ['산모 초기 평가 및 활력징후 확인','임신 주수·분만력·진통·양막 파열·출혈 확인','분만 임박 여부 평가 및 의료지도 검토','산모와 신생아 장비 준비'], ['응급분만 세트','신생아 보온 및 환기 장비','흡인기'], '2023 표준지침 pp.281–283'),
 '신생아 관련 상황': (['신생아','아기를낳','애기를낳','아기가태어','애기가태어','갓태어난','아기가울지','애기가울지','아기가안울','애기가안울'], ['출생 시각과 임신 주수는 어떻게 되나요?','아기가 잘 울거나 정상적으로 숨을 쉬나요?','산모에게 심한 출혈이 있나요?'], ['호흡·울음·근긴장도 즉시 평가','보온 및 저체온 예방','호흡 이상 시 신생아 소생 지침 즉시 적용','산모 상태 동시 확인 및 추가 인력 검토'], ['신생아 크기 마스크·환기 장비','보온 물품','응급분만 세트'], '2023 표준지침 신생아 심정지 절'),
 '유해환경 가능성': (['가스냄새','가스가새','유독가스','일산화탄소','화학물질','연기가가득'], ['현장에 가스나 연기가 계속 있나요?','안전한 곳에 대피했나요?','다른 환자도 있나요?'], ['위험 통제 전 진입하지 않음','상황실에 위험환경 및 추가 자원 필요성 공유','적절한 보호장비 및 오염 가능성 확인'], ['현장 위험에 적합한 보호장비'], '교육용 안전 체크 초안 · 별도 SOP 검증 필요'),
 '자해·자살 위험': (['죽고싶','자살','자해','죽겠다고','약을많이먹','약을한꺼번에'], ['현재 추가 자해 위험이 있나요?','의식과 정상 호흡이 확인되나요?','위험 물품이나 복용 약물이 있나요?'], ['현장 안전 및 추가 자해 위험 확인','필요 시 경찰 협조 및 추가 자원 요청','의식·호흡·손상·중독 가능성 평가','비난 없이 의사소통'], ['기본 평가·환기 장비'], '교육용 안전 체크 초안 · 별도 SOP 검증 필요'),
 '학대 피해 가능성': (['아동학대','아이를때','아이가맞','온몸에멍','노인학대','가정폭력'], ['환자가 현재 안전한가요?','의식·호흡 이상이나 손상이 있나요?','위험 인물이 현장에 있나요?'], ['환자 안전과 응급처치 우선','객관적 관찰과 진술 기록','경찰 협조 및 관련 신고 절차 확인'], ['기본 평가·외상처치 장비'], '교육용 안전 체크 초안 · 별도 SOP 검증 필요'),
 '다수 환자 가능성': (['여러명이쓰러','여러명이다쳤','사람들이쓰러','다수사상','환자가여러명'], ['환자는 대략 몇 명인가요?','현장 위험이 계속되나요?','의식·호흡 이상 환자가 있나요?'], ['현장 안전 확보','상황실에 환자 규모 및 위험 공유','추가 자원 및 다수사상자 대응 검토'], ['분류표 및 기본 응급처치 장비'], '교육용 안전 체크 초안 · 별도 SOP 검증 필요')}
NEURO={'편측 근력저하','언어 이상','안면 이상','보행장애','복시','시각 이상','편측 감각 이상','안구편위','연하장애'}
CARD={'흉통','흉부압박감','상복부 불편','발한','오심','호흡곤란','심계항진','방사 가능 위치'}
ACS='흉통 / 급성관상동맥증후군 감별'; STROKE='급성 뇌졸중의증'; HEAT='고온 환경 질환'; HYPO='급성 저혈당 의증'
def scan(text):
    f=analyze(text); active={x['category'] for x in f if x['status'] in ('현재','불확실','시점 확인 필요')}
    s=norm(text); situations={}; urgent=[]
    for name,(patterns,*_) in SITUATIONS.items():
        hits=[p for p in patterns if p in s and ('울지' in p or not re.search(re.escape(p)+r'(?:은|는|이|가|도)?(?:없|아니|않)',s))]
        if hits: situations[name]=hits
    if active & {'비정상 호흡','의식 이상','실신·쓰러짐'}: urgent.append('의식·정상 호흡 즉시 확인. 심정지 의심 시 공식 수보·소생 절차 우선.')
    if any(p in s for p in ['아기가울지','아기가안울','애기가안울','애기가울지','아기가숨을안','신생아무호흡','신생아가울지','신생아가안울','신생아가숨을안']): urgent.append('신생아 호흡 즉시 확인 및 신생아 소생 절차 준비.')
    if '폭력·흉기 위험' in situations or '유해환경 가능성' in situations: urgent.append('현장 위험 가능성: 안전 확보 전 진입하지 않음.')
    return dict(text=text,findings=f,active=active,situations=situations,urgent=urgent)
def question_list(r):
    a=r['active']; q=[]
    for name in r['situations']: q+=SITUATIONS[name][1]
    if a & (NEURO|{'어지럼','두통'}):
        if not {'안면 이상','언어 이상','편측 근력저하'} <= a: q.append('얼굴 한쪽 처짐, 말 어눌함, 한쪽 팔다리 힘 빠짐이 있나요?')
        q+=['갑자기 중심을 못 잡거나 물체가 두 개로 보이나요? (걷게 하지 말고 관찰된 증상 확인)','마지막 정상 시간과 최초 이상 발견 시간은 언제인가요?']
    if a & CARD: q+=['가슴이나 명치가 아프거나 조이는 느낌이 있나요?','팔·턱·등으로 퍼지는 통증이나 숨참이 있나요?','언제 시작했고 갑자기 심해졌나요?']
    if a & {'고온 노출','저혈당 단서'}: q+=['더운 환경 노출, 식사 감소 또는 당뇨약 사용이 있었나요?']
    return list(dict.fromkeys(q or ['언제부터 어떤 증상이 발생했나요?','의식·정상 호흡 이상이나 심한 출혈이 있나요?','평소와 다른 변화나 악화가 있나요?']))[:3]
def conclusion(r):
    a=r['active']; n=a&NEURO; c=a&CARD
    strong_n=bool(n & {'편측 근력저하','언어 이상','안면 이상','복시','안구편위'}) or len(n)>=2 or bool((n-{'연하장애'}) and '급성 발현' in a)
    strong_c=bool(c & {'흉통','흉부압박감'}) or len(c)>=3
    if strong_n and strong_c: return None,'신경학적 이상과 흉부 증상 동시 확인 필요',['대동맥박리 등 중증 원인','급성 뇌졸중','급성관상동맥증후군']
    if strong_n: return STROKE,'급성 뇌졸중 의심',['저혈당','전정계 질환','약물·알코올 영향']
    if strong_c: return ACS,'급성관상동맥증후군 감별 필요',['대동맥박리','폐색전증','위장관 질환']
    if '고온 노출' in a and c: return None,'온열질환과 심혈관 원인 추가 감별 필요',['급성관상동맥증후군','저혈당']
    if '저혈당 단서' in a and a & {'발한','의식 이상'}: return HYPO,'저혈당 감별 필요',['뇌졸중','기타 의식변화 원인']
    return None,'추정질환 판단 근거 부족',[]
def highlight(text,r):
    # Map normalized character offsets back to original text; escape all user input.
    positions=[i for i,ch in enumerate(text) if not ch.isspace()]; s=norm(text); marked=set()
    patterns=[x['expression'] for x in r['findings'] if x['status'] in ('현재','불확실','시점 확인 필요','정정/재확인')]+[p for hits in r['situations'].values() for p in hits]
    for p in patterns:
        for m in re.finditer(re.escape(p),s):
            if m.end()<=len(positions): marked.update(range(positions[m.start()],positions[m.end()-1]+1))
    out=[]; prev=False
    for i,ch in enumerate(text):
        on=i in marked
        if on!=prev: out.append('<mark>' if on else '</mark>'); prev=on
        out.append(html.escape(ch))
    if prev: out.append('</mark>')
    return ''.join(out).replace('\n','<br>')


# V3.3: structured answers, independent safety alerts and single-page navigation.
# Clinical summaries use printed pages of the supplied 2023 standard.
for p in PROTOCOL_DATA.values(): p['source']=p['source'].split(';')[0]
PROTOCOL_DATA[ACS]['care']=['초기 평가 및 심전도 검사: 장비가 있는 경우 3유도 검사, 이송 중 감시','산소: 2023 흉통 지침의 목표 SpO₂ 94% 이상. 현행 기준 확인','NTG: 적응증·금기 확인, 자격 및 직접의료지도 기준 적용','심인성 흉통 정맥로 확보 및 심장성 폐부종 CPAP는 직접의료지도 기준 확인','ST 상승 시 이송병원 사전 연락 및 재관류 가능 병원 선정']
PROTOCOL_DATA[STROKE]['care']=['초기 평가 및 의식·호흡에 따른 기도·산소 지원','혈당 측정 및 저혈당 시 해당 지침 적용','심전도 지속 감시','병원 전 뇌졸중 선별검사 양성 시 즉시 병원 사전 연락']
# Replace unverified special-situation summaries with source-backed subsets.
updates={
 '성폭력 피해 가능성':(['생명을 위협하는 손상 평가·처치 우선','정신적 지지 및 안전한 환경 제공','죄책감을 유발하는 질문 지양, 환자 표현 그대로 기록','불필요한 세척·의복 변경 지양','경찰 협조 및 증거 보존'], 'pp.425–426'),
 '범죄현장 가능성':(['구급대원과 주변인 안전 확보','생명 위협 손상 우선 평가','경찰 신고 및 현장 출동 요청','안전이 확보된 중증 환자의 이송을 경찰 도착 때문에 지연하지 않음','처치에 필요한 경우 외 현장 보존, 변경 사항 기록'], 'pp.431–432'),
 '폭력·흉기 위험':(['위험이 통제되기 전 접근하지 않음','경찰 협조 요청 및 현장 안전 확보','안전 확보 후 환자 안정화 및 임상 평가'], 'pp.269–270, 431'),
 '임신·분만 관련 상황':(['분만 예정일·진통 간격 확인','양막 파열·질출혈·태동 확인','초산·경산 및 고위험 임신 여부 확인','태아 머리 보임 여부 및 분만 임박 평가'], 'pp.281–284'),
 '신생아 관련 상황':(['재태기간·호흡 또는 울음·근긴장도 확인','호흡 및 심박수 평가','호흡 이상 시 신생아 소생 지침 확인: 환기 우선','안정된 신생아 보온'], 'pp.297–298'),
 '유해환경 가능성':(['현장 안전 확보 전 접근하지 않음','중독 물질·노출 경로·시간 확인','현장 특이 냄새 등 정보 확인','안전 확보 후 심폐기능 평가'], 'pp.389–390, 431'),
 '자해·자살 위험':(['현장 안전 확보 및 필요 시 경찰 협조','안전 확보 후 환자 안정화','활력징후 및 혈당 확인','동반 손상·중독 평가'], 'pp.269–270'),
 '학대 피해 가능성':(['환자 초기 평가 및 처치','학대 관련 관찰 및 진술 기록','기록 때문에 이송 지연 금지','학대 의심자를 공개적으로 비난하지 않음','아동학대 신고 의무 및 노인학대 의료지도 기준 확인'], 'pp.415–416, 423'),
 '다수 환자 가능성':(['대원과 환자의 안전 확보','사상자 현황 파악 및 보고','추가 자원 필요성 확인','중증도 분류 및 임시의료소 필요성 검토'], 'pp.404–405')}
for name,(items,src) in updates.items():
 old=SITUATIONS[name]; SITUATIONS[name]=(old[0],old[1],items,old[3],'2023 표준지침 '+src)

def structured_questions(r):
 a=r['active']; q=[]
 def add(id,label,cat=None):
  if id not in [x[0] for x in q]: q.append((id,label,cat))
 for name in r['situations']:
  if name in ('폭력·흉기 위험','범죄현장 가능성','성폭력 피해 가능성','학대 피해 가능성','자해·자살 위험'): add('danger','현재 현장에 위험 인물이 있나요?')
  if name=='임신·분만 관련 상황': add('labor','규칙적인 진통이 있나요?'); add('head','아기 머리가 보이나요?'); add('bleed','질출혈이 있나요?')
  if name=='신생아 관련 상황': add('newbreath','아기가 정상적으로 숨을 쉬나요?'); add('newtone','아기가 팔다리를 움직이나요?')
  if name=='유해환경 가능성': add('gas','가스나 연기가 계속 발생하나요?')
  if name=='다수 환자 가능성': add('multi','환자가 6명 이상인가요?')
 if a & (NEURO|{'어지럼','두통'}):
  if a & {'보행장애','복시','어지럼'}: add('balance','갑자기 중심을 못 잡거나 물체가 두 개로 보이나요?','보행장애')
  add('face','얼굴 한쪽이 처지나요?','안면 이상'); add('speech','평소보다 말이 어눌한가요?','언어 이상'); add('arm','한쪽 팔이나 다리에 힘이 빠지나요?','편측 근력저하')
 if a & CARD:
  add('chest','가슴이 아프거나 조이는 느낌이 있나요?','흉부압박감'); add('radiation','통증이 팔·턱·등으로 퍼지나요?','방사 가능 위치'); add('dyspnea','숨이 차나요?','호흡곤란')
 if any(n in r['situations'] for n in ('성폭력 피해 가능성','범죄현장 가능성','폭력·흉기 위험','학대 피해 가능성','자해·자살 위험')): add('injury','심한 출혈이나 손상이 있나요?'); add('breath','정상적으로 숨을 쉬나요?')
 if not q: add('conscious','환자가 반응하나요?'); add('breath','정상적으로 숨을 쉬나요?'); add('acute','갑자기 발생했나요?','급성 발현')
 return q[:3]

def integrate(initial,questions,answers,extra):
 r=scan(initial+'\n'+extra); conflicts=[]; summary=[]
 for id,label,cat in questions:
  ans=answers.get(id)
  if not ans: continue
  summary.append((label,ans))
  if cat and ans in ('예','아니오'):
   statuses={x['status'] for x in r['findings'] if x['category']==cat}
   if (ans=='아니오' and cat in r['active']) or (ans=='예' and '부정' in statuses): conflicts.append(label); continue
   if ans=='예': r['active'].add(cat)
  if id in ('breath','newbreath','conscious') and ans=='아니오': r['urgent'].append('반응 또는 정상 호흡 이상: 공식 긴급 대응 절차 우선 확인')
  if id in ('danger','gas') and ans=='예': r['urgent'].append('현장 위험 확인: 안전 확보 전 접근하지 않음')
 r.update(added=extra,answers=summary,conflicts=conflicts,result=conclusion(r),original=initial)
 if conflicts: r['result']=(None,'상충 정보 재확인 필요',[])
 return r

# V3.6: read-only field guidance; optional calculators; live widget updates.
EXTRA['연하장애'].extend(['밥을흘려','밥을흘리','침을흘려','침을흘리'])
FIELD={
 ACS: (['흉통 시작·지속 시간, 방사통 및 유발·완화 요인','최근 PDE5 억제제 복용 여부 및 폐부종 소견'],['12유도 심전도 (자격·지침에 따라), 지속 심전도 감시','ST 상승 확인 시 재관류 가능 병원 선정 및 사전 연락'],['NTG: SBP ≤90, HR <50, 심부전 없는 HR >100, 우심실경색 의심 시 금기','PDE5 억제제: 실데나필·바데나필 24시간, 타다라필 48시간 이내 금기','NTG 투여 후 SBP 20 mmHg 이상 감소 시 추가 투여 금지. 과민반응·녹내장·두부외상·뇌출혈·중증 빈혈도 금기 (2023 지침). 의료지도 및 자격 기준 확인'],['12유도 심전도 장비','약물·정맥로 세트 (자격·의료지도 확인)'],'가이드북 p.29 / 표준지침 pp.225–228'),
 STROKE: (['최종 정상 시간(LNT)과 최초 이상 발견 시간(FAT)','CPSS / CSTAT 및 혈당 확인'],['저혈당 확인 시 해당 지침 적용','뇌졸중 선별검사 양성 시 적절한 병원 선정 및 사전 연락'],['의식저하 시 경구투여 금지','평가나 불필요한 정맥로 확보로 이송 지연 금지','임의 혈압 강하 금지'],['혈당측정기','흡인기'],'가이드북 pp.20,25 / 표준지침 pp.249–253'),
 HEAT: (['고온 노출 시간, 체온 및 의식 변화'],['시원한 장소 이동, 의복 제거 및 냉각','의식 변화 시 열사병 고려, 이송 중 냉각 지속'],['의식저하 시 경구 수분 금지','발한이 있어도 열사병을 배제하지 않음 (안전 보완)'],['체온계','냉각용 물품'],'가이드북 pp.34–35 / 표준지침 pp.383–386'),
 HYPO: (['혈당 및 마지막 식사·당뇨약 사용 확인'],['증상 동반 성인 혈당 <70 / 소아 <60 mg/dL: 저혈당 지침 적용','포도당 투여 후 혈당·의식 재평가'],['의식저하 또는 안전한 삼킴 불가 시 경구투여 금지','회복되지 않으면 뇌졸중 등 다른 원인 감별'],['혈당측정기','포도당 및 정맥로 세트 (자격·의료지도 확인)'],'가이드북 pp.27–28 / 표준지침 pp.259–260')}
SPECIAL={
 '임신·분만 관련 상황':(['임신 주수·진통 간격·양막 파열·질출혈·태아 머리 보임 확인','양막 파열 의심 시 보행 금지, 좌측위 이송 고려','현장 내진 금지. 분만 임박 시 의료지도 및 분만 준비','태반을 강제로 당기지 않음. 산후 출혈 및 자궁저부 상태 확인'],['응급분만 세트','신생아 보온·환기 장비'],'가이드북 pp.37–46 / 표준지침 pp.281–285'),
 '신생아 관련 상황':(['출생 시각, 만삭 여부, 호흡·울음·근긴장도 확인','무호흡·헐떡호흡 또는 HR <100: 양압환기 지침 적용','효과적인 양압환기 30초 후에도 HR <60: 신생아 소생 지침에 따른 가슴압박','보온 유지. 아프가 점수 때문에 소생술 지연 금지'],['신생아 마스크·환기 장비','마른 수건·보온포'],'가이드북 pp.44–46 / 표준지침 pp.284–285,297–298'),
 '성폭력 피해 가능성':(['생명 위협 손상 처치 우선, 사생활 보호','상세 피해 질문·죄책감 유발 질문 금지, 진술 그대로 기록','불필요한 세척·의복 변경 지양, 환자 동의 존중','경찰 협조 및 증거 보존, 적절한 피해자 전담의료기관 고려'],['가림·보온 물품'],'표준지침 pp.425–426'),
 '범죄현장 가능성':(['현장 안전 확보 및 경찰 공동대응','안전 확보된 중증 환자 이송을 경찰 도착 때문에 지연하지 않음','처치 외 현장 변경 최소화, 불가피한 변경 기록'],['출혈 조절 장비'],'표준지침 pp.431–432'),
 '다수 환자 가능성':(['사상자 규모 및 위험 보고, 추가 자원 요청','현장 지휘체계에 따라 중증도 분류'],['중증도 분류표'],'가이드북 p.22 / 표준지침 pp.404–405')}

def apgar_total(values):
 return sum(values) if len(values)==5 and all(v in (0,1,2) for v in values) else None

# V3.6: deterministic Korean context and safety layer; no external model or network.
# Pattern stems are independently composed from clinical concepts, not exact scenario lookup.
import unicodedata
from functools import lru_cache
ARREST='심정지 의심'; ACSD='신고자 심혈관질환 의심'; STROKED='신고자 뇌혈관질환 의심'
DEATH='사망 추정'; APNEA='무호흡'; UNCERTAIN_B='호흡 확인 불가'; UNCERTAIN_C='반응 확인 불가'
EMERGENCY={ARREST,DEATH,APNEA,'비정상 호흡','의식 이상','실신·쓰러짐',UNCERTAIN_B,UNCERTAIN_C,'경련'}
PATTERNS={
 ACSD:r'심근경색(?:증)?|심근경색증|협심증|급성관상동맥증후군|(?:심장|심근)(?:에)?문제(?:가)?(?:생|있)|심장발작|허혈성심장질환|심근경색증상',
 STROKED:r'뇌졸[중증]|중풍|뇌경색|뇌출혈|뇌혈관질환|(?:풍이|풍이온|풍맞)|뇌혈관(?:이)?(?:막|터)|뇌경색증',
 ARREST:r'심(?:장)?정지|심장마비|심장이(?:멈|안뛰|뛰지않)|맥(?:박)?(?:이)?(?:안잡|없|뛰지않)|심장이뛰는지모르',
 DEATH:r'죽어(?:있|버렸)|죽(?:었|은|으신)|돌아가(?:신|셨|신것|신듯)|숨(?:진|졌)|사망(?:한|했|하신|인|같)|시신(?:이|을|발견)|사체(?:가|를|발견)',
 APNEA:r'숨(?:을|이)?(?:전혀|하나도|아예|정말|도통)?(?:안쉬|쉬지않|쉬지를않|안나오|안느껴|없|끊어|멈춰|멎)|호흡(?:이|을)?(?:전혀|완전히)?(?:없|안되|멈|끊|하지않)|무호흡|가슴(?:이)?(?:전혀|아예)?(?:움직이지않|오르내리지않)|숨통이끊|숨(?:이|을)?안느껴|숨(?:이)?끊어(?:진|져)|숨(?:이)?멎은',
 '비정상 호흡':r'헐떡|헉(?:헉|하고숨)|입(?:만|을)(?:뻐끔|벙긋|벌렸다)|코(?:를)?고는소리(?:만)?|코골(?:이)?소리(?:만)?|숨(?:을|이)?(?:몰아쉬|몇초에한번|간헐적|불규칙|이상하게|끊겼다가)|이상한숨소리|가쁜숨만|숨(?:이)?(?:가끔|간간이)나|숨넘어가는소리',
 '의식 이상':r'(?:아무)?반응(?:이)?(?:전혀)?없|의식(?:이|을)?(?:없|잃|소실|저하)|정신(?:을|이)?(?:잃|못차|없)|(?:깨워|불러|흔들어|깨워봐|흔들어봐)도?.{0,9}(?:대답(?:이|을)?(?:없|안)|반응(?:이)?없|안일어|못일어|눈(?:을)?안떠|정신을못차)|(?:대답|응답)(?:이|을)?(?:전혀)?(?:없|안해|안하)|눈(?:을)?(?:안뜨|안떠)|꼼짝(?:도)?안(?:해|하|움직)|의식불명|몸(?:이)?축늘어|축늘어져',
 '실신·쓰러짐':r'쓰러(?:졌|져|지|진)|쓰러짐|실신|픽(?:하고)?넘어|기절|졸도',
 UNCERTAIN_B:r'(?:숨(?:을)?쉬는지|호흡(?:이)?(?:있는지|하는지)|숨이붙어있는지).{0,8}(?:모르|알수없|확인못|안보)|숨을쉬는건지',
 UNCERTAIN_C:r'(?:의식(?:이)?있는지|반응(?:이)?있는지|깨어있는지).{0,8}(?:모르|알수없|확인못)',
 '안면 이상':r'(?:얼굴|안면|입꼬리|입모양)(?:이|가|은|는)?(?:갑자기|좀|약간|평소보다)?비대칭|안면비대칭|한쪽입에서.{0,9}(?:물|침)(?:이)?(?:자꾸|계속)?(?:새|흘)|(?:입꼬리|입|얼굴)(?:이|가|은)?(?:한쪽|반쪽|한쪽으로|반쪽이|오른쪽으로|왼쪽으로|좌측으로|우측으로)?(?:만)?(?:처지|처져|쳐지|쳐져|돌아|비뚤|삐뚤|떨어|올라가|기울)|(?:한쪽|반쪽)(?:얼굴|입꼬리|입)(?:이|만)?(?:처|돌|비뚤|올라)|입한쪽만올라|얼굴(?:반쪽|한쪽)이.{0,5}처|안면마비|얼굴마비|입모양이한쪽으로돌아',
 '연하장애':r'(?:밥|밥알|침|음식물?|반찬|물)(?:을|이|도)?(?:자꾸|계속|못삼키고|평소와다르게|갑자기)?(?:흘[리려]|흘|새|입밖으로)|(?:입(?:가|한쪽|밖)?)(?:에서|로|으로)?(?:물|침|밥|음식)?(?:이|가)?(?:자꾸|계속)?(?:새|흘러|나와)|(?:밥|음식|반찬|물).{0,8}입(?:가|한쪽|밖).{0,8}(?:떨어|새|나오|나와|흘)|삼키(?:지|질)?(?:를)?못|삼키기(?:가)?힘|연하장애|사레(?:가)?(?:계속|자꾸)',
 '언어 이상':r'(?:말|발음)(?:이|도|을)?(?:갑자기|좀|잘|평소보다|평소와달리)?(?:어눌|꼬|뭉개|이상|안나|못하|못해|못알아|안통)|(?:말|단어)(?:이|가)?(?:엉뚱|안나)|(?:말|소리).{0,9}(?:못알아듣|못알아들)|(?:혀)(?:가)?(?:굳|꼬|말려)|실어증|구음장애|발음장애|말을(?:못하|못해)|말이잘안나|무슨소린지못알아듣|무슨말인지못알아듣',
 '편측 근력저하':r'(?:한쪽|왼쪽|오른쪽|좌측|우측|왼|오른)(?:몸|팔다리|팔|다리|손)(?:에|이|가|으로|만|으로만|에만|을)?(?:힘(?:이)?(?:없|안들|빠)|(?:잘)?못(?:들|잡|움직)|안(?:올라|움직)|말을안듣|끌|마비)|(?:한쪽|왼쪽|오른쪽|왼|오른)(?:팔|다리|손).{0,9}(?:못잡|못들|힘이없|힘이빠|말을안듣|끌고)|한손에서.{0,5}떨어뜨|(?:컵|숟가락|젓가락).{0,9}(?:한손|한쪽손).{0,8}(?:떨어뜨|못잡)|편마비|반신마비',
 '보행장애':r'(?:한쪽|옆|왼쪽|오른쪽)으로(?:자꾸|계속)?(?:기울|기우|쏠|넘어|쓰러)|(?:몸|몸통)이(?:자꾸|계속)?(?:기울|쏠)|비틀거|휘청거|중심(?:을)?(?:못잡|잃)|균형(?:을)?(?:못잡|잃)|(?:똑바로|제대로)(?:잘)?걷(?:지|질)?(?:를)?못|걷지를못|(?:술(?:을)?먹은|취한|술취한)사람(?:처럼|마냥)|보행(?:장애|실조)|걸음을못',
 '복시':r'(?:물건|물체|사물|사람|눈앞).{0,8}(?:두개|둘|겹쳐)(?:로)?보|두개로보|겹쳐보|복시',
 '시각 이상':r'(?:시야|눈앞|눈)(?:이|가)?(?:한쪽|반쪽)?(?:이|가)?(?:안보|가려|캄캄|보이지않)|한쪽눈(?:이)?(?:안보|보이지않)|시야장애|눈앞(?:에)?한쪽(?:이)?안보',
 '흉부압박감':r'(?:가슴|흉부|명치(?:위)?)(?:이|가|을|에|은|한복판이|중앙이|위에)?(?:너무|꽉|꾹|답답하게|심하게|무거운)?(?:조[이여]|쪼[이여]|눌[리러]|막[힌혀]|답답|뻐근|뭉치|쥐어짜|움켜쥐|짓누르|타는|쓰리|돌을얹|돌을올|돌이올|돌로누르|무거운돌)|(?:가슴|흉부)(?:을)?움켜쥔|흉부압박',
 '방사 가능 위치':r'(?:왼쪽|오른쪽|왼|오른)?(?:팔|어깨|턱|등)(?:까지|으로|도|이|가)(?:통증|아프|아파|뻐근|저리|불편|퍼지|쑤시)',
 '상복부 불편':r'명치(?:쪽|부위)?(?:가|이|는)?(?:불편|아프|아파|답답|쓰리|막|눌)',
 '오심':r'미식|메스껍|메스꺼|울렁|메슥|토할것같|토할거같|구역|속이니글|체한(?:것|줄)',
 '발한':r'식은땀|진땀|땀(?:이|을)?(?:많이|계속|비오듯|줄줄)?(?:나|흘)|온몸에땀',
 '창백':r'얼굴(?:이|가)?(?:하얘|하얗|창백)|창백',
 '호흡곤란':r'(?:숨|호흡)(?:이|을|은|는)?(?:너무|많이|갑자기|좀|계속|심하게)?(?:가쁘|가빠|가쁨)|숨(?:이|을)?(?:너무|제대로|잘|도저히|전혀)?(?:차|찬|막|못쉬|못쉬겠|못쉬겄|쉬기힘|쉬기가힘|안쉬어져|안쉬어진)|숨쉬기힘|숨길(?:이)?(?:꽉)?막|호흡곤란|호흡(?:이)?(?:힘|어렵|곤란)|숨이(?:턱)?막',
 '경련':r'경련|발작|온몸(?:이)?(?:떨|뻣뻣)|몸(?:이|을)?(?:갑자기)?(?:떨다가|떨고|떨며)|입에거품|눈(?:이)?돌아갔',
 '급성 발현':r'갑자기|갑작스럽|방금|느닷없이|별안간|평소(?:와|랑)다르|평소(?:와|랑)달리|지금막',
 '증상 소실':r'지금(?:은)?(?:괜찮|멀쩡|정상|회복)|증상(?:이)?(?:사라|없어졌)|말이(?:다시)?정상',
}
SPECIAL_PATTERNS={
 '임신·분만 관련 상황':r'임산부|임신부|임신(?:중|막달|했|인|주|개월|말기|초기|부)|양수(?:가)?터|양막파열|진통(?:이|간격|중|을)|(?:아기|애기|태아)(?:가)?곧나올|(?:아기|애기|태아)머리(?:가)?보|출산(?:하고|후|했|한)|분만(?:중|후|임박|했|한|예정)|산모',
 '신생아 관련 상황':r'신생아|갓태어난|방금태어난|(?:아기|애기|아이|애)(?:를|가)?(?:낳|태어)|탯줄(?:이)?(?:아직|연결)|(?:아기|애기)(?:가)?(?:안울|울지|숨을안|숨을못)',
 '폭력·흉기 위험':r'흉기|칼(?:을)?(?:들|휘두|든)|총(?:을)?(?:들|겨누)|(?:계속|아직)?때리고있|위협|해치겠|죽이겠|난동|싸움(?:이)?(?:아직)?안끝|때린사람(?:이)?(?:아직)?옆',
 '범죄현장 가능성':r'칼(?:에|로)찔|흉기(?:에|로)찔|총에맞|범죄현장|살인|폭행(?:을)?당|누(?:가|군가)때리|맞고쓰러|때리고도망|피(?:를)?흘리고쓰러',
 '성폭력 피해 가능성':r'성폭행|성폭력|성추행|강간|강제로(?:몸을)?만|강제로성|옷이벗겨져',
 '유해환경 가능성':r'가스(?:냄새|가새|누출)|유독가스|일산화탄소|화학물질|연기(?:가)?가득|밀폐(?:된)?(?:공간|곳|장소).{0,12}쓰러|여러명(?:이)?동시에.{0,8}(?:머리|어지럽)',
 '다수 환자 가능성':r'여러명(?:이)?(?:쓰러|다쳤|다치|있어)|사람들(?:이)?(?:여러명)?쓰러|다수(?:사상|환자)|환자가여러명|다친사람(?:이)?많|(?:두|세|네|다섯|[2-9])명(?:이|도)?(?:쓰러|다쳤|다치)',
 '자해·자살 위험':r'죽고싶|자살|자해|죽겠다고|약(?:을)?(?:많이|한꺼번에|한통|한움큼)먹|극단적선택',
 '학대 피해 가능성':r'아동학대|노인학대|가정폭력|아이(?:를|가)?(?:때|맞)|보호자(?:가)?때렸|노인(?:이)?.{0,10}맞았|온몸에멍',
}
# V4.0.3: common call language; these are risk cues, not diagnoses.
BIRTH='임신·분만 관련 상황'; VIOLENCE='폭력·흉기 위험'
PAIN='통증 · 부위 및 양상 확인 필요'
BIRTH_CUE=r'(?:아기|애기|아가|태아|애|아이)(?:가|이|는|도)?(?:지금|이제|금방|당장|곧|막|벌써|자꾸|정말|진짜)?(?:나올|나오려|나오려고|나오려는|나오고있|나온다고|나오겠|나오려는지|나온다|나와요|나왔|나오는데|태어날|태어나려|태어나겠)|(?:아기|애기|아가|애|아이)(?:를|을)?(?:곧|이제|금방|지금)?낳(?:을|으려|겠)|(?:출산|분만)(?:할|하겠|하려|해야할|할것|할거)|(?:아기|애기|태아|애)(?:의)?머리(?:가|도)?(?:보여|보이|나왔|나오)|(?:밑으로|아래로)(?:아기|애기)(?:가)?(?:내려|나오)'
THREAT_CUE=r'(?:쫓아|쫒아|쫓아오|쫒아오|따라)(?:와|오|다니|붙|오는|온)|(?:죽이|해치)(?:려고|려|겠|러|려는|려해|려한)|(?:죽인다|죽인대|죽인다고|죽일거|죽일것)|(?:때리|패|두들겨패)(?:려|려고|고있|는중|는거|는것|는다고|네요|더라고|더니|요|어|았|었)|때려(?:요|대|달라|서|죽|댄|대요|댔|$)|(?:계속|자꾸|막|지금)맞고있|(?:공격|협박|폭행|위협)(?:해|하|당|받)|(?:목|목을)(?:조르|졸라|졸라매|조르고)|(?:살려달|살려줘).{0,12}(?:따라|쫓|쫒|죽이|때리)'
SPECIAL_PATTERNS[BIRTH]+='|'+BIRTH_CUE
SPECIAL_PATTERNS['신생아 관련 상황']+=r'|(?:아기|애기|아가|태아|애|아이)(?:가|이)?(?:방금|막|벌써)?(?:나왔|나와버렸|나와있)'
SPECIAL_PATTERNS[VIOLENCE]+='|'+THREAT_CUE
# Recognize bare pain without assuming cardiac, neurological or other disease.
PATTERNS[PAIN]=r'아파|아프|아픈|아팠|통증|쑤셔|쑤시|찌릿|너무아퍼|아퍼|아프당께|아프다카|아프다꼬|아프다고|아프대'
PATTERNS['두통']=r'(?:머리|두부)(?:가|이|도|는|쪽이)?(?:갑자기|너무|심하게|계속|많이)?(?:아파|아프|아퍼|깨질|터질|쑤시)|두통'

# The old dictionary remains available, but legacy context flags and new scoped evidence are reconciled.
@lru_cache(maxsize=1)
def _compiled(): return {k:re.compile(v) for k,v in PATTERNS.items()}, {k:re.compile(v) for k,v in SPECIAL_PATTERNS.items()}
def norm(s): return re.sub(r'\s+','',unicodedata.normalize('NFKC',s).lower())
HISTORY=r'작년|재작년|예전|과거|오래전|옛날|\d+(?:년|개월|달)전|몇(?:년|달|개월)전|병력|기왕력|가족력|이력|기존|평소(?:에도|부터)|원래'
NEG=r'^(?:은|는|이|가|을|를|도|증상|통증|상태|인|것|건|게|걸|거|라고|이라는|이란|있다는|있는|적은|적이|사람은|사람이|전혀|그런|거는|아픈|아프|한|하|지고|진|졌던|있던|일|고){0,7}(?:아니|아냐|없|않|안(?:해|했|나|왔|보|아프)|틀렸)'
def _status(cat,s,a,b,token):
 before=s[max(0,a-25):a]; after=s[b:b+25]
 if cat in (PAIN,VIOLENCE,BIRTH):
  # Explicit nearby negation, not absence inferred from an incomplete statement.
  if re.search(r'(?:전혀|아예|하나도)?안$',before) or re.search(r'^(?:는|은|이|가|것|건|게|거|다고|라는|인|려고|는것|는거|는건|온|올|와|온다는|오는|한다는|한다|해요|해|요|라고){0,6}(?:아니|아냐|않|없|안해|안했)',after): return '부정'
 if cat==VIOLENCE and re.search(r'심폐소생술|등을두드|가슴압박|안마|마사지|장난감|술래잡기|강아지|반려견|운동장|축구|공을때리|게임',s) and not re.search(r'죽이|해치|흉기|협박|위협|폭행',s): return '비임상 언급'
 if cat==PAIN and re.search(r'^(?:데|곳|부위)(?:가|는|은|이|도)?없',after): return '부정'
 if cat==PAIN and re.search(r'^(?:진통제|약|완화제|조절제)',after): return '비임상 언급'

 # Nonliteral/educational contexts are not patient evidence. Keep explicit current symptoms in a separate clause.
 if re.search(r'게임|캐릭터|드라마|영화|소설|퀴즈|교육용|시험문제',s) or re.search(r'어떤병인지궁금|뜻이뭐|무슨병인지궁금|뜻을알|설명해|공부하',after): return '비임상 언급'
 if cat==DEATH and re.search(r'죽(?:을|겠|도록|고싶|이겠)',token): return '비임상 언급'
 if re.search(HISTORY,before+after) and not re.search(r'갑자기|다시|오늘|방금|지금|재발',before): return '과거력/기존'
 if re.search(r'^(?:은|는|이|가|도)?\d+(?:년|개월|달)전|^(?:은|는|이|가|도)?(?:병력|과거력|이력)|^(?:으로)?(?:진단받은적|앓은적)',after): return '과거력/기존'
 if re.search(r'^(?:는|은|이|가|도|것|건|게|거|줄|라고){0,5}(?:줄알았|인줄알았|것으로알았)',after): return '정정/재확인'
 if re.search(r'^(?:하지않|하지는않|지않|간게아니|간건아니|간것이아니|진게아니|진건아니|았던게아니|한게아니|한건아니)',after): return '부정'
 if re.search(NEG,after) and not re.search(r'^(?:는|은|이|가|도|것|건|게)?없(?:는건아니|지는않)',after): return '부정'
 if re.search(r'(?:아니라|아니고|없고|없지만)$',before): pass
 if cat in (ACSD,STROKED,ARREST,DEATH,UNCERTAIN_B,UNCERTAIN_C) or re.search(r'것같|거같|것인지|인지모르|아닌가|나봐|의심',after): return '불확실'
 return '현재'
ACTIVE_ST={'현재','불확실','시점 확인 필요','정정/재확인'}
def _clauses(text):
 return [norm(x) for x in re.split(r'[,.!?;\n]|(?:는데|지만|이고|라고했는데|고지금은?|고오늘은?|고이번에는|(?<=었)고|(?<=았)고)',text) if x.strip()]
def analyze_v36(text):
 p,_=_compiled(); out=[]; clauses=_clauses(text)
 # Existing expression data are used in addition to pattern families. Suppress older flags where a scoped match exists.
 for s in clauses:
  seen=set()
  for cat,rx in p.items():
   for m in rx.finditer(s):
    token=m.group(); status=_status(cat,s,*m.span(),token)
    if cat=='언어 이상' and re.search(r'숨.{0,9}차서말|숨.{0,9}차말',s): continue
    # '숨 안 쉬어져요' describes difficulty, not necessarily apnea.
    if cat==APNEA and re.search(r'안쉬$',token) and re.match(r'어?져|어?진',s[m.end():]): continue
    out.append(dict(category=cat,expression=token,status=status)); seen.add(cat)
  for f in analyze(s):
   cat=f['category']; token=f['expression']
   if cat=='비정상 호흡' and APNEA in seen: continue
   if cat in seen or cat in {'심혈관 병력 단서','위험인자 단서','활동·자세 단서','부정·불확실 단서'}: continue
   a=s.find(token)
   if a<0: continue
   status=_status(cat,s,a,a+len(token),token)
   if f['status'] in ('부정','과거력','주체 확인 필요') and status=='현재': status=f['status']
   if cat=='언어 이상' and re.search(r'숨.{0,9}차서말|숨.{0,9}차말',s): continue
   if cat=='비정상 호흡' and '숨이안쉬어져' in s: continue
   out.append(dict(category=cat,expression=token,status=status))
 return list({(x['category'],x['expression'],x['status']):x for x in out}.values())

def scan(text):
 f=analyze_v36(text); active={x['category'] for x in f if x['status'] in ACTIVE_ST}; situations={}; urgent=[]; _,sp=_compiled()
 for s in _clauses(text):
  for name,rx in sp.items():
   for m in rx.finditer(s):
    if _status(name,s,*m.span(),m.group()) in ACTIVE_ST:
     # '진통제' and '임신 아님' are not pregnancy indicators.
     if name=='임신·분만 관련 상황' and m.group().startswith('진통') and s[m.end():].startswith('제'): continue
     if name=='신생아 관련 상황' and m.group().endswith(('낳','태어')) and re.match(r'(?:을|으려|겠|나려|날|날거|날것)',s[m.end():]): continue
     if name=='폭력·흉기 위험' and re.search(r'칼(?:을)?들고있는사람(?:은|이)?없',s): continue
     situations.setdefault(name,[]).append(m.group())
  for name,(patterns,*_) in SITUATIONS.items():
   for token in patterns:
    a=s.find(token)
    if a<0 or _status(name,s,a,a+len(token),token) not in ACTIVE_ST: continue
    if name=='임신·분만 관련 상황' and token=='진통' and s[a+len(token):].startswith('제'): continue
    if name=='신생아 관련 상황' and token.endswith(('낳','태어')) and re.match(r'(?:을|으려|겠|나려|날|날거|날것)',s[a+len(token):]): continue
    if name=='폭력·흉기 위험' and re.search(r'칼(?:을)?들고있는사람(?:은|이)?없',s): continue
    situations.setdefault(name,[]).append(token)
 # Explicitly corrected respiration does not establish safety; still prompt reassessment.
 if '폭력·흉기 위험' in situations or '유해환경 가능성' in situations: urgent.append('현장 안전 위험: 안전 확보 전 접근하지 않음. 경찰·구조 등 필요한 공동대응 확인.')
 if '신생아 관련 상황' in situations and (re.search(r'(?:아기|애기|아이|신생아).{0,10}(?:울지|안울|숨을못|숨을안|축늘어|무호흡|반응없)',norm(text)) or ('산모' not in norm(text) and active&{APNEA,'비정상 호흡',UNCERTAIN_B})): urgent.append('신생아 호흡·심박수 즉시 확인. 무호흡·헐떡호흡 시 신생아 소생 절차 우선.')
 if active & {DEATH,ARREST,APNEA,'비정상 호흡',UNCERTAIN_B} and not any('신생아 호흡·심박수' in x for x in urgent): urgent.append('심정지 가능성: 반응과 정상 호흡을 즉시 확인. 무반응이고 정상 호흡이 없으면 공식 심폐소생술 안내 절차 우선. 사망 단정 금지.')
 elif active & {'의식 이상','실신·쓰러짐',UNCERTAIN_C,'경련'}: urgent.append('반응·정상 호흡 즉시 확인. 심정지 가능성을 배제하지 말고 공식 수보 절차 우선.')
 if '호흡곤란' in active: urgent.append('호흡 상태 즉시 확인. 정상 호흡 여부와 심한 호흡곤란을 구분.')
 if BIRTH in situations and (re.search(r'피가많|출혈(?:이)?(?:많|심)|피가계속|머리가보',norm(text)) or any(re.search(BIRTH_CUE,x) and not x.endswith('나왔') for x in situations[BIRTH])): urgent.append('산과적 응급 위험: 분만 임박 또는 심한 출혈 여부 즉시 확인.')
 return dict(text=text,findings=f,active=active,situations={k:list(dict.fromkeys(v)) for k,v in situations.items()},urgent=urgent)

def structured_questions(r):
 a=r['active']; s=r['situations']; q=[]
 def add(id,label,cat=None):
  if id not in {x[0] for x in q}: q.append((id,label,cat))
 if '폭력·흉기 위험' in s or '유해환경 가능성' in s: add('danger','현재 위험이 계속되고 있나요?')
 if '신생아 관련 상황' in s and not ('산모' in norm(r['text']) and a&EMERGENCY and not any('신생아 호흡·심박수' in x for x in r['urgent'])): add('newbreath','아기가 정상적으로 숨을 쉬나요?'); add('newtone','아기가 팔다리를 움직이나요?')
 if a&EMERGENCY or '호흡곤란' in a:
  add('conscious','환자가 부르면 반응하나요?'); add('breath','환자가 정상적으로 숨을 쉬나요?')
 if a & (NEURO|{STROKED,'두통','어지럼'}):
  if '보행장애' in a or '복시' in a: add('acute','이 증상이 갑자기 시작됐나요?','급성 발현')
  for id,label,cat in [('face','웃을 때 얼굴 한쪽이 처지나요?','안면 이상'),('speech','평소보다 말이 어눌한가요?','언어 이상'),('arm','한쪽 팔에 힘이 빠지나요?','편측 근력저하'),('vision','물체가 두 개로 보이나요?','복시')]:
   if cat not in a: add(id,label,cat)
 if a & (CARD|{ACSD,'창백'}):
  if not a & {'흉통','흉부압박감'}: add('chest','가슴이나 명치에 통증 또는 압박감이 있나요?','흉부압박감')
  if '방사 가능 위치' not in a: add('radiation','통증이 팔·턱·등으로 퍼지나요?','방사 가능 위치')
  if '호흡곤란' not in a: add('dyspnea','숨이 차나요?','호흡곤란')
 if '임신·분만 관련 상황' in s:
  add('head','아기 머리가 보이나요?'); add('bleed','질출혈이 있나요?'); add('labor','규칙적인 진통이 있나요?')
 if any(n in s for n in ('성폭력 피해 가능성','범죄현장 가능성','학대 피해 가능성','자해·자살 위험')): add('danger','현재 위험이 계속되고 있나요?'); add('injury','심한 출혈이 있나요?'); add('conscious','환자가 부르면 반응하나요?')
 if VIOLENCE in s: add('injury','심한 출혈이 있나요?'); add('safe','신고자와 환자가 안전한 곳에 있나요?')
 if '다수 환자 가능성' in s: add('multi','환자가 여러 명인가요?')
 if '저혈당 단서' in a: add('diabetes','당뇨약이나 인슐린을 사용하나요?','저혈당 단서')
 if '고온 노출' in a: add('heat','더운 환경에 장시간 노출됐나요?','고온 노출')
 if PAIN in a and not q:
  add('pain_location','어디가 아픈지 확인할 수 있나요? (부위는 추가 답변에 입력)'); add('pain_acute','통증이 갑자기 시작됐나요?','급성 발현'); add('pain_severe','통증이 매우 심한가요?')
 if not q: add('conscious','환자가 부르면 반응하나요?'); add('breath','환자가 정상적으로 숨을 쉬나요?'); add('acute','증상이 갑자기 발생했나요?','급성 발현')
 return q[:3]

def conclusion(r):
 a=r['active']; n=a&NEURO; c=a&CARD
 answers=r.get('answer_map',{})
 if '신생아 관련 상황' in r['situations'] and (answers.get('newbreath')=='아니오' or any('신생아 호흡·심박수' in x for x in r['urgent'])): return None,'신생아 호흡 이상 — 신생아 소생 지침 우선 확인',[]
 if answers.get('conscious')=='아니오' and answers.get('breath')=='아니오': return ARREST,'심정지 강력 의심 — 공식 소생 절차 우선',[]
 if a&{ARREST,DEATH,APNEA,'비정상 호흡',UNCERTAIN_B}:
  if answers.get('conscious')=='예' and answers.get('breath')=='예': return None,'현재 정상 반응·호흡 답변과 신고 위험정보가 상충 — 즉시 재확인',[]
  return ARREST,'심정지 가능성 — 반응·정상 호흡 즉시 재확인',[]
 strong_n=bool(n & {'편측 근력저하','언어 이상','안면 이상','복시','안구편위'}) or len(n)>=2 or bool((n-{'연하장애'}) and '급성 발현' in a)
 strong_c=bool(c & {'흉통','흉부압박감'}) or len(c)>=3
 if strong_n and strong_c: return None,'신경학적 이상과 흉부 증상 동시 감별 필요',['대동맥박리 등 중증 원인','급성 뇌졸중','급성관상동맥증후군']
 if strong_n: return STROKE,'급성 뇌졸중 의심',['저혈당','전정계 질환','약물·알코올 영향']
 if strong_c: return ACS,'급성관상동맥증후군 감별 필요',['대동맥박리','폐색전증','위장관 질환']
 if STROKED in a and ACSD in a: return None,'신고자가 복수 질환을 추측함 — 구체적 증상 확인 필요',[]
 if STROKED in a: return STROKE,'신고자 뇌졸중 의심 언급 — 신경학적 증상 추가 확인 필요',['저혈당','전정계 질환']
 if ACSD in a: return ACS,'신고자 심근경색 등 의심 언급 — 흉부 증상 추가 확인 필요',['대동맥박리','폐색전증']
 if '고온 노출' in a and c: return None,'온열질환과 심혈관 원인 추가 감별 필요',['급성관상동맥증후군','저혈당']
 if '저혈당 단서' in a and a & {'발한','의식 이상'}: return HYPO,'저혈당 감별 필요',['뇌졸중','기타 의식변화 원인']
 if n: return None,'신경학적 이상 가능성 — 추가 증상과 발생 시점 확인 필요',['급성 뇌졸중','저혈당']
 return None,'추정질환 판단 근거 부족 — 추가 평가 필요',[]

def _integrate_baseline(initial,questions,answers,extra):
 r=scan(initial+'\n'+extra); conflicts=[]; summary=[]; r['answer_map']=dict(answers)
 for id,label,cat in questions:
  ans=answers.get(id)
  if not ans: continue
  summary.append((label,ans))
  if cat and ans in ('예','아니오'):
   statuses={x['status'] for x in r['findings'] if x['category']==cat}
   if (ans=='아니오' and cat in r['active']) or (ans=='예' and '부정' in statuses): conflicts.append(label); continue
   if ans=='예': r['active'].add(cat)
  if id in ('breath','conscious','newbreath') and ans=='아니오':
   r['urgent'].append('반응 또는 정상 호흡 이상: 공식 긴급 대응 절차 우선 확인')
   if id=='breath': r['active'].add(UNCERTAIN_B)
   if id=='conscious': r['active'].add('의식 이상')
  if id in ('danger','gas') and ans=='예':
   r['urgent'].append('현장 위험 확인: 안전 확보 전 접근하지 않음')
   if id=='danger' and not r['situations']: r['situations'].setdefault(VIOLENCE,[])
  if id=='safe' and ans=='아니오': r['urgent'].append('신고자 또는 환자 안전 미확보: 현장 안전과 공동대응 우선 확인')
  if id=='head' and ans=='예' and BIRTH in r['situations']: r['urgent'].append('태아 머리 노출 응답: 분만 임박 여부 즉시 확인. 공식 분만 대응 절차 우선.')
 if answers.get('conscious')=='예' and r['active']&{DEATH,ARREST,'의식 이상'}: conflicts.append('신고된 무반응·사망 추정과 현재 반응 여부')
 if answers.get('breath')=='예' and r['active']&{APNEA,'비정상 호흡'}: conflicts.append('신고된 호흡 이상과 현재 정상 호흡 여부')
 r.update(added=extra,answers=summary,conflicts=list(dict.fromkeys(conflicts)),original=initial)
 r['result']=conclusion(r)
 if conflicts and not r['active']&EMERGENCY: r['result']=(None,'상충 정보 재확인 필요',[])
 return r

# V4.0.3: provenance-aware supplemental evidence. Context is not a triage downgrade.
_CONTEXT_RULES = (
 ('recent_exercise','최근 운동·근육 사용',r'(?:어제|그저께|엊그제|전날|며칠전|[0-9]+일전|최근).{0,18}(?:운동|헬스|웨이트|벤치프레스|푸시업|팔굽혀펴기)|(?:운동후|운동하고|운동끝나고|운동다음날|헬스하고|웨이트하고).{0,18}(?:근육통|아프|아파|통증)|(?:가슴|등|어깨|팔|상체|근력|웨이트)운동(?:을|도|만)?(?:했|하였|하고|한|후|뒤)|(?:운동|헬스|웨이트|벤치프레스|푸시업|팔굽혀펴기)(?:을|를|하고|한)?(?:했|하였|후|뒤|다음날)'),
 ('movement','자세·움직임에 따른 통증',r'(?:움직이|몸을돌리|팔을올리|팔을들|자세를바꾸|몸을비틀)(?:면|때|ㄹ때|고나면).{0,14}(?:아파|아프|통증|심해|쑤셔|악화)|(?:움직일|몸을돌릴|팔을올릴|팔을들|자세를바꿀)때.{0,14}(?:아파|아프|통증|심해|악화)'),
 ('tenderness','압박 시 통증 재현 가능성',r'(?:누르|눌러보|만지|압박하|눌렀을|누를)(?:면|때|을때|경우).{0,14}(?:아파|아프|통증|심해|쑤셔|재현)|압통(?:이)?(?:있|심)|누르면아파'),
 ('exertional','운동 중·활동 중 발생한 증상',r'(?:운동|헬스|달리기|걷기|계단|등산|뛰기)(?:을|를)?(?:하던중|하던도중|하다가|하는중|할때|중에?|하면서).{0,22}(?:가슴|흉통|숨|호흡|명치|어지|쓰러|식은땀)|(?:계단을오르|걸어가|뛰어가|달리)다가.{0,22}(?:가슴|흉통|숨|호흡|명치|어지|쓰러|식은땀)'),
 ('separate_pain','통증 부위별 원인·방사 여부 재확인',r'(?:방사통|팔까지|등까지|턱까지|어깨까지|팔로|등으로|턱으로|어깨로).{0,20}(?:아니|별개|따로|각각|운동)|(?:가슴|등|팔|어깨)(?:은|는|도|이|가).{0,14}(?:따로|별개|각각).{0,12}(?:아파|아프|통증|운동)'),
 ('baseline_neuro','기존 신경학적 증상·평소 상태',r'(?:원래|평소부터|예전부터|기존|후유증).{0,24}(?:마비|힘이없|힘이빠|말이어눌|발음이어눌|비대칭|입이돌|얼굴이처)|(?:뇌졸중|뇌경색|뇌출혈).{0,10}(?:후유증|과거력)'),
 ('diabetes','당뇨·혈당 관련 배경',r'당뇨(?:병)?(?:이|가|은|는)?(?:있|약|환자|과거력|병력|이라고)|인슐린(?:을|주사|맞|사용)|공복|밥을못먹|식사를못|저혈당'),
 ('resolved','증상 소실 또는 변화',r'지금(?:은)?(?:괜찮|멀쩡|정상|회복)|증상(?:이)?(?:사라|없어졌)|말이(?:다시)?정상|통증(?:이)?(?:사라|없어졌|줄었|가라앉)'),
)

def contextual_evidence(text,source):
 out=[]
 for clause in _clauses(text):
  for key,label,pattern in _CONTEXT_RULES:
   for m in re.finditer(pattern,clause):
    if _status(key,clause,*m.span(),m.group()) in {'부정','비임상 언급'}: continue
    # A negated exercise history should not be reported as positive context.
    if re.search(r'운동(?:을)?(?:안했|하지않|한적없)|헬스(?:를)?(?:안했|하지않)',clause):
     if key=='recent_exercise': continue
    out.append(dict(key=key,label=label,expression=m.group(),source=source))
 return list({(x['key'],x['expression'],x['source']):x for x in out}.values())

def integrate(initial,questions,answers,extra):
 base=_integrate_baseline(initial,questions,answers,'')
 r=_integrate_baseline(initial,questions,answers,extra)
 # Analyze inputs independently; a later negation is evidence for clarification, not an eraser.
 first=scan(initial); later=scan(extra)
 r['initial_active']=sorted(first['active']); r['extra_active']=sorted(later['active'])
 r['extra_new_active']=sorted(later['active']-first['active'])
 r['extra_new_situations']=sorted(set(later['situations'])-set(first['situations']))
 r['extra_findings']=later['findings']
 r['context']=contextual_evidence(initial,'최초 신고')+contextual_evidence(extra,'추가 답변')
 r['context_notes']=[]; r['context_questions']=[]
 # Preserve emergencies and the original evidence across conflicting free text.
 r['urgent']=list(dict.fromkeys(base['urgent']+r['urgent']+later['urgent']))
 r['active'] |= base['active'] | later['active']
 for name,values in later['situations'].items():
  r['situations'][name]=list(dict.fromkeys(r['situations'].get(name,[])+values))
 for name,values in base['situations'].items():
  r['situations'][name]=list(dict.fromkeys(r['situations'].get(name,[])+values))
 for x in later['findings']:
  if x['status']=='부정' and x['category'] in base['active']:
   r['conflicts'].append('추가 답변에서 기존 '+x['category']+' 단서를 부정함')
 # Common explicit corrections that legacy dictionary may fail to retain as negative findings.
 for cat,pattern in [('흉통',r'가슴(?:이|은|가)?(?:안아[프파]|아픈(?:게|건|것이)?아니|아프지않)|흉통(?:이|은)?없'),('방사 가능 위치',r'(?:방사통|팔까지|등까지|턱까지|어깨까지).{0,10}(?:없|아니)|(?:팔|등|턱|어깨)(?:로|까지)퍼지(?:지않|는게아니|는건아니)')]:
  if cat in base['active'] and any(re.search(pattern,c) for c in _clauses(extra)):
   r['conflicts'].append('추가 답변에서 기존 '+cat+' 단서를 정정함')
 r['conflicts']=list(dict.fromkeys(r['conflicts']))
 # Recalculate against the accumulated evidence, not simply the most recent phrase.
 result=conclusion(r); original=conclusion(base)
 keys={x['key'] for x in r['context']}
 notes=r['context_notes']; prompts=r['context_questions']
 dx,label,alts=result; alts=list(alts)
 chest=bool(r['active']&{'흉통','흉부압박감',ACSD,'상복부 불편'}) or original[0]==ACS or dx==ACS
 if chest and keys&{'recent_exercise','movement','tenderness','separate_pain'} and not r['active']&EMERGENCY and not any('신생아 호흡·심박수' in msg for msg in r['urgent']):
  notes.append('운동력·움직임·압박 관련 정보는 근골격계 원인을 감별할 단서입니다. 운동력만으로 심장성 흉통을 배제하거나 출동 우선순위를 낮추지 않습니다.')
  prompts.append('운동 중 시작했는지, 운동 후 별도로 발생했는지와 각 통증의 시작 시점·연결 여부 확인')
  if keys&{'movement','tenderness'}: prompts.append('평소 움직임이나 압박으로 통증이 재현되는지 확인 (검사를 강제하지 않음)')
  if dx==ACS: label='급성관상동맥증후군 우선 감별 · 근골격계 통증도 확인 필요'
  if '근골격계 흉벽 통증' not in alts: alts.append('근골격계 흉벽 통증')
 if chest and 'exertional' in keys:
  notes.append('운동 중 발생한 흉부 증상은 운동 후 근육통과 구분해야 합니다. 심장성 원인 감별을 유지합니다.')
 if 'baseline_neuro' in keys and (r['active']&(NEURO|{STROKED}) or original[0]==STROKE):
  notes.append('기존 신경학적 장애와 새로 발생한 변화의 구분 필요. 기존 장애만으로 급성 뇌졸중을 배제하지 않습니다.')
  prompts.append('평소와 비교해 새로 생기거나 악화된 증상 및 최종 정상 확인 시각 확인')
 if 'diabetes' in keys and r['active']&(NEURO|{'의식 이상','발한','실신·쓰러짐'}):
  notes.append('당뇨·혈당 관련 배경도 확인됨: 혈당 이상과 다른 중증 원인을 함께 감별합니다.')
  if '저혈당' not in alts: alts.append('저혈당')
 if 'resolved' in keys and (r['active']&(NEURO|CARD|EMERGENCY) or original[0]):
  notes.append('증상 소실 또는 변화가 보고됨. 이전 위험 증상이 없었던 것으로 처리하지 않습니다.')
  prompts.append('현재 증상과 최초 발생·소실 시점 재확인')
 if r['conflicts'] and not r['active']&EMERGENCY:
  # Keep the candidate and its equipment linkage; label the conflict instead of deleting the candidate.
  if dx is None and original[0] in (ACS,STROKE,HYPO): dx=original[0]
  label='상충 정보 재확인 필요 · '+(label if dx is not None else '현장 평가 필요')
  alts=list(dict.fromkeys(alts+list(original[2])))
 if r['extra_new_situations'] or set(r['extra_new_active'])&(EMERGENCY|NEURO|CARD|{ACSD,STROKED}):
  already={qid for qid,_,_ in questions if answers.get(qid) in ('예','아니오')}
  for qid,question,_ in structured_questions(later):
   if qid not in already: prompts.append(question)
 r['context_questions']=list(dict.fromkeys(prompts))
 r['result']=(dx,label,list(dict.fromkeys(alts)))
 return r

# Immediate field equipment is a proposal, not a mandatory inventory. Arrest is not confirmed by a phrase.
FIELD[ARREST]=(['반응·정상 호흡 및 현장 맥박 확인','심정지 원인과 목격·소생술 여부 확인'],['심정지 확인 시 즉시 심폐소생술 및 제세동 지침 적용','심전도 리듬에 따른 소생 절차 및 직접의료지도'],['사망 추정 신고만으로 소생술 여부를 결정하지 않음','심정지 평가나 앱 조작으로 소생술을 지연하지 않음'],['제세동기/AED','백밸브마스크·산소','흡인기'],'2023 표준지침 pp.161,193–202 / 가이드북 pp.12,47')
PROTOCOL_DATA[ARREST]={'caution':['실제 심정지 여부는 환자 평가와 공식 지침으로 판단','자격 및 직접의료지도 기준 준수']}


# V4.0.3: explicit human review. Preserve original model findings and never remove urgent alerts by changing a label.
from copy import deepcopy
DX_LABELS={ACS:'급성관상동맥증후군 감별',STROKE:'급성 뇌졸중의증',ARREST:'심정지 의심',HEAT:'온열질환',HYPO:'급성 저혈당의증'}
OTHER='기타 질환 / 지원 범위 외'
MODES={'accept':'분석 결과 유지','change':'접보요원 판단으로 변경','hold':'판단 보류 · 현장 평가 요청'}

def dx_label(k): return DX_LABELS.get(k,k or '현장 평가 요청')

def ai_review(r):
    # Do not expose a routine suspected diagnosis until supplementary evidence exists.
    if r.get('result') and (r.get('answers') or r.get('added','').strip() or r['active'] & EMERGENCY):
        return tuple(r['result'])
    return (None,'추가 확인 전 · 현장 평가 필요',[])

def special_details(name):
    return SPECIAL.get(name,(SITUATIONS[name][2],SITUATIONS[name][3],SITUATIONS[name][4]))

def build_dispatch(r,mode='accept',manual_dx=None,manual_risks=(),note=''):
    if mode not in MODES: raise ValueError('Unknown decision mode')
    if mode=='change' and manual_dx not in (*FIELD,OTHER): raise ValueError('Select a supported manual category or other')
    unknown=set(manual_risks)-set(SITUATIONS)
    if unknown: raise ValueError('Unknown situation')
    out=deepcopy(r); ai=ai_review(r)
    out['ai_result']=ai
    out['ai_situations']=deepcopy(r['situations'])
    out['ai_urgent']=list(r['urgent'])
    out['decision_mode']=mode
    out['manual_dx']=manual_dx if mode=='change' else None
    out['manual_risks']=list(dict.fromkeys(manual_risks))
    out['operator_note']=note.strip()
    out['final_dx']=ai[0] if mode=='accept' else manual_dx if mode=='change' else None
    out['final_label']=ai[1] if mode=='accept' else dx_label(manual_dx)+' · 접보요원 지정' if mode=='change' else '판단 보류 · 현장 평가 요청'
    for name in out['manual_risks']:
        out['situations'].setdefault(name,[])
    if any(x in out['manual_risks'] for x in ('폭력·흉기 위험','유해환경 가능성')):
        out['urgent'].append('접보요원 지정 현장 위험: 안전 확보 전 접근하지 않음. 필요한 공동대응 확인.')
    if mode=='change' and manual_dx==ARREST:
        out['urgent'].append('접보요원 심정지 의심 지정: 반응·정상 호흡 즉시 확인. 공식 긴급 대응 절차 우선.')
    out['urgent']=list(dict.fromkeys(out['urgent']))
    return out

def dispatch_equipment(r):
    items=[]
    k=r.get('final_dx')
    if k in FIELD: items.extend(FIELD[k][3])
    for name in r['situations']: items.extend(special_details(name)[1])
    # Do not suppress equipment associated with an unresolved arrest alert on manual override.
    if (r['active'] & {ARREST,DEATH,APNEA,'비정상 호흡',UNCERTAIN_B} or r.get('ai_result',(None,))[0]==ARREST) and not any('신생아 호흡·심박수' in x for x in r['urgent']):
        items.extend(FIELD[ARREST][3])
    return list(dict.fromkeys(items))

# V4.0.3: manual reference library, independent of dispatch NLP. Printed source pages.
# These are educational excerpts/summaries, not comprehensive or current treatment orders.
GUIDE_GROUPS={}
GUIDE_CATALOG={}
def guide_add(group,name,evaluation,care,warn,equip,source,tool=None):
    GUIDE_GROUPS.setdefault(group,[]).append(name)
    GUIDE_CATALOG[name]={'eval':list(evaluation),'care':list(care),'warn':list(warn),'equip':list(equip),'source':source,'tool':tool}
def guide_existing(group,name,k,tool=None):
    a,b,c,e,src=FIELD[k]
    guide_add(group,name,a,b,c,e,src,tool)
guide_existing('❤️ 심혈관','흉통 · 급성관상동맥증후군',ACS)
guide_existing('❤️ 심혈관','심정지',ARREST)
guide_add('❤️ 심혈관','급성심근경색 · 심전도',['인접한 2개 유도의 ST 상승 및 증상 확인','하벽 경색 의심 시 우측 흉부 유도, V1–V3 ST 하강 시 후벽 유도 검토'],['12유도 심전도 확인·전송은 자격 및 의료지도 기준에 따름','ST 상승 확인 시 재관류 치료 가능 의료기관 사전 연락'],['우심실경색 의심 시 NTG 금기','정상 심전도만으로 심근경색을 배제하지 않음 (안전 보완)'],['12유도 심전도 장비'],'가이드북 pp.7–11,29 / 표준지침 pp.225–228')
guide_add('❤️ 심혈관','서맥',['저관류 증상: 실신·저혈압·흉통·호흡곤란','약물 복용력·심전도 확인'],['심전도 지속 감시','심각한 증상 동반 시 정맥로 확보 및 의료지도 기준 확인'],['무반응·무맥이면 심정지 지침에 따라 리듬 평가','무증상 서맥 자체만으로 처치 결정하지 않음'],['심전도 모니터','정맥로 세트 (자격·의료지도 확인)'],'가이드북 pp.15–16 / 표준지침 pp.230–232')
guide_add('❤️ 심혈관','빈맥 · 중증부정맥',['맥박 존재 여부, 저관류 징후, QRS 폭·규칙성 확인','흉통·실신·약물력 확인'],['심전도 감시 및 불안정 시 직접의료지도','VF/무맥성 VT 확인 시 심정지 지침 적용'],['무맥성 빈맥과 맥박이 있는 빈맥을 구분','동성빈맥의 원인 감별'],['심전도 모니터','제세동기'],'가이드북 pp.12–19 / 표준지침 pp.233–235')
guide_existing('🧠 신경계','급성 뇌졸중의증',STROKE,'stroke')
guide_add('🧠 신경계','의식장애',['갑작스러운 발병·외상·약물·당뇨 병력','혈당, 동공·신경학적 이상 확인'],['기도 유지 및 필요한 환기 지원','저혈당 확인 시 해당 지침, 원인에 따른 신속 이송'],['음주만으로 의식장애를 설명하지 않음','의식저하 시 경구투여 금지'],['혈당측정기','흡인기','환기 장비'],'가이드북 p.26 / 표준지침 pp.245–248','gcs')
guide_add('🫁 호흡기','호흡곤란',['발병·자세·흉통·호흡음·경정맥 및 부종 확인','천식·COPD·폐부종·기흉 감별'],['저산소증 및 환기 상태에 따라 산소·환기 지원','혈압 안정·의식 유지 급성호흡곤란에서 심장성 폐부종 등 CPAP 적응증 및 의료지도 확인'],['CPAP: 의식저하·자발호흡 없음·심한 안면외상·혈역학 불안정·기흉 의심 시 금기','COPD는 산소 단계적 조절, 현행 지침 확인'],['산소·환기 장비','심전도 모니터','CPAP (적응증·의료지도 확인)'],'표준지침 pp.219–222,226–227 / 가이드북 p.55')
guide_add('🫁 호흡기','이상호흡',['천명음·함몰호흡·쿠스마울·불규칙 호흡 구분','정상 호흡 여부와 환기 상태 확인'],['기도 및 환기 상태에 따라 지원','무반응·비정상 호흡이면 심정지 평가 우선'],['헐떡호흡을 정상 호흡으로 보지 않음','호흡양상만으로 원인 확정 금지'],['산소·환기 장비','흡인기'],'가이드북 pp.5,55 / 표준지침 p.161, pp.219–222')
guide_existing('🩸 내분비','급성 저혈당의증',HYPO)
guide_add('🩸 내분비','고혈당',['혈당·인슐린 마지막 투여·탈수·복통·쿠스마울 호흡 확인'],['원인 평가 및 적정 의료기관 이송','저혈압 시 정맥로·수액은 자격 및 의료지도 기준 확인'],['혈당 상승만으로 케톤산증 확정 금지','의식저하 시 경구투여 금지'],['혈당측정기','정맥로 세트 (자격·의료지도 확인)'],'가이드북 p.27 / 표준지침 대사성 의식장애 pp.245–248')
guide_add('🍽️ 소화기','복통',['OPQRST, 구토·배변·배뇨·임신 가능성','복부 경직·압통·팽만, 쇼크 징후 확인'],['편안한 자세 및 금식','심와부 통증이면 심전도 확인 고려, 적정 병원 이송'],['대동맥류 파열·자궁외임신·심근경색 감별','단순 소화불량으로 단정 금지'],['심전도 장비 (심장 원인 의심 시)','구토 대비 흡인기'],'가이드북 pp.30–32')
guide_add('🍽️ 소화기','복통 위치별 감별',['심와부: 심근경색·위장 질환·췌장염 등','우상복부: 담낭·간 질환 등','배꼽 주위: 장폐색·충수염 초기·대동맥류 등','하복부: 비뇨기·산부인과·장 질환 등'],['복통 항목의 평가·처치 및 이송 원칙 확인'],['통증 위치만으로 질환을 확정하지 않음'],['상황에 맞는 평가 장비'],'가이드북 pp.31–32')
guide_existing('🌡️ 환경응급','온열질환 · 열사병',HEAT)
guide_add('🌡️ 환경응급','열탈진 · 열경련 · 열실신',['고온 노출, 발한·근경련·실신 및 의식 변화','체온과 탈수 상태 확인'],['서늘한 곳으로 이동·의복 조절·냉각','의식 정상이고 안전하게 삼킬 수 있을 때 경구 수분 고려'],['의식 변화가 있으면 열사병 감별 우선','실신 후 회복해도 다른 원인 감별'],['체온계','냉각용 물품'],'가이드북 pp.34–35 / 표준지침 pp.383–386')
guide_add('🌡️ 환경응급','저체온증',['저온 노출 시간·젖은 의복·떨림 소실·의식 변화','서맥 및 부정맥 확인'],['젖은 의복 제거(피부에 붙은 부분은 무리하게 제거하지 않음), 마른 담요·따뜻한 환경','심정지 확인 시 저체온 심정지 지침'],['환자를 조심스럽게 다루고 보행시키지 않음','떨림 소실은 회복이 아닐 수 있음'],['보온포','체온계','심전도 모니터'],'가이드북 p.33 / 표준지침 pp.378–382')
guide_add('🌡️ 환경응급','동물 · 곤충 · 뱀 교상',['종류·발생 시각·국소 및 전신 반응','호흡곤란·쇼크·아나필락시스 확인'],['뱀 교상은 건조드레싱과 부목으로 움직임 최소화','전신 알레르기 반응 시 해당 지침 및 의료지도 확인'],['독사 상처 절개·흡인 금지','동맥 혈류 차단 금지'],['드레싱·부목','산소·환기 장비'],'가이드북 p.36 / 표준지침 pp.396–399')
guide_add('🩹 외상','화상 · 중증도',['흡입손상: 쉰 목소리·검댕·얼굴 화상','깊이·면적·중요부위·동반 외상 확인','전문센터 고려: 3도 5% 이상 또는 2도 20% 이상 등 (2023 기준)'],['현장 안전 및 흡입손상 우선 평가','연기 흡입손상은 정상 SpO₂라도 고농도 산소 지침 확인','적정 화상 치료기관 선정'],['전기·화학·흡입손상은 면적만으로 경증 판단 금지','저체온 방지'],['화상 드레싱','산소·환기 장비','보온포'],'가이드북 p.21 / 표준지침 pp.363–366')
guide_add('🤰 산부인과','임신 중 하복부 통증',['임신 주수·최종월경일·질출혈·통증 확인','초기 자궁외임신, 중후기 태반 관련 이상 감별'],['산부인과 진료 가능 병원 이송','양막 파열 의심 시 보행 금지; 상황에 맞는 좌측위 이송'],['현장 내진 금지(질출혈·유산 의심 시)','출혈이 적어도 쇼크 가능성 확인'],['보온포','출혈 관찰용 패드'],'가이드북 pp.37–39')
guide_add('🤰 산부인과','질출혈',['임신 여부·주수·최종월경일·패드 수·출혈량','복통·쇼크 동반 확인'],['임신 20주 초과 시 좌측위 (2023 지침)','출혈량 감시 및 산부인과 진료 가능 병원 이송','분만 관련 출혈 또는 불안정 시 직접의료지도'],['지혈 목적으로 질 내 거즈 삽입 금지','사용한 거즈 수 확인 및 병원 인계'],['패드·거즈','정맥로 세트 (자격·의료지도 확인)'],'가이드북 pp.38–39 / 표준지침 pp.288–290')
guide_add('🤰 산부인과','응급분만',['임신 주수·진통 간격·양막 파열·질출혈','발로(태아 머리 노출) 및 분만 임박 여부'],['머리가 보이지 않으면 응급분만 가능 병원 신속 이송','정상 분만 중 머리 노출 시 응급분만 술기 및 의료지도 확인','출생시각 기록 및 신생아 보온'],['현장 내진 금지(질출혈·유산 의심 시)','태반을 강제로 당기지 않음','제대결찰 자격·직접의료지도 확인'],['응급분만 세트','신생아 보온·환기 장비'],'가이드북 pp.37–46 / 표준지침 pp.281–285')
guide_add('🤰 산부인과','산후출혈',['출산 시각·태반 반출·지속 출혈·자궁저부 긴장도 확인'],['자궁저부 이완 시 마사지로 수축 유도 (해당 지침)','쇼크 평가·직접의료지도 및 신속 이송'],['태반을 강제로 당기지 않음','태반 배출을 기다리며 이송 지연 금지'],['패드·보온포','정맥로 세트 (자격·의료지도 확인)'],'가이드북 pp.39,46 / 표준지침 pp.284–285,288–290')
guide_add('👶 신생아','출생 직후 평가 · 소생',['출생 시각·만삭 여부·호흡·울음·근긴장도·심박수'],['보온·건조 및 초기 평가','무호흡·헐떡호흡 또는 HR <100이면 양압환기 지침','효과적인 환기 30초 후에도 HR <60이면 신생아 소생 지침 적용'],['아프가 점수 측정으로 소생술 지연 금지','성인 소생술 절차를 그대로 적용하지 않음'],['신생아 마스크·환기 장비','보온포·마른 수건'],'가이드북 pp.43–46 / 표준지침 pp.284–285,297–298','apgar')
for n in SITUATIONS:
    items,eq,src=special_details(n)
    guide_add('🛡️ 특수상황',n,[],[],items,eq,src,'apgar' if n=='신생아 관련 상황' else None)
guide_add('📋 평가도구','GCS (글래스고 혼수척도)',['눈뜨기 1–4, 언어 1–5, 운동 1–6','검사 제한요인 확인 후 가장 높은 반응 기록'],['아래 선택형 도구로 합계 확인'],['평가 불가 항목은 임의로 점수를 부여하지 않음'],[],'가이드북 pp.3–4','gcs')
guide_add('📋 평가도구','CPSS · CSTAT',['안면·팔·언어 검사, 주시편위 및 지남력·명령수행 평가'],['선별 및 중증도 평가 결과를 이송 판단에 참고'],['CPSS 음성으로 뇌졸중을 배제하지 않음','급성 의식저하로 CPSS 시행 불가 시 지침상 양성'],['혈당측정기'],'가이드북 p.20 / 표준지침 p.251','stroke')
guide_add('📋 평가도구','APGAR (아프가 점수)',['출생 1분·5분의 피부색·심박수·자극반응·근긴장도·호흡'],['아래 도구에서 시점별 점수 확인'],['점수에 의해 소생술 시작 여부를 결정하거나 지연하지 않음'],[],'가이드북 p.45 / 표준지침 pp.284–285','apgar')
guide_add('📋 평가도구','다수사상자 중증도 분류',['선착대 Modified M.A.S.S., 후착대 START 분류 (가이드북)','보행·반응·호흡 등 단계별 확인'],['현장 지휘체계에 따라 분류 및 재평가','사상자 규모 보고·추가 자원 요청'],['앱에서 자동 분류하지 않음. 현장 지휘 및 현행 지침 우선'],['중증도 분류표'],'가이드북 p.22 / 표준지침 pp.404–405')
guide_add('🧰 전문술기 · 참고','12유도 심전도 부착',['V1: 우측 4번째 늑간 흉골연 / V2: 좌측 4번째 늑간 흉골연','V4: 좌측 5번째 늑간 쇄골중앙선 / V3: V2–V4 사이','V5·V6: V4와 같은 수평선의 전·중간액와선'],['우측·후벽 유도는 해당 가이드북 참고'],['유도 위치 변경 시 표시하고 기록','심전도 해석·전송은 자격 및 의료지도 기준'],['12유도 심전도 전극'],'가이드북 pp.7–8')
guide_add('🧰 전문술기 · 참고','직접의료지도 · 병원 인계',['의료지도 요청 목적, 나이·성별·병력·의식·활력·처치 결과 준비'],['소속·자격·성명 밝히고 요청','병원 인계 시 MIST 구조 참고'],['통신 실패 시 요청 시각·내용 기록, 법정 업무범위 준수'],[],'가이드북 pp.24,58')
guide_add('🧰 전문술기 · 참고','ETCO₂ (호기말 이산화탄소)',['기도삽관 위치와 이송 중 위치 유지 확인','파형·수치 변화 및 심폐소생술 효과 관찰'],['지속 파형 감시 및 임상 소견과 함께 평가'],['단일 ETCO₂ 수치만으로 소생술 중단 결정 금지'],['파형 ETCO₂ 장비'],'가이드북 p.56')
guide_add('🧰 전문술기 · 참고','기도유지기 · 산소공급기구',['환자 크기·기구 규격·산소 요구량 확인'],['제품별 규격과 가이드북 pp.48–49,55 참조'],['기구 크기 및 유량을 앱에서 자동 처방하지 않음','자격·의료지도 및 현행 지침 확인'],['기도유지기','산소공급기구'],'가이드북 pp.48–49,55')

# Search is a reference index, never a diagnosis or change to the transmitted snapshot.
GUIDE_ALIASES={
 '흉통 · 급성관상동맥증후군':'가슴통증 가슴답답 협심증 심근경색 ACS NTG 니트로글리세린',
 '급성심근경색 · 심전도':'심근경색 STEMI OMI 심전도 가슴통증',
 '심정지':'CPR 심폐소생술 AED 무호흡 심장마비',
 '급성 뇌졸중의증':'뇌경색 뇌출혈 중풍 뇌졸증 stroke 편마비 안면마비 LNT FAT',
 '의식장애':'의식저하 실신 혼수 GCS', '호흡곤란':'숨참 숨가쁨 COPD 천식 CPAP 폐부종',
 '이상호흡':'헐떡호흡 무호흡 비정상호흡 쿠스마울', '급성 저혈당의증':'당뇨 저혈당 혈당 인슐린 포도당', '고혈당':'당뇨 혈당 케톤산증 DKA',
 '임신 중 하복부 통증':'임신 임산부 임신부 산모 산과 자궁외임신 복통',
 '질출혈':'임신 임산부 임신부 산모 산과 하혈 태반조기박리 전치태반',
 '응급분만':'임신 임산부 임신부 산모 산과 출산 진통 양수 발로 탯줄 제대',
 '산후출혈':'임신 임산부 임신부 산모 산과 출산 분만 태반 자궁저부',
 '출생 직후 평가 · 소생':'임신 분만 출산 신생아 아기 무호흡 신생아소생 아프가 APGAR',
 'APGAR (아프가 점수)':'임신 출산 분만 신생아 아기 아프가 아프가점수 아프가스코어',
 '임신·분만 관련 상황':'임신 임산부 임신부 산모 출산 진통 양수', '신생아 관련 상황':'출산 분만 아기 신생아 아프가',
 '성폭력 피해 가능성':'성폭행 성추행 강간 해바라기센터', '범죄현장 가능성':'범죄 경찰 증거 보존 자상', '폭력·흉기 위험':'폭행 칼 흉기 경찰',
 '온열질환 · 열사병':'온열 고온 폭염 열사병 냉각', '열탈진 · 열경련 · 열실신':'온열 폭염 열탈진', '저체온증':'한랭 저체온 보온',
 '동물 · 곤충 · 뱀 교상':'벌쏘임 독사 뱀물림 아나필락시스', '화상 · 중증도':'화상 9의법칙 화상범위',
 'CPSS · CSTAT':'뇌졸중 뇌경색 중풍 신시네티 뇌졸중척도', 'GCS (글래스고 혼수척도)':'의식 혼수 의식점수 글라스고',
 '다수사상자 중증도 분류':'다수환자 재난 START MASS 트리아지', 'ETCO₂ (호기말 이산화탄소)':'etco2 카프노그래피 호기말이산화탄소',
 '직접의료지도 · 병원 인계':'의료지도 MIST 인계', '기도유지기 · 산소공급기구':'산소 마스크 기관삽관 아이겔 i-gel 기도기구',
 '12유도 심전도 부착':'ECG EKG 전극 유도 부착 심전도',
}
def guide_normalize(text):
    return re.sub(r'[^0-9a-z가-힣]', '', unicodedata.normalize('NFKC',str(text)).lower())
def guide_search(query):
    terms=[guide_normalize(x) for x in str(query).split() if guide_normalize(x)]
    if not terms: return []
    whole=guide_normalize(query); ranked=[]
    for group,names in GUIDE_GROUPS.items():
        for name in names:
            entry=GUIDE_CATALOG[name]; title=guide_normalize(name); aliases=guide_normalize(GUIDE_ALIASES.get(name,'')); grp=guide_normalize(group)
            body=guide_normalize(' '.join(entry['eval']+entry['care']+entry['warn']+entry['equip']))
            def score(t): return 12 if t in title else 8 if t in aliases else 5 if t in grp else 1 if t in body else 0
            vals=[score(t) for t in terms]; joined=score(whole)
            if joined or all(vals): ranked.append((max(joined*len(terms),sum(vals)),name))
    if not ranked: return []
    ranked.sort(key=lambda x:-x[0]); best=ranked[0][0]
    return [name for score,name in ranked if score>=max(1,best//3)]

STYLE='''<style>
.block-container{max-width:960px;padding-top:1.6rem;padding-bottom:2.5rem}
h1{font-size:clamp(1.5rem,5vw,2rem)!important;letter-spacing:-.035em}h2{font-size:1.3rem!important;letter-spacing:-.025em}h3{font-size:1.12rem!important}
.stButton button{min-height:48px;font-weight:750;border-radius:12px;white-space:normal;line-height:1.3}
[class*="st-key-menu_"] button{min-height:78px;font-size:1.03rem}
[class*="st-key-send_dispatch"] button{min-height:58px;background:#214568;border-color:#214568;color:#fff}
.stTextArea textarea{font-size:1.04rem;line-height:1.65;border-radius:12px}
[data-testid="stVerticalBlockBorderWrapper"]{border-radius:15px!important}
.cc-hero{background:#102b46;color:#f8fafc;padding:21px 20px;border-radius:17px;border:1px solid #2e5070;margin-bottom:8px}
.cc-hero small{color:#b8d6ee;font-weight:650;letter-spacing:.07em;font-size:.72rem}.cc-hero h1{color:#fff!important;margin:4px 0 2px;padding:0}.cc-hero p{color:#dbeafe;margin:3px 0;font-size:.91rem}
.cc-steps{display:flex;gap:5px;margin:3px 0 12px}.cc-step{flex:1;min-width:0;text-align:center;border:1px solid #8796a8;border-radius:9px;padding:9px 2px;font-size:.76rem;font-weight:650;opacity:.76}.cc-step.current{background:#214568;color:#fff;border-color:#214568;opacity:1}.cc-step.done{border-color:#318067;opacity:1}
.cc-report{border:1px solid #8796a8;border-radius:12px;padding:14px;line-height:1.85;font-size:1.07rem;overflow-wrap:anywhere}
mark{background:#ffe1a0;color:#713f12;font-weight:800;padding:2px;border-radius:4px}
.cc-chip{display:inline-block;border:1px solid #8295a9;border-radius:7px;padding:5px 9px;margin:3px 5px 3px 0;font-size:.88rem;font-weight:650;overflow-wrap:anywhere}
.cc-title{font-weight:800;font-size:1.25rem;letter-spacing:-.025em;margin:3px 0 6px;line-height:1.45;overflow-wrap:anywhere}
.cc-kicker{font-weight:750;font-size:.77rem;letter-spacing:.05em;opacity:.85;margin:2px 0}
.cc-item{border-left:3px solid #658aaf;padding:8px 12px;margin:6px 0;line-height:1.6;overflow-wrap:anywhere}.cc-item.warn{border-color:#d34e4e}
.cc-link{display:flex;align-items:center;justify-content:space-between;gap:6px;background:#102b46;color:#e9f3ff;border-radius:14px;padding:15px 12px;text-align:center}.cc-link div{flex:1;font-weight:700;font-size:.87rem}.cc-link span{display:block;font-size:1.65rem;margin-bottom:3px}.cc-link .cc-arrow{flex:0 0 auto;color:#90c7fa;font-size:1.5rem}.cc-pulse{animation:ccpulse .65s ease-out}@keyframes ccpulse{from{opacity:.35;transform:translateY(5px)}to{opacity:1;transform:translateY(0)}}
@media(max-width:480px){.block-container{padding-left:1rem;padding-right:1rem}.cc-hero{padding:16px}.cc-step{font-size:.7rem}.cc-link div{font-size:.78rem}.cc-link span{font-size:1.4rem}}
[class*="st-key-nav_"] button{min-height:49px;font-size:.83rem;padding:.25rem .35rem;border-radius:10px}
[class*="st-key-nav_"] button[kind="primary"]{background:#214568;border-color:#214568;color:white}
@media(max-width:480px){[class*="st-key-nav_"] button{font-size:.74rem;min-height:46px;padding:.2rem}}
[class*="st-key-foldq_"] button{min-height:44px;text-align:left;justify-content:flex-start;font-size:.92rem;padding:.55rem .8rem}
[class*="st-key-edit_summary_"] button{min-height:40px;font-size:.85rem}
[class*="st-key-priority_"] button{min-height:46px;text-align:left;justify-content:flex-start;white-space:normal;font-size:.96rem;padding:.6rem .8rem}
[class*="st-key-priority_group"] button{border-color:#b77936;font-weight:800}
.cc-answer{font-size:.83rem;font-weight:750;display:inline-block;border:1px solid #658aaf;border-radius:6px;padding:2px 9px;margin:3px 0 0}
.cc-review{border:2px solid #658aaf;border-radius:14px;padding:15px;margin:4px 0 9px;background:rgba(48,105,155,.09)}
.cc-review .cc-title{font-size:1.38rem;margin:4px 0}

.cc-receipt{background:#102b46;color:#f8fafc;border:1px solid #2e5070;border-radius:16px;padding:17px 18px;margin:2px 0 9px}
.cc-receipt strong{font-size:1.28rem;color:#86efac;display:block;margin:3px 0}
.cc-receipt small{color:#b8d6ee;font-size:.79rem}
.cc-dispatch{background:#17304a;color:#f8fafc;border:1px solid #507ba6;border-radius:15px;padding:16px;margin:3px 0 8px;overflow-wrap:anywhere}
.cc-dispatch .cc-title{font-size:1.5rem;color:#fff;line-height:1.4}
.cc-dispatch .cc-kicker{color:#b9dcff;opacity:1}
.cc-dispatch .cc-meta{color:#cbd5e1;font-size:.84rem}
.cc-dispatch .cc-report{margin-top:9px;border-color:#6382a0;background:#10273d;color:#f8fafc}
.cc-note{background:#3c2e15;border:1px solid #b78a43;border-left:5px solid #fbd77e;color:#fff0c8;border-radius:10px;padding:12px 14px;margin:12px 0 4px;overflow-wrap:anywhere;white-space:pre-wrap;font-size:1.12rem;font-weight:750}
.cc-note-label{font-size:.78rem;color:#fbd77e;display:block;margin-bottom:5px;font-weight:800}
[class*="st-key-field_guide"] button,[class*="st-key-equipment_group"] button{min-height:46px;text-align:left;justify-content:flex-start;white-space:normal}
[class*="st-key-guide_pick_"] button{min-height:48px;text-align:left;justify-content:flex-start}
[class*="st-key-field_guide"] button,[class*="st-key-field_receipt"] button{min-height:49px;text-align:center;justify-content:center}
@media(max-width:640px){.block-container{padding-top:.8rem}.cc-hero{padding:12px 14px}.cc-hero p{font-size:.82rem}.cc-receipt{padding:12px 14px}.cc-dispatch{padding:13px}.cc-dispatch .cc-title{font-size:1.3rem}[data-testid="stHorizontalBlock"]:has([class*="st-key-nav_"]),[data-testid="stHorizontalBlock"]:has([class*="st-key-field_receipt"]),[data-testid="stHorizontalBlock"]:has([class*="st-key-menu_"]){flex-wrap:nowrap!important;gap:5px!important}[data-testid="stHorizontalBlock"]:has([class*="st-key-nav_"])>[data-testid="stColumn"],[data-testid="stHorizontalBlock"]:has([class*="st-key-field_receipt"])>[data-testid="stColumn"],[data-testid="stHorizontalBlock"]:has([class*="st-key-menu_"])>[data-testid="stColumn"]{width:0!important;min-width:0!important;flex:1 1 0!important}}

/* V4.0.4: presentation first. Dispatch stays vertically ordered; field simulates a landscape tablet. */
.block-container{padding-top:1.15rem;padding-bottom:1.2rem}
.cc-hero{padding:13px 20px;margin-bottom:0;border-radius:14px}
.cc-hero h1{font-size:2.1rem!important;line-height:1.18;margin:3px 0 5px}
.cc-hero small{font-size:.82rem}.cc-hero p{font-size:1.05rem;font-weight:550}
.cc-stage-instruction{font-size:1.13rem;line-height:1.5;font-weight:700;margin:0 0 .2rem}
.cc-report{font-size:1.18rem;line-height:1.6;padding:12px 14px}
.cc-review{background:#183550;color:#f8fafc;border-color:#6595c0;padding:14px 19px;margin:0}
.cc-review .cc-kicker{font-size:.93rem;color:#b9dcff;opacity:1}
.cc-review .cc-title{font-size:clamp(1.48rem,2.6vw,2rem);line-height:1.25;color:#fff}
.cc-review .cc-diff{font-size:1.04rem;color:#e1efff;line-height:1.5}
.cc-review .cc-disclaimer{font-size:.82rem;color:#b9dcff;margin-top:6px}
.cc-dispatch .cc-title{font-size:clamp(1.5rem,2.6vw,2.1rem);line-height:1.25}
.cc-dispatch .cc-kicker{font-size:.92rem}.cc-dispatch .cc-meta{font-size:1rem}
.cc-note{font-size:1.2rem}.cc-note-label{font-size:.94rem}
.cc-receipt{padding:10px 16px;margin:0;background:#10372e;border-color:#3a886a}
.cc-receipt strong{font-size:1.32rem;line-height:1.2}.cc-receipt small{font-size:.83rem;color:#d4eee1}
.cc-panel-heading{font-size:1.35rem;font-weight:800;letter-spacing:-.025em;margin:0 0 3px;line-height:1.3}
.cc-panel-hint{font-size:.93rem;opacity:.9;margin:2px 0 5px}
.stTextArea textarea,.stTextInput input{font-size:1.13rem!important;line-height:1.55!important}
[data-testid="stCaptionContainer"]{font-size:.9rem!important;opacity:.94}
[class*="st-key-nav_"] button{font-size:1rem;min-height:43px}
[class*="st-key-next_"] button,[class*="st-key-send_dispatch"] button{min-height:54px;font-size:1.12rem;background:#bb3144!important;border-color:#bb3144!important;color:white!important}
[class*="st-key-next_"] button:disabled,[class*="st-key-send_dispatch"] button:disabled{opacity:.48}
[class*="st-key-foldq_"] button{font-size:1.1rem;min-height:46px;font-weight:800}
[class*="st-key-answer_"] button{font-size:1.12rem;min-height:48px;border:1px solid #7f9ab4}
[class*="st-key-answer_"] button[kind="primary"]{background:#235b88;color:#fff;border-color:#72b0e5}
[class*="st-key-mode"] [data-testid="stMarkdownContainer"] p{font-size:1.13rem!important;font-weight:650;line-height:1.5}
[class*="st-key-mode"] label{min-height:36px}
[class*="st-key-quick_"] button{min-height:39px;font-size:.96rem;padding:.3rem .5rem}
[class*="st-key-menu_"] button{min-height:50px;font-size:1.05rem}
[class*="st-key-menu_"] button[kind="primary"]{background:#235b88;border-color:#72b0e5;color:#fff}
/* Only the outer two columns are independently scrollable; inner controls are unaffected. */
@media(min-width:900px){
 [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .cc-left-pane):has(> [data-testid="stColumn"] .cc-right-pane){align-items:stretch;gap:1rem}
 [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .cc-left-pane):has(> [data-testid="stColumn"] .cc-right-pane)>[data-testid="stColumn"]{min-width:0!important}
 [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .cc-left-pane):has(> [data-testid="stColumn"] .cc-right-pane)>[data-testid="stColumn"]>div{max-height:max(380px,calc(100dvh - 350px));overflow-y:auto;overflow-x:hidden;padding:0 8px 4px 0;scrollbar-gutter:stable}
 [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] [class*="st-key-field_receipt"]):has(> [data-testid="stColumn"] [class*="st-key-field_guide"]){display:none!important}
}
@media(max-width:899px){
 [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .cc-left-pane):has(> [data-testid="stColumn"] .cc-right-pane){flex-wrap:wrap!important}
 [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .cc-left-pane):has(> [data-testid="stColumn"] .cc-right-pane)>[data-testid="stColumn"]{width:100%!important;flex:1 1 100%!important;min-width:0!important}
 [data-testid="stColumn"]:has(.cc-left-pane.cc-mobile-hidden),[data-testid="stColumn"]:has(.cc-right-pane.cc-mobile-hidden){display:none!important}
}
@media(max-width:640px){.cc-hero h1{font-size:1.65rem!important}.cc-hero p{font-size:.98rem}.cc-review .cc-title{font-size:1.45rem}[class*="st-key-nav_"] button{font-size:.76rem;min-height:42px}[data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] [class*="st-key-answer_"]){flex-wrap:nowrap!important;gap:5px!important}[data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] [class*="st-key-answer_"])>[data-testid="stColumn"]{min-width:0!important;width:0!important;flex:1 1 0!important}[class*="st-key-answer_"] button{font-size:1rem;padding:.35rem}}
</style>'''  

# Stage navigation: the draft and the last transmitted snapshot are independent.
def draft_for_text(text, draft):
    import hashlib
    rev=hashlib.sha256(text.encode()).hexdigest()[:16]
    if draft.get('rev')==rev:
        return draft
    return {'rev':rev,'answers':{},'extra':'','mode':'accept','manual_dx':None,'risks':[],'note':'','q_fold':{}}

def can_visit(stage, text, issued):
    return stage==0 or (stage in (1,2) and bool(text.strip())) or (stage==3 and bool(issued))

def draft_signature(text,draft):
    return (text,tuple(sorted(draft.get('answers',{}).items())),draft.get('extra',''),draft.get('mode','accept'),draft.get('manual_dx') if draft.get('mode')=='change' else None,tuple(sorted(draft.get('risks',[]))),draft.get('note',''))

def scroll_to_receipt(token):
    """Best effort browser scroll; only called on entry to the field view."""
    try:
        from streamlit.components.v1 import html as component_html
    except ImportError:
        return
    # No user input is interpolated; the token changes only to re-trigger the iframe.
    import json
    script = """<script>
    const token = TOKEN;
    function topOfReceipt() {
      try {
        const w = window.parent, d = w.document;
        const hero = d.querySelector('#cc-field-top');
        if (!hero) return;
        // Focus can restore an old scroll position, so blur only the old focused control.
        const active = d.activeElement;
        if (active && active.tagName === 'BUTTON') active.blur();
        hero.scrollIntoView({block:'start', behavior:'instant'});
        for (const el of d.querySelectorAll('[data-testid="stMain"], [data-testid="stAppViewContainer"], section.main')) {
          if (el.scrollTop > 0) el.scrollTop = 0;
        }
        w.scrollTo(0,0);
      } catch (_) { /* Browser sandbox: receipt remains first in document order. */ }
    }
    [0, 100, 280, 550].forEach(ms => setTimeout(topOfReceipt, ms));
    </script>""".replace('TOKEN',json.dumps(str(token)))
    try:
        component_html(script,height=0,scrolling=False)
    except Exception:
        # Scrolling is presentation only; never interrupt access to the received dispatch.
        return

def main():
    import streamlit as st
    from datetime import datetime, timezone, timedelta
    from uuid import uuid4
    st.set_page_config(page_title='캐치캐칭 PRO V4.0.4',page_icon='🚑',layout='wide')
    st.markdown(STYLE,unsafe_allow_html=True)
    ss=st.session_state
    for k,v in dict(stage=0,call='',issued=None,draft={},section=None,field_saved={},apgar_saved={}).items():
        if k not in ss: ss[k]=v
    st.markdown('<style>.block-container{max-width:'+('1560px' if ss.stage==3 else '880px')+'}</style>',unsafe_allow_html=True)
    def reset():
        for k in list(ss.keys()): del ss[k]
    def restore(key,value):
        if key not in ss: ss[key]=value
        return key
    def go(stage):
        if can_visit(stage,ss.call,ss.issued):
            if stage!=ss.stage: ss.scroll_receipt=uuid4().hex
            ss.stage=stage; st.rerun()
    def escape(s): return html.escape(str(s))
    def title(text): st.markdown('<div class="cc-title">'+escape(text)+'</div>',unsafe_allow_html=True)
    def chips(items):
        if items: st.markdown(''.join('<span class="cc-chip">'+escape(x)+'</span>' for x in items),unsafe_allow_html=True)
    def lines(items,warn=False):
        for item in items: st.markdown('<div class="cc-item'+(' warn' if warn else '')+'">'+escape(item)+'</div>',unsafe_allow_html=True)
    def alerts(r):
        for msg in dict.fromkeys(r['urgent']): st.error(msg)
    def steps(index, target):
        names=['01 신고','02 추가 확인','03 최종 판단','04 현장 대응']
        with target.container():
            cols=st.columns(4,gap='small')
            for i,(col,name) in enumerate(zip(cols,names)):
                if col.button(name,key=f'nav_{i}',type='primary' if i==index else 'secondary',use_container_width=True,disabled=not can_visit(i,ss.call,ss.issued)):
                    if i!=index: go(i)
    def nav_footer(stage):
        left,right=st.columns(2)
        if stage>0 and left.button('← 이전 단계',key=f'back_{stage}',use_container_width=True): go(stage-1)
        if stage<2 and right.button(['추가 질문 보기 →','종합 분석 보기 →'][stage],key=f'next_{stage}',type='primary',use_container_width=True,disabled=not can_visit(stage+1,ss.call,ss.issued)): go(stage+1)
    def link_banner(received=False):
        st.markdown('<div class="cc-link '+('cc-pulse' if received else '')+'"><div><span>🎧</span>119 상황실</div><div class="cc-arrow">➜</div><div><span>📟</span>현장 구급태블릿</div></div>',unsafe_allow_html=True)
    def send(r):
        ss.issued=deepcopy(r)
        ss.dispatch_id='DEMO-'+uuid4().hex[:8].upper()
        ss.sent_at=datetime.now(timezone(timedelta(hours=9))).strftime('%H:%M:%S')
        ss.section=None; ss.section_dx=None; ss.field_rev=ss.dispatch_id
        ss.sent_signature=draft_signature(ss.call,ss.draft)
        ss.field_saved={}; ss.apgar_saved={}
        ss.scroll_receipt=uuid4().hex
        ss.stage=3; st.rerun()
    def apgar(location='guide'):
        with st.expander('아프가 점수 계산 (선택)'):
            st.caption('출생 직후 평가용 · 1분 및 5분 · 소생술 판단 또는 지연에 사용하지 않음')
            labels=[('피부색',['청색/창백','몸통 분홍·사지 청색','전체 분홍']),('심박수',['없음','100 미만','100 이상']),('자극 반응',['없음','찡그림','울음/활발한 반응']),('근긴장도',['없음','사지 약간 굴곡','활발한 움직임']),('호흡',['없음','느림/불규칙','힘차게 울음'])]
            for t,tab in enumerate(st.tabs(['1분','5분'])):
                with tab:
                    vals=[]
                    for i,(label,opts) in enumerate(labels):
                        shared=f'apgar:{ss.field_rev}:{t}:{i}'
                        key=shared+':'+location
                        def sync_apgar(widget_key=key,base=shared,loc=location):
                            val=ss[widget_key]; ss.apgar_saved[base]=val
                            other=base+':'+('priority' if loc=='guide' else 'guide')
                            if other in ss: ss[other]=val
                        val=st.radio(label,[0,1,2],format_func=lambda x,opts=opts:f'{x}점 · {opts[x]}',index=None,key=restore(key,ss.apgar_saved.get(shared)),on_change=sync_apgar)
                        ss.apgar_saved[shared]=val; vals.append(val)
                    score=apgar_total(vals)
                    st.metric('아프가 점수',f'{score} / 10' if score is not None else '— / 10')
            st.caption('가이드북 p.45 / 표준지침 pp.284–285. 심박수 100은 2점으로 명확화.')
    def saved_choice(label,options,k,fmt=None):
        values=ss.field_saved.setdefault('tool_values',{})
        key=restore(f'tool:{ss.field_rev}:{k}',values.get(k))
        val=st.radio(label,options,index=None,format_func=fmt or str,key=key)
        values[k]=val
        return val
    def guide_tools(tool):
        if tool=='apgar': apgar()
        elif tool=='gcs':
            with st.expander('GCS 점수 계산 (선택)',expanded=False):
                labels=[('눈뜨기',{4:'자발적',3:'소리에',2:'압박 자극에',1:'없음'}),('언어',{5:'지남력 정상',4:'혼돈',3:'부적절한 단어',2:'이해 불가 소리',1:'없음'}),('운동',{6:'명령 수행',5:'자극 위치 찾음',4:'정상 굴곡',3:'이상 굴곡',2:'신전',1:'없음'})]
                vals=[saved_choice(label,[*opts,'평가 불가'],'gcs'+str(i),lambda x,o=opts:f'{x}점 · {o[x]}' if x in o else str(x)) for i,(label,opts) in enumerate(labels)]
                st.metric('GCS',str(sum(vals))+' / 15' if all(isinstance(x,int) for x in vals) else '— / 15')
                st.caption('가이드북 pp.3–4 · 평가 불가 시 총점 산출하지 않음')
        elif tool=='stroke':
            with st.expander('CPSS · CSTAT 평가 (선택)',expanded=False):
                a=saved_choice('급성 의식저하로 CPSS 시행 불가?',['예','아니오','모름'],'cp_unable')
                vals=[saved_choice(label,['정상','비정상','평가 불가'],'cp'+str(i)) for i,label in enumerate(['안면마비','팔 위약','언어장애'])]
                st.write('CPSS 양성' if a=='예' or '비정상' in vals else 'CPSS 음성 · 뇌졸중 배제 불가' if a=='아니오' and all(v=='정상' for v in vals) else 'CPSS 평가 미완료')
                st.caption('CSTAT: 4개 항목을 평가합니다.')
                cv=[saved_choice(label,['정상','비정상','평가 불가'],'cs'+str(i)) for i,label in enumerate(['주시편위 (2점)','팔 위약 (1점)','나이/월 지남력 (0.5점)','눈 감기·손 잡고 펴기 (0.5점)'])]
                score=sum(w for v,w in zip(cv,[2,1,.5,.5]) if v=='비정상') if all(v in ('정상','비정상') for v in cv) else None
                st.metric('CSTAT',f'{score:g} / 4' if score is not None else '— / 4')
                if score is not None: st.write('중증도 양성 (2점 이상)' if score>=2 else '중증도 음성 · 뇌졸중 배제 불가')
                st.caption('2023 표준지침 p.251 / 가이드북 p.20')
    def render_guide(mobile_hidden=False):
        st.markdown('<div class="cc-panel-heading cc-right-pane '+('cc-mobile-hidden' if mobile_hidden else '')+'">📖 현장응급처치 길라잡이</div><div class="cc-panel-hint">검색 또는 상황별 분류 · 필요할 때만 사용</div>',unsafe_allow_html=True)
        fs=ss.field_saved
        query=st.text_input('지침 검색',key=restore(f'guide_search:{ss.field_rev}',fs.get('guide_query','')),placeholder='임신, 흉통, 아프가, NTG…')
        fs['guide_query']=query
        st.caption('입력 후 Enter · 빠른 검색')
        def quick_search(value):
            ss[f'guide_search:{ss.field_rev}']=value
            fs['guide_query']=value; fs['guide_name']=None; fs['guide_section']=None
            for old_key in list(ss.keys()):
                if old_key.startswith('guide_pick:'): del ss[old_key]
        for row_no,pair in enumerate([['흉통','뇌졸중','저혈당','임신'],['분만','아프가','NTG','GCS']]):
            for i,(col,word) in enumerate(zip(st.columns(4,gap='small'),pair)):
                col.button(word,key=f'quick_{row_no}_{i}',use_container_width=True,on_click=quick_search,args=(word,))
        # A changed search returns to results instead of displaying a stale selected item.
        if fs.get('guide_last_query')!=query:
            fs['guide_last_query']=query; fs['guide_name']=None; fs['guide_section']=None
        if query.strip():
            results=guide_search(query)
            st.caption(f'검색 결과 {len(results)}개')
        else:
            group=st.selectbox('상황별 분류',list(GUIDE_GROUPS),index=None,placeholder='분류를 선택하세요',key=restore(f'guide_group:{ss.field_rev}',fs.get('guide_group')))
            if fs.get('guide_group')!=group: fs['guide_name']=None; fs['guide_section']=None
            fs['guide_group']=group
            results=GUIDE_GROUPS.get(group,[])
            if not group:
                st.caption(f'{len(GUIDE_CATALOG)}개 지침·평가도구 · 검색어 입력 또는 분류 선택')
        selected=fs.get('guide_name')
        if selected not in results: selected=None; fs['guide_name']=None
        if not selected and results:
            # A compact selector keeps broad search results accessible.
            choice=st.selectbox('관련 지침 선택',results,index=None,placeholder='검색 결과에서 선택하세요',key=restore(f'guide_pick:{ss.field_rev}:{guide_normalize(query)}:{fs.get("guide_group")}',None))
            if choice in results: fs['guide_name']=choice; fs['guide_section']=None; st.rerun()
        elif not results and query.strip():
            st.info('일치하는 지침이 없습니다. 다른 검색어나 상황별 분류를 이용하세요. 위험이 없다는 뜻은 아닙니다.')
        if selected:
            if st.button('← 검색 결과 / 항목 변경',key='guide_back',use_container_width=True):
                fs['guide_name']=None; fs['guide_section']=None
                for key in list(ss.keys()):
                    if key.startswith('guide_pick:'): del ss[key]
                st.rerun()
            entry=GUIDE_CATALOG[selected]; title(selected)
            for pair in [[('warn','🔴 주의·금기'),('eval','🔵 핵심평가')],[('care','🟢 핵심처치'),('equip','🟠 권장장비')]]:
                for col,(key,label) in zip(st.columns(2),pair):
                    if col.button(label,key='menu_'+key,use_container_width=True,type='primary' if fs.get('guide_section')==key else 'secondary'):
                        fs['guide_section']=None if fs.get('guide_section')==key else key; st.rerun()
            section=fs.get('guide_section')
            if section:
                with st.container(border=True):
                    title({'warn':'주의·금기','eval':'핵심평가','care':'핵심처치','equip':'지침 권장장비'}[section])
                    vals=entry[section]
                    if vals: lines(vals,warn=section=='warn')
                    else: st.caption('별도 요약 없음 · 해당 원문 및 관련 항목 참조')
                    if section=='care':
                        st.caption('적응증·금기·자격·직접의료지도 기준 확인')
                        if entry['warn']:
                            with st.expander('처치 전 주의·금기 확인'): lines(entry['warn'],True)
                    if section=='equip': st.caption('지침 기반 제안 · 공식 필수 목록 아님')
            if entry['tool']: guide_tools(entry['tool'])
            st.caption('근거: '+entry['source'])
        st.caption('교육용 요약이며 완전한 처치 지침이 아닙니다. 현행 원문 및 의료지도 우선.')
    st.markdown('<div id="cc-field-top" class="cc-hero"><small>CATCH CATCHING PRO · V4.0.4</small><h1>'+('🎧 119 상황실' if ss.stage!=3 else '🚑 현장 구급태블릿')+'</h1><p>'+('신고 내용을 확인하고 현장에 전달합니다.' if ss.stage!=3 else '출동지령을 먼저 확인하고, 필요하면 길라잡이를 이용하세요.')+'</p></div>',unsafe_allow_html=True)
    st.caption('교육용 시연 · 가상 신고만 입력 · 실제 출동 연동 없음')
    if ss.stage!=3:
        st.button('↻ 새 신고 시작',on_click=reset)
    nav_slot=st.empty()
    # Render navigation at the top after the visible widgets have saved their values.
    # This also preserves edits made immediately before pressing a navigation button.
    if not can_visit(ss.stage,ss.call,ss.issued): ss.stage=0
    stage=ss.stage
    if stage==0:
        st.markdown('<div class="cc-stage-instruction">01 · 신고자가 말한 내용을 그대로 입력하세요.</div>',unsafe_allow_html=True)
        text=st.text_area('신고 내용 입력',key=restore('call_input',ss.call),height=100,placeholder='신고자가 말한 내용을 자유롭게 입력하세요.')
        ss.call=text
        old_rev=ss.draft.get('rev')
        ss.draft=draft_for_text(text,ss.draft)
        if old_rev!=ss.draft['rev']:
            for key in list(ss.keys()):
                if key.startswith(('q:','extra:','mode:','manual:','risks:','note:')): del ss[key]
    else:
        text=ss.call
        ss.draft=draft_for_text(text,ss.draft)
    d=ss.draft; rev=d['rev']
    if stage in (0,1,2):
        if not text.strip():
            st.info('입력 후 바깥을 클릭하면 위험 표현을 분석합니다.')
        else:
            r=scan(text); qs=structured_questions(r)
            answers={qid:d['answers'].get(qid) for qid,_,_ in qs}
            extra=d['extra']
            f=integrate(text,qs,answers,extra)
            if stage==0: st.caption('위치·연락처·의식·정상 호흡 우선 확인 · 출동 지연 금지')
            alerts(f)
            if stage==0:
                if d['answers'] or ss.issued: st.caption('신고 원문을 수정하면 이전 답변과 수동 판단이 초기화됩니다.')
                with st.container(border=True):
                    st.subheader('위험 표현 CATCH')
                    st.markdown('<div class="cc-report">'+highlight(text,r)+'</div>',unsafe_allow_html=True)
                    chips(sorted(r['active']))
                    if not r['active'] and not r['situations']: st.info('포착된 단서 부족 · 위험이 없다는 뜻은 아닙니다.')
                    for name in r['situations']: st.warning(name+' · 현장 주의사항 전달 대상')
                    st.caption('포착된 표현은 확정 진단이 아닙니다.')
            elif stage==1:
                st.markdown('<div class="cc-stage-instruction">02 · 질문에 예·아니오·모름으로 답하세요.</div>',unsafe_allow_html=True)
                with st.expander('01 신고 내용 · 확인됨',expanded=False):
                    st.markdown('<div class="cc-report">'+highlight(text,r)+'</div>',unsafe_allow_html=True)
                    chips(sorted(r['active']))
                    if st.button('신고 내용 수정',key='edit_summary_call_1',use_container_width=True): go(0)
                old_answers=dict(d['answers']); answers=dict(old_answers)
                fold=d.setdefault('q_fold',{})
                opts=['예','아니오','모름']
                changed=False
                for i,(qid,label,cat) in enumerate(qs,1):
                    prev=old_answers.get(qid)
                    opened=fold.get(qid,not bool(prev))
                    status=prev or '미확인'
                    with st.container(border=True):
                        # A real widget, not a decorative HTML accordion. Saved answers survive widget removal.
                        if st.button(('−' if opened else '+')+f'  {i}. {label}  ·  {status}',key=f'foldq_{rev}_{qid}',use_container_width=True):
                            fold[qid]=not opened; changed=True
                        if opened:
                            for j,(col,val) in enumerate(zip(st.columns(3,gap='small'),opts)):
                                if col.button(val,key=f'answer_{rev}_{qid}_{j}',type='primary' if prev==val else 'secondary',use_container_width=True):
                                    answers[qid]=val; fold[qid]=False; changed=True
                d['answers']={qid:answers[qid] for qid,_,_ in qs if answers.get(qid)}
                count=len(d['answers']); n=len(qs)
                st.progress(count/n if n else 0.0)
                st.caption(f'{count}/{n} 확인 · 모름 = 확인 불가 · 긴급 시 질문 생략 가능')
                extra=st.text_area('추가 답변 및 특이사항 (선택)',key=restore(f'extra:{rev}',d['extra']),placeholder='추가로 확인된 내용이 있다면 입력하세요.',height=80)
                d['extra']=extra
                st.caption('종합 분석에 반영 · 최종 판단에서도 수정 가능')
                f=integrate(text,qs,d['answers'],extra)
                for msg in f['urgent']:
                    if msg not in r['urgent']: st.error(msg)
                ss.draft=d
                # Advance once, only when the last unanswered question receives a response.
                # Revisiting an already-completed page must never force the operator out.
                if n and count==n and any(not old_answers.get(qid) for qid,_,_ in qs):
                    go(2)
                if changed: st.rerun()
            else:
                st.markdown('<div class="cc-stage-instruction">03 · 종합 분석을 검토하고 최종 판단하세요.</div>',unsafe_allow_html=True)
                result_slot=st.empty()
                with st.expander('01 신고 내용 · 펼쳐보기',expanded=False):
                    st.markdown('<div class="cc-report">'+highlight(text,r)+'</div>',unsafe_allow_html=True)
                    if st.button('신고 내용 수정',key='edit_summary_call_2',use_container_width=True): go(0)
                count=sum(bool(d['answers'].get(qid)) for qid,_,_ in qs)
                with st.expander(f'02 추가 확인 · {count}/{len(qs)}개 답변',expanded=False):
                    for qid,label,cat in qs:
                        st.write(f'{label} — {d["answers"].get(qid) or "미확인"}')
                    if st.button('추가 질문 수정',key='edit_summary_questions_2',use_container_width=True): go(1)
                with st.container(border=True):
                    st.markdown('**추가 답변 및 특이사항 · 종합 분석에 반영**')
                    extra=st.text_area('추가 답변 및 특이사항 (선택)',key=restore(f'extra:{rev}',d['extra']),placeholder='추가로 확인한 증상, 발생 시점, 기존 질환, 운동력, 정정 내용 등',height=80,label_visibility='collapsed')
                    st.caption('입력 후 바깥 클릭 → 종합 분석 갱신')
                d['extra']=extra
                f=integrate(text,qs,answers,extra)
                for msg in f['urgent']:
                    if msg not in r['urgent']: st.error(msg)
                ai=ai_review(f)
                result_slot.markdown('<div class="cc-review"><div class="cc-kicker">종합 분석 결과</div><div class="cc-title">'+escape(ai[1])+'</div>'+('<div class="cc-diff">함께 감별: '+escape(' · '.join(ai[2]))+'</div>' if ai[2] else '')+'<div class="cc-disclaimer">규칙 기반 분석 · 확정 진단 아님</div></div>',unsafe_allow_html=True)
                if extra.strip():
                    with st.container(border=True):
                        st.markdown('**추가 답변 분석 반영**')
                        if f['extra_new_active']: chips(f['extra_new_active'])
                        if f['extra_new_situations']: chips(f['extra_new_situations'])
                        for item in f['context']:
                            if item['source']=='추가 답변': st.write(item['label']+' · '+item['expression'])
                        if not (f['extra_new_active'] or f['extra_new_situations'] or any(x['source']=='추가 답변' for x in f['context']) or f['conflicts']): st.caption('새로운 규칙 단서 미포착 · 원문은 전달됩니다. 위험 없음 또는 분석 완료를 의미하지 않습니다.')
                for msg in f['context_notes']: st.warning(msg)
                if f['context_questions']:
                    with st.expander('추가로 확인할 내용 · 선택',expanded=False):
                        lines(f['context_questions']); st.caption('출동 또는 긴급 대응을 지연하지 않습니다.')
                for c in f['conflicts']: st.warning('재확인: '+c)
                st.subheader('접보요원 최종 판단')
                with st.container(border=True):
                    mode=st.radio('전달할 판단',list(MODES),format_func=MODES.get,key=restore(f'mode:{rev}',d['mode']),label_visibility='collapsed')
                    d['mode']=mode
                    manual=None
                    if mode=='change':
                        dxopts=[*FIELD,OTHER]
                        prev=d.get('manual_dx')
                        manual=st.selectbox('직접 지정할 추정질환',dxopts,index=None,format_func=dx_label,placeholder='질환 또는 기타를 선택하세요',key=restore(f'manual:{rev}',prev))
                        d['manual_dx']=manual
                    with st.expander('특수상황 직접 추가 (선택)',expanded=bool(d['risks'])):
                        st.caption('여러 상황을 선택할 수 있습니다. 기존 긴급 경고는 유지됩니다.')
                        risks=st.multiselect('추가할 상황',list(SITUATIONS),key=restore(f'risks:{rev}',d['risks']))
                    d['risks']=risks
                    note=st.text_area('접보요원 추가 전달사항 (선택)',key=restore(f'note:{rev}',d['note']),height=80,placeholder='위험이 해소되었거나 전달할 내용이 있다면 입력하세요.')
                    d['note']=note
                    ready=mode!='change' or manual is not None
                    if ready:
                        preview=build_dispatch(f,mode,manual,risks,note)
                        st.caption('최종 전달 판단'); title(preview['final_label'])
                        if risks: chips(risks)
                        for msg in preview['urgent']:
                            if msg not in f['urgent']: st.error(msg)
                    else: st.info('직접 지정할 질환을 선택하거나 판단 보류를 선택하세요.')
                ss.draft=d
                link_banner()
                if st.button('📡 현장 구급태블릿으로 전송',type='primary',use_container_width=True,disabled=not ready,key='send_dispatch'): send(preview)
        ss.draft=d
        nav_footer(stage)
    else:
        r=ss.issued
        st.markdown('<div class="cc-receipt"><small>119 상황실 → 현장 구급태블릿</small><strong>✓ 출동지령 수신 완료 (시연)</strong><small>'+escape(ss.get('dispatch_id','DEMO'))+' · '+escape(ss.get('sent_at','—'))+' KST · 동일 접속 세션</small></div>',unsafe_allow_html=True)
        if ss.get('sent_signature')!=draft_signature(ss.call,ss.draft):
            st.warning('상황실에 아직 전송하지 않은 수정 내용이 있습니다. 아래는 마지막으로 수신한 지령입니다.')
            if st.button('최종 판단으로 이동하여 다시 전송',key='resend_review',use_container_width=True,disabled=not bool(ss.call.strip())): go(2)
        alerts(r)
        guide_open=ss.field_saved.get('guide_open',False)
        left,right=st.columns(2,gap='small')
        if left.button('📟 출동지령',key='field_receipt',type='secondary' if guide_open else 'primary',use_container_width=True):
            if guide_open: ss.field_saved['guide_open']=False; ss.scroll_receipt=uuid4().hex; st.rerun()
        if right.button('📖 응급처치 길라잡이',key='field_guide',type='primary' if guide_open else 'secondary',use_container_width=True):
            if not guide_open: ss.field_saved['guide_open']=True; ss.scroll_receipt=uuid4().hex; st.rerun()
        receipt_col,guide_col=st.columns([1,1],gap='medium')
        with receipt_col:
            st.markdown('<div class="cc-panel-heading cc-left-pane '+('cc-mobile-hidden' if guide_open else '')+'">📟 상황실 전달내용</div>',unsafe_allow_html=True)
            with st.container(border=True):
                summary='<div class="cc-dispatch"><div class="cc-kicker">119 상황실 최종 전달 판단</div><div class="cc-title">'+escape(r['final_label'])+'</div><div class="cc-meta">접보요원: '+escape(MODES[r['decision_mode']])+'</div>'
                if r.get('added'): summary+='<div class="cc-note"><span class="cc-note-label">신고자 추가 답변 및 특이사항</span>'+escape(r['added'])+'</div>'
                if r['operator_note']: summary+='<div class="cc-note"><span class="cc-note-label">접보요원 추가 전달사항</span>'+escape(r['operator_note'])+'</div>'
                summary+='<div class="cc-kicker" style="margin-top:14px">신고 내용</div><div class="cc-report">'+highlight(r.get('original',r['text']),r)+'</div>'
                if r['decision_mode']=='accept' and r['ai_result'][2]: summary+='<div class="cc-meta" style="margin-top:12px">함께 감별: '+escape(' · '.join(r['ai_result'][2]))+'</div>'
                st.markdown(summary+'</div>',unsafe_allow_html=True)
                with st.expander('신고 및 자동 분석 · 추가 확인 기록',expanded=False):
                    st.write('자동 분석: '+r['ai_result'][1])
                    if r['ai_result'][2]: st.caption('함께 감별: '+' · '.join(r['ai_result'][2]))
                    if r['ai_situations']: st.write('자동 포착 상황: '+' · '.join(r['ai_situations']))
                    for item in r.get('context',[]): st.caption(item['source']+' · '+item['label']+' · '+item['expression'])
                    for label,ans in r.get('answers',[]): st.write(f'{label} — {ans}')
                    if r.get('added'): st.write('추가 답변: '+r['added'])
            for msg in r.get('context_notes',[]): st.warning(msg)
            for c in r.get('conflicts',[]): st.warning('재확인: '+c)
            if r['situations']:
                # Presentation-only folding: never hide urgent alerts above or alter the dispatch.
                opened=ss.field_saved.get('priority_open',False)
                folds=ss.field_saved.setdefault('priority_items',{})
                with st.container(border=True):
                    if st.button(('−' if opened else '+')+f"  현장 우선 주의사항 · {len(r['situations'])}개 상황",key='priority_group',use_container_width=True):
                        ss.field_saved['priority_open']=not opened; st.rerun()
                    if not opened:
                        chips(list(r['situations']))
                    else:
                        for i,name in enumerate(r['situations']):
                            items,eq,src=special_details(name)
                            item_open=folds.get(name,len(r['situations'])==1)
                            with st.container(border=True):
                                if st.button(('−' if item_open else '+')+'  '+name,key=f'priority_item_{i}',use_container_width=True):
                                    folds[name]=not item_open; st.rerun()
                                if name in r['manual_risks']: st.caption('접보요원 직접 지정'+(' · 자동 포착에도 포함' if name in r['ai_situations'] else ''))
                                if item_open:
                                    lines(items,warn=True); st.caption(src)
                                    if name=='신생아 관련 상황': apgar('priority')
            equipment=dispatch_equipment(r)
            if equipment:
                with st.container(border=True):
                    eq_open=ss.field_saved.get('equipment_open',False)
                    if st.button(('−' if eq_open else '+')+'  출동 중 지참 권장 장비',key='equipment_group',use_container_width=True):
                        ss.field_saved['equipment_open']=not eq_open; st.rerun()
                    if eq_open:
                        lines(equipment)
                        st.caption('지침 기반 제안 · 공식 필수 목록 아님 · 기본 장비는 기존 절차대로 준비')
                    else:
                        chips(equipment)
                        st.caption('지침 기반 제안 · 공식 필수 목록 아님 · 기본 장비는 기존 절차대로 준비')
        with guide_col:
            render_guide(mobile_hidden=not guide_open)
        back_col,top_col,new_col=st.columns([2,1,1],gap='small')
        if back_col.button('← 상황실 최종 판단으로 돌아가기',use_container_width=True,disabled=not bool(ss.call.strip())): go(2)
        if top_col.button('↑ 맨 위로',key='receipt_top',use_container_width=True):
            ss.scroll_receipt=uuid4().hex; st.rerun()
        new_col.button('↻ 새 신고',key='field_reset',on_click=reset,use_container_width=True)
    steps(stage,nav_slot)
    if ss.get('scroll_receipt'):
        scroll_to_receipt(ss.pop('scroll_receipt'))
    st.caption('임상 정확도 미검증 · 실제 출동·처치 및 개인정보 입력 금지 · 2023 표준지침·가이드북 요약 · 현행 지침 확인 필요')

if __name__=='__main__': main()
