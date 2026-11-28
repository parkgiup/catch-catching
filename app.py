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
    if any(p in s for p in ['아기가울지','아기가안울','애기가안울','애기가울지','아기가숨을안','신생아무호흡']): urgent.append('신생아 호흡 즉시 확인 및 신생아 소생 절차 준비.')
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
    patterns=[x['expression'] for x in r['findings'] if x['status'] in ('현재','불확실','시점 확인 필요')]+[p for hits in r['situations'].values() for p in hits]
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

def main():
    import streamlit as st
    st.set_page_config(page_title='캐치캐칭 PRO',page_icon='🚑',layout='centered')
    st.markdown('''<style>.block-container{max-width:780px;padding-top:2rem;padding-bottom:2rem} h1{font-size:1.85rem!important} h2{font-size:1.35rem!important} h3{font-size:1.15rem!important} .stButton button{min-height:48px;font-weight:700} mark{background:#ffe1a0;color:#6b3000;font-weight:800;padding:2px;border-radius:3px} .report{border:1px solid #8291a4;border-radius:12px;padding:16px;line-height:1.8;font-size:1.12rem;overflow-wrap:anywhere} [data-testid="stCheckbox"] label{min-height:40px} </style>''',unsafe_allow_html=True)
    st.title('CATCH CATCHING PRO')
    st.caption('신고 속 숨겨진 위험을 발견하다 · V3.2 교육용 시제품')
    for k,v in {'case':0,'initial':None,'final':None,'issued':None,'call':''}.items():
        if k not in st.session_state: st.session_state[k]=v
    ss=st.session_state
    def reset():
        for k in list(ss.keys()): del ss[k]
    st.button('새 신고 / 초기화',on_click=reset)
    t1,t2=st.tabs(['📞 상황실','🚑 구급대'])
    def checklist(items,prefix):
        for i,item in enumerate(items): st.checkbox(item,key=f'{ss.case}-{prefix}-{item}')
    def risks(r):
        for msg in r['urgent']: st.error(msg)
        for name in r['situations']: st.warning(name+' · 현장 주의사항 확인')
    def field_risks(r,prefix):
        for name in r['situations']:
            st.subheader('⚠ '+name); checklist(SITUATIONS[name][2],prefix+name); st.caption(SITUATIONS[name][4])
    with t1:
        st.caption('가상 신고만 입력 · 위치·연락처·의식·정상 호흡 우선 확인')
        text=st.text_area('119 신고 내용',key='call',placeholder='신고 내용을 입력하세요.',height=110)
        if st.button('신고 내용 분석',type='primary',use_container_width=True,disabled=not text.strip()):
            ss.case+=1; ss.initial=scan(text); ss.final=None; ss.issued=None
        r=ss.initial
        if r and r['text']!=text: st.warning('신고 내용이 변경되었습니다. 다시 분석하세요.'); r=None
        if r:
            risks(r)
            st.subheader('위험 표현 CATCH')
            st.markdown('<div class="report">'+highlight(text,r)+'</div>',unsafe_allow_html=True)
            if not r['active'] and not r['situations']: st.caption('등록된 단서 부족 · 중증질환 배제 불가')
            if r['situations']:
                with st.expander('현장 주의사항 미리보기',expanded=True):
                    for name in r['situations']:
                        st.write('**'+name+'**'); st.write('\n'.join('• '+x for x in SITUATIONS[name][2]))
            if st.button('초기 지령 전달 (시연)',use_container_width=True): ss.issued=dict(r,added='',result=None); st.success('구급대 탭에 초기 정보 표출')
            st.caption('추가 질문·종합 분석 때문에 실제 출동을 지연하지 않습니다.')
            st.subheader('추가 확인 질문'); st.caption('체크는 질문 시행 여부이며 증상 유무가 아닙니다.')
            checklist(question_list(r),'question')
            added=st.text_area('추가 답변',key=f'added-{ss.case}',placeholder='신고자의 추가 답변을 입력하세요.',height=100)
            if st.button('종합 분석',type='primary',use_container_width=True,disabled=not added.strip()):
                rr=scan(text+'\n'+added); rr['added']=added; rr['result']=conclusion(rr); ss.final=rr
            f=ss.final
            if f and f['added']==added:
                st.subheader('종합 분석 결과'); risks(f)
                st.markdown('<div class="report">'+highlight(added,f)+'</div>',unsafe_allow_html=True)
                key,title,diffs=f['result']; st.markdown('### '+title)
                st.caption('우선 감별 안내 · 확정 진단 아님')
                if diffs: st.write('함께 감별: '+ ' · '.join(diffs))
                if st.button('종합 지령 전달 (시연)',type='primary',use_container_width=True): ss.issued=f; st.success('구급대 탭에 종합 정보 표출')
    with t2:
        st.subheader('현장 구급태블릿')
        r=ss.issued
        if not r: st.info('상황실에서 시연 지령을 전달하면 이곳에 표시됩니다.')
        else:
            st.caption('동일 접속 세션 내 시연 · 실제 상황실 연동 없음')
            for msg in r['urgent']: st.error(msg)
            field_risks(r,'field')
            st.subheader('출동지령'); st.write(r['text'])
            if r['result']: st.write('**상황실 분석:** '+r['result'][1])
            equipment=[]
            for name in r['situations']: equipment+=SITUATIONS[name][3]
            a=r['active']
            if a & NEURO: equipment+=PROTOCOL_DATA[STROKE]['equipment']
            if a & CARD: equipment+=PROTOCOL_DATA[ACS]['equipment']
            if '고온 노출' in a: equipment+=PROTOCOL_DATA[HEAT]['equipment']
            if '저혈당 단서' in a: equipment+=PROTOCOL_DATA[HYPO]['equipment']
            st.subheader('출동 중 권장 장비'); checklist(list(dict.fromkeys(equipment or ['기본 평가·응급처치 장비'])),'equipment'); st.caption('교육용 권장 목록 · 공식 필수장비 목록 아님')
            st.subheader('현장 평가 후 추정질환 선택')
            k=st.selectbox('구급대원 판단',['선택하지 않음',*PROTOCOL_DATA,'기타 / 분석 범위 외'],key=f'dx-{ss.case}')
            if k in PROTOCOL_DATA:
                p=PROTOCOL_DATA[k]
                for field,label in [('assessment','환자평가'),('care','응급처치 참고'),('caution','주의사항·금기'),('equipment','질환별 권장 장비')]:
                    with st.expander(label,expanded=field=='assessment'):
                        if field=='equipment': checklist(p[field],'dx-'+k)
                        else: st.write('\n'.join('• '+x for x in p[field]))
                st.caption(p['source'].split(';')[0]+' · 현행 지침 및 의료지도 확인')
    st.divider(); st.caption('규칙 기반 개념검증(PoC) · 임상 정확도 미검증 · 실제 신고·출동·처치에 사용하지 않음 · 개인정보 입력 금지')