# -*- coding: utf-8 -*-
"""
Created on Thu Feb 20 16:27:17 2025

@author: Admin
7개 엑셀파일 병합
"""

import numpy as np
import pandas as pd
import matplotlib as plt
import seaborn as sns
import time

# 엑셀 불러오기
"""
건강 → HW (Health & Wellness)
경제 → EC (Economy)
관계 및 사회참여 → SP (Social Participation)
교육 → ED (Education)
삶의 만족도 → SW (Subjective Well-being)
안전 → SF (Safety)
여가 → LE (Leisure)
환경 → EN (Environment)
"""
HW = pd.read_excel('./대한민국행복지도_건강.xlsx')
HW = HW.rename(columns = {'평균':'건강'})
HW = HW[['시도','건강']]

SP = pd.read_excel('./대한민국행복지도_관계및사회참여.xlsx')
SP = SP.rename(columns = {'평균':'사회참여'})
SP = SP[['시도','사회참여']]

EC = pd.read_excel('./대한민국행복지도_경제.xlsx')
EC = EC.rename(columns = {'평균':'경제'})
EC = EC[['시도','경제']]

ED = pd.read_excel('./대한민국행복지도_교육.xlsx')
ED = ED.rename(columns = {'평균':'교육'})
ED = ED[['시도','교육']]

SW = pd.read_excel('./대한민국행복지도_삶의만족도.xlsx')
SW = SW.rename(columns = {'삶의 만족도':'만족도'})
SW = SW[['시도','만족도']]

SF = pd.read_excel('./대한민국행복지도_안전.xlsx')
SF = SF.rename(columns = {'평균':'안전'})
SF = SF[['시도','안전']]

LE = pd.read_excel('./대한민국행복지도_여가.xlsx')
LE = LE.rename(columns = {'평균':'여가'})
LE = LE[['시도','여가']]

EN = pd.read_excel('./대한민국행복지도_환경.xlsx')
EN = EN.rename(columns = {'평균':'환경'})
EN = EN[['시도','환경']]

a = [SP,EC,ED,SW,SF,LE,EN]

FUN = pd.merge(left = SP,right = EC, on = '시도')
FUN1 = pd.merge(left = FUN,right = ED, on = '시도')

    time.sleep(2)
FUN.to_excel('./FUN.xlsx')
# 전처리
    # 평균, 도 만 살리고 지우기
FUN['시도'].head()

# 도 기준으로  병합하기



# 시각화


# 시도별 행복 지수 요소별 시각화




# 행복 지수 요소별 각각 시각화 : 막대 그래프 (서브풀롯 반드시 사용)

# 행복 지수 요소간의 상관관계 시각화: 히트맵
