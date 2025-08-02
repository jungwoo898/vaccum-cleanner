# -*- coding: utf-8 -*-
"""
Created on Thu Feb 20 18:28:14 2025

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
HW = HW[['시도','건강']].drop_duplicates().sort_values(by='시도').reset_index(drop=True)

SP = pd.read_excel('./대한민국행복지도_관계및사회참여.xlsx')
SP = SP.rename(columns = {'평균':'사회참여'})
SP = SP[['시도','사회참여']].drop_duplicates().sort_values(by='시도').reset_index(drop=True)

EC = pd.read_excel('./대한민국행복지도_경제.xlsx')
EC = EC.rename(columns = {'평균':'경제'})
EC = EC[['시도','경제']].drop_duplicates().sort_values(by='시도').reset_index(drop=True)

ED = pd.read_excel('./대한민국행복지도_교육.xlsx')
ED = ED.rename(columns = {'평균':'교육'})
ED = ED[['시도','교육']].drop_duplicates().sort_values(by='시도').reset_index(drop=True)

SW = pd.read_excel('./대한민국행복지도_삶의만족도.xlsx')
SW = SW.rename(columns = {'삶의 만족도':'만족도'})
SW = SW[['시도','만족도']].drop_duplicates().sort_values(by='시도').reset_index(drop=True)

SF = pd.read_excel('./대한민국행복지도_안전.xlsx')
SF = SF.rename(columns = {'평균':'안전'})
SF = SF[['시도','안전']].drop_duplicates().sort_values(by='시도').reset_index(drop=True)

LE = pd.read_excel('./대한민국행복지도_여가.xlsx')
LE = LE.rename(columns = {'평균':'여가'})
LE = LE[['시도','여가']].drop_duplicates().sort_values(by='시도').reset_index(drop=True)

EN = pd.read_excel('./대한민국행복지도_환경.xlsx')
EN = EN.rename(columns = {'평균':'환경'})
EN = EN[['시도','환경']].drop_duplicates().sort_values(by='시도').reset_index(drop=True)

# 데이터프레임 리스트 생성
df_list = [HW, SP, EC, ED, SW, SF, LE, EN]

# concat으로 병합
FUN = pd.concat(df_list, axis=1)

# 중복된 '시도' 열 제거
FUN = FUN.loc[:,~FUN.columns.duplicated()]

# NaN 처리
FUN = FUN.dropna()

# 엑셀 파일 저장
FUN.to_excel('./FUN_concat.xlsx', index=False)

# 데이터 확인
print(FUN.head())

FUN.isna().sum()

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


# 시각화 - 막대 그래프 (시도별 평균)
FUN.set_index('시도').plot(kind='kde', figsize=(30,5))
plt.title('시도별 행복 지수 요소')
plt.xlabel('시도')
plt.ylabel('평균 점수')
plt.legend(title='요소')
plt.xticks(rotation=45)
plt.grid(True)
plt.show()

# 상관관계 시각화 - 히트맵
FUN.head()
FUN2 = FUN.drop(columns = '시도')
plt.figure(figsize=(10, 8))
sns.heatmap(FUN.corr(), annot=True, cmap='coolwarm', vmin=-1, vmax=1)
plt.title('행복 지수 요소간 상관관계')
plt.show()

# 데이터 불러오기
FUN = pd.read_excel('./FUN_concat.xlsx')

# 인덱스 설정 (시도별 분석을 위해)
FUN.set_index('시도', inplace=True)

FUN.groupby('시도').agg(sum())
# -----------------------
# 1. 시도별 행복 지수 요소별 시각화 (선 그래프)
# -----------------------
plt.figure(figsize=(15, 5))
for column in FUN.columns:
    plt.plot(FUN.index,FUN[column], marker='o', label=column)

plt.title('시도별 행복 지수 요소별 시각화')
plt.xlabel('시도')
plt.ylabel('지수')
plt.legend(title='행복 지수 요소', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.xticks(rotation=45)
plt.grid(True)
plt.show()

# -----------------------
# 2. 행복 지수 요소별 각각 시각화 (막대 그래프 - 서브플롯)
# -----------------------
# 서브플롯 설정
fig, axs = plt.subplots(nrows=4, ncols=2, figsize=(20, 20))
axs = axs.flatten()  # 2차원 배열을 1차원으로 변경

# 컬럼 순서대로 그래프 그리기
for i, column in enumerate(FUN.columns):
    axs[i].bar(FUN.index, FUN[column], color='skyblue')
    axs[i].set_title(column)
    axs[i].set_xlabel('시도')
    axs[i].set_ylabel('지수')
    axs[i].tick_params(axis='x', rotation=45)
    axs[i].grid(True)

plt.tight_layout()
plt.show()

# -----------------------
# 3. 행복 지수 요소간의 상관관계 시각화 (히트맵)
# -----------------------
plt.figure(figsize=(10, 8))
correlation_matrix = FUN.corr()
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', vmin=-1, vmax=1)
plt.title('행복 지수 요소간 상관관계')
plt.show()