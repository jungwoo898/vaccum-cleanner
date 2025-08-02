# -*- coding: utf-8 -*-
"""
Created on Wed Feb 19 04:34:37 2025

@author: tuesv

전처리 끝난 데이터 시각화 및 분석
danawa_data_final.xlsx
"""

### 무선청소기 모델별 비교 분석 ###
import pandas as pd
danawa_data = pd.read_excel('./danawa_data_final.xlsx')

# 흡입력 기준 정렬 : 평균
price_mean_value = danawa_data['가격'].mean()
suction_mean_value = danawa_data['흡입력'].mean()
use_time_mean_value = danawa_data['사용시간'].mean()

#가성비 좋은 제품 탐색
condition_data = danawa_data[
                                (danawa_data['가격'] <= price_mean_value) &
                                (danawa_data['흡입력'] >= suction_mean_value) &
                                ( danawa_data['사용시간'] >= use_time_mean_value)] # &는 그리고 의 뜻


from matplotlib import font_manager, rc
import platform

if platform.system() == 'Windows':
    path = 'c:/Windows/Fonts/malgun.ttf'
    font_name = font_manager.FontProperties(fname=path).get_name()
    rc('font', family=font_name)
elif platform.system() == 'Darwin':
    rc('font', family='AppleGothic')
else:
    print('Check your OS system')
    # -----------------------  여기까지 시각화 준비작업 -------------------------

condition_data.info()
# 결측값 없애기
chart_data = danawa_data.dropna(axis=0)

# 평균을 기준으로 4사분면 선 그리고자 함 (끝으로 다다르려면 max도 구해야지)
#   흡입력, 사용시간 최대, 최소
suction_max_value = chart_data['흡입력'].max()
suction_mean_value = chart_data['흡입력'].mean()

use_time_max_value =chart_data['사용시간'].max()
use_time_mean_value = chart_data['사용시간'].mean()

# 청소기 성능 시각화
import seaborn as sns
import matplotlib.pyplot as plt
plt.figure(figsize =(20, 10))
plt.title("청소기 성능")
sns.scatterplot(x = '흡입력', y = '사용시간',
                size = '가격',
                hue = chart_data['회사명'],
                data = chart_data,
                sizes = (10, 1000),
                legend = False)

# 4사분면 선 그리기
plt.plot([0, suction_max_value],
         [use_time_mean_value, use_time_mean_value],
         'r--',
         lw = 1)
"""
x 좌표: [0, suction_max_value] → 즉, 흡입력이 0에서 최댓값까지 증가하는 범위에서
y 좌표: [use_time_mean_value, use_time_mean_value] → **사용시간 평균값(y축 기준 동일한 높이)**으로 가로선을 그림
'r--': 빨간색(red) 점선(--) 스타일
lw=1: 선의 두께를 1로 설정
"""

plt.plot([suction_mean_value, suction_mean_value], [0, use_time_max_value],'r--', lw = 1) 
            # 흡입력 입장에서 0, y 갑 최댓값 까지 쭉 이어지는 세로선 그려주고() 
"""
x 좌표: [suction_mean_value, suction_mean_value] → **흡입력 평균값(x축 기준 동일한 위치)**으로 세로선을 그림
y 좌표: [0, use_time_max_value] → 즉, 사용시간이 0에서 최댓값까지 증가하는 범위
'r--': 빨간색 점선 스타일
lw=1: 선의 두께 1
"""

plt.show()

# 산점도라는 애는 x와 y에 일치하는 값에 원 그려주는 것

#인기 제품의 데이터 시각화
chart_data_selected = chart_data[:20]

suction_max_value = chart_data['흡입력'].max()
suction_mean_value = chart_data['흡입력'].mean()

use_time_max_value =chart_data['사용시간'].max()
use_time_mean_value = chart_data['사용시간'].mean()

plt. figure(figsize=(20, 10))
plt.title("무선 핸디 청소기 TOP20")

palette = sns.color_palette("tab10") 

sns.scatterplot(x = '흡입력', y = '사용시간',
                size = '가격',
                hue = chart_data['회사명'],
                data = chart_data_selected,
                sizes = (10, 1000),
                legend = False, palette= palette)

plt.plot([0, suction_max_value],
         [use_time_mean_value, use_time_mean_value],
         'r--',
         lw = 1)

plt.plot([suction_mean_value, suction_mean_value], [0, use_time_max_value],'r--', lw = 1) 


for index, row in chart_data_selected.iterrows():
    x = row['흡입력']
    y = row['사용시간']
    s = row['제품'].split(' ')[0]
    plt.text(x, y, s, size=20)
    
plt.show()