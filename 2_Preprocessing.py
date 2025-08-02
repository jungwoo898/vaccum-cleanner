# -*- coding: utf-8 -*-
"""
Created on Wed Feb 19 04:34:19 2025

@author: tuesv

수집 데이터 전처리
danawa_crawling_result.xlsx
"""

# -*- coding: utf-8 -*-
"""
Created on Thu Feb 20 09:09:29 2025

@author: 오정우
"""
import pandas as pd
data = pd.read_excel('./files/danawa_crawling_result.xlsx')
data.info()

# 1. 상품명 데이터를 회사명과 상품명으로 분리
company_list = []
product_list = []
# 상품명이나 스펙 쪽에 결측치가 있었더라면 이렇게 못 나눔

#일부만 쪼개는 법 탐구!
data['상품명'][:10] # 10개만 따로 확인하고자 만든 코드 print!
title = 'LG전자 코드제로 A9 A978'
info = title.split(' ')
# => Out[10]: ['LG전자', '코드제로', 'A9', 'A978']

info = title.split(' ',1)
# => Out[12]: ['LG전자', '코드제로 A9 A978']

#----------------------------------------------------------------- 실제 코드 회사명과 상품명 분류

company_list = []
product_list = []

for title in data['상품명']:
     title_info = title.split(' ', 1)
     company_name = title_info[0]
     product_name = title_info[1]
     
     company_list.append(company_name)
     product_list.append(product_name)
     
### 2. 스펙 목록 데이터를 분석에 필요한 요소만 추출
### 카테고리, 사용시간, 흡입력
# 테스트 코드
data['스펙 목록'][0]
"""
Out[16]: '핸디/스틱청소기 / 핸디+스틱형 / 무선형 / 전압: 25.2V / 헤파필터 / H12급 / 5단계여과 / 흡입력: 140AW / 흡입력: 22000Pa / 먼지통용량: 0.5L / 충전시간: 3시간30분 / 사용시간: 1시간 / 용량: 2500mAh / 브러쉬: 바닥, 솔형, 틈새, 침구, 연장관 / 거치대 / 무게: 1.5kg / 색상:화이트 / 소비전력: 450W'
한칸 띄고 슬러시로 구별되어 있따
"""
data['스펙 목록'][0].split(' / ')
'''
['핸디/스틱청소기', < =카테고리 명
 '흡입력: 140AW',
 '흡입력: 22000Pa',
 '사용시간: 1시간',
'''
'''
# '스펙 목록에 대한 패턴 분석
카테고리 : 첫번째 항목에 위치
사용시간 : 00분 00시간<= 단위가 다름 but 사용시간 뒤에 있음
흡입력   : 000pa / 000AW <==  흡입력 단위 맞춰줘야


통신 인터넷 TV도 가지고 있다.        
새로운 제품에 대한 가격대 형성할 때 사용
 - 어떤 걸 기준으로 사람들이 사는 지 분석해야
'''
# 카테고리, 사용시간, 흡입력을 저장할 리스트 초기화
category_list = []
use_time_list = []
suction_list = []

# 카테고리 추출
spec_list = data['스펙 목록'][0].split('/')

category = spec_list[0]

# 흡입력 / 사용시간
use_item_spec = ''
suctioon_spec = ''

for spec in spec_list:
    if ' 사용시간' in spec :
        use_time_spec = spec
    elif '흡입력' in spec:
        suction_spec = spec
        
use_time_value = use_time_spec.split(' ')[2].strip()
suction_value = suction_spec.split(' ')[2].strip()

# -----------------------------------------------------------------------------

# 왜 2로 나뉘지..?
for spec_data in data['스펙 목록']:
    # '/' 기준으로 스펙 분리하기
    spec_list = spec_data.split('/')
    
    # 카테고리 추출하기
    category = spec_list[0]
    category_list.append(category)
    
    # 사용 시간, 흡입력 추출
    # => 사용 시간 흡입력 정보가 없는 제품을 위한 변수를 생성
    use_time_value = None # use_time_value = '' none과 뒤에 ''는 다르다 ''는 값이 있는 상태라 NAn 처리가 불가하고 None은 가능하다 #문자열은 None 숫자열은 NAn, 초기값 0 넣어주면 값이 있는 거니까 결측치 처리가 안됨
    suction_value = None
    
    # spec_list의 각 원소에서 사용시간 흡입력 수치 추출
    for spec in spec_list:
        if '사용시간' in spec:
            use_time_value = spec.split(' ')[2].strip()
        if '흡입력' in spec:
            suction_value = spec.split(' ')[2].strip()
    use_time_list.append(use_time_value)
    suction_list.append(suction_value)

