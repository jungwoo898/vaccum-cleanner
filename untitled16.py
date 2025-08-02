# -*- coding: utf-8 -*-
"""
Created on Thu Feb 20 17:49:41 2025

@author: Admin
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import time

# 엑셀 파일 불러오기 및 컬럼명 변경
HW = pd.read_excel('./대한민국행복지도_건강.xlsx')
HW = HW.rename(columns = {'평균':'건강'})
HW = HW[['시도','건강']].drop_duplicates().sort_values(by='시도')

SP = pd.read_excel('./대한민국행복지도_관계및사회참여.xlsx')
SP = SP.rename(columns = {'평균':'사회참여'})
SP = SP[['시도','사회참여']].drop_duplicates().sort_values(by='시도')

EC = pd.read_excel('./대한민국행복지도_경제.xlsx')
EC = EC.rename(columns = {'평균':'경제'})
EC = EC[['시도','경제']].drop_duplicates().sort_values(by='시도')

ED = pd.read_excel('./대한민국행복지도_교육.xlsx')
ED = ED.rename(columns = {'평균':'교육'})
ED = ED[['시도','교육']].drop_duplicates().sort_values(by='시도')

SW = pd.read_excel('./대한민국행복지도_삶의만족도.xlsx')
SW = SW.rename(columns = {'삶의 만족도':'만족도'})
SW = SW[['시도','만족도']].drop_duplicates().sort_values(by='시도')

SF = pd.read_excel('./대한민국행복지도_안전.xlsx')
SF = SF.rename(columns = {'평균':'안전'})
SF = SF[['시도','안전']].drop_duplicates().sort_values(by='시도')

LE = pd.read_excel('./대한민국행복지도_여가.xlsx')
LE = LE.rename(columns = {'평균':'여가'})
LE = LE[['시도','여가']].drop_duplicates().sort_values(by='시도')

EN = pd.read_excel('./대한민국행복지도_환경.xlsx')
EN = EN.rename(columns = {'평균':'환경'})
EN = EN[['시도','환경']].drop_duplicates().sort_values(by='시도')

# 데이터프레임 병합
df_list = [HW, SP, EC, ED, SW, SF, LE, EN]

# 순차적으로 병합
FUN = df_list[0]
for df in df_list[1:]:
    FUN = pd.merge(FUN, df, on='시도', how='inner')

# NaN 처리
FUN = FUN.dropna()

# 엑셀 파일 저장
FUN.to_excel('./FUN.xlsx', index=False)

# 데이터 확인
print(FUN.head())

# 시각화 - 막대 그래프 (시도별 평균)
FUN.set_index('시도').plot(kind='bar', figsize=(15,8))
plt.title('시도별 행복 지수 요소')
plt.xlabel('시도')
plt.ylabel('평균 점수')
plt.legend(title='요소')
plt.xticks(rotation=45)
plt.grid(True)
plt.show()

# 상관관계 시각화 - 히트맵
plt.figure(figsize=(10, 8))
sns.heatmap(FUN.corr(), annot=True, cmap='coolwarm', vmin=-1, vmax=1)
plt.title('행복 지수 요소간 상관관계')
plt.show()