### 무선청소기 사용시간 단위 톹일 ####
'''
'시간' 단어가 있으면 
1시간 60분
1. 시간 앞의 숫자를 추출 한 뒤, 60 곱하기 => 분으로 변환
2. 시간 뒤에 분 글자 앞의 숫자를 추출하여 시간에 더하기

시간 단어가 없으면
분 글자 앞의 숫자를 ㅜㅊ출하여 시간에 더하기
예ㅚ처리
'''

# 테스트 코드
times = ["40분", "1시간 20분", "4분", "1시간", "4시간"]

def convert_time_minute(time):
    try:
        if '시간' in time:
            hour = time.split('시간')[0]
            if '분' in time:
                minute = time.split('시간')[-1].split('분')[0]
                                # ["3", "30분"] => ['30']
            else:
                minute = 0 # 분이 없다는 뜻이잖아
        else:
            hour = 0
            minute = time.split('분')[0]
        return int(hour)*60 + int(minute) # 적용해서 돌아오게 됨! return 덕분에
    except:
        return None
    
for time in times:
    time_value = convert_time_minute(time)
    print(time, "=", time_value)
    
    
#----------------------- 실제 코드로 적용
new_use_time_list = []

for time in use_time_list:
    value = convert_time_minute(time)
    new_use_time_list.append(value)    
    
    
### 무선 청소기 흡입력 단위 통일 ####
'''AW : 진공청소기의 전력량 ( AirWatt)
W: 모터의 소비전력단위 (Watt)
PA: 흡입력 단위 (Pascal)

(1W == 1AW == 100PA)
'''
# 흡입력 단위를 통일시키는 함수
def get_suction(value):
    try:
        value = value.upper() #upper() 함수는 문자열을 모두 대문자로 변환
        if "AW" in value or "W" in value:
            result = value.replace("A", "").replace("W","")
            result = int(result.replace(",",""))
        elif "PA" in value:
            result = value.replace("PA","")
            result = int(result.replace(",",""))/100
        else:
            reult:None
        return result
    except:
        return None
'''
대/ 소문자를 통일하기 위해 모든 알파벳 문자를 대문자로 통일
만약 흡입력에 "AW", "W"가 있으면
    1. 흡입력에서 "A"와 "W"를 삭제
    2. "," 글자를 삭제한 후,
    숫자형 데이터로 변환
만약 흡입력에 "PA"가 있으면
1. 흡입력에서 "PA"를 삭제
2. ","를 삭제한 후,                                                # ,있는 경우를 지워준 이유는 1,200PA 로 적힌 경우에 지워야 숫자로 바꿀 수 있잖아
숫자형으로 바꾸고 Watt 단위로 통일하기 위해 100으로 나눔
흡입력 값이 비어 있거나 단위변환 시, 문제가 있으면 예외로 처리
'''

# 흡입력 단위 통일
new_suction_list =[]

for power in suction_list:
    value = get_suction(power)
    new_suction_list.append(value)
    
#------------------  전처리 종료 --------------------#
### 다나와 전처리 결과를 엑셀로 저장 ###

import pandas as pd

pd_data = pd.DataFrame()

pd_data['카테고리'] = category_list
pd_data['회사명'] = company_list
pd_data['제품'] = product_list
pd_data['가격'] = data['가격']
pd_data['사용시간'] = new_use_time_list
pd_data['흡입력'] = new_suction_list

pd_data.count()

print(len(category_list))
print(len(company_list))
print(len(product_list))
print(len(data['가격']))
print(len(new_use_time_list))
print(len(new_suction_list))

# 핸디/ 스틱청소기만 선택

pd_data_final = pd_data[pd_data['카테고리'].isin(['핸디'])]
# 가성비
pd_data_final['가격'].unique()

# 엑셀로 저장
pd_data_final.to_excel('./files/2_danawa_data_final.xlsx')

