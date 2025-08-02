# -*- coding: utf-8 -*-
"""
Created on Thu Feb 20 12:49:36 2025

@author: 오정우
강남, 2021년 1월 한달간 데이터

1.데이터 전처리
    - 기온 변수 일치 시킴 replace
    - 하루평균기온 ,평균 풍속평균 오존, 하루평균 미세먼지, 하루평균 초미세먼지 농도 구함
2. 데이터 그룹화

3. 통합된 데이터 활용하여 plot 그래프 제작
꺾은선 그래프로 비교
 -> x축 이름 변경

시계열 데이터라 평균이나 이런거 제해야하긴 하는데 상관분석 하든가.. 그거 어떻게 하더라?


 scatter로도 할 수도 있을듯?
"""
import pandas as pd
import seaborn as sns
import datetime

# 데이터 전처리
# 기온 변수 일치 시킴 replace
dust = pd.read_excel('./dust.xlsx')
weather = pd.read_excel('./weather.xlsx')

dust.info()
"""
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 744 entries, 0 to 743
Data columns (total 7 columns):
 #   Column  Non-Null Count  Dtype  
---  ------  --------------  -----  
 0   날짜      744 non-null    object 
 1   아황산가스   740 non-null    float64
 2   일산화탄소   740 non-null    float64
 3   오존      740 non-null    float64
 4   이산화질소   740 non-null    float64
 5   PM10    725 non-null    float64
 6   PM2.5   739 non-null    float64
dtypes: float64(6), object(1)
memory usage: 40.8+ KB
"""

weather.info()
"""
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 743 entries, 0 to 742
Data columns (total 7 columns):
 #   Column   Non-Null Count  Dtype         
---  ------   --------------  -----         
 0   지점       743 non-null    int64         
 1   지점명      743 non-null    object        
 2   일시       743 non-null    datetime64[ns]
 3   기온(°C)   743 non-null    float64       
 4   풍속(m/s)  743 non-null    float64       
 5   강수량(mm)  743 non-null    float64       
 6   습도(%)    743 non-null    float64       
dtypes: datetime64[ns](1), float64(4), int64(1), object(1)
memory usage: 40.8+ KB
"""
dust.columns('일시')
dust = dust.replace('날짜','일시')
# 날짜 통일
weather['일시'] = weather['일시'].astype(str).str.replace(':00:00', '')
# 통합 셀 제작
df = pd.concat([weather, dust],axis=1)
df.fillna(0)

# 평균 대치값 계산
df.info()
new_df = df.dropna()


new_df['PM10'].mean()
df['PM10'] = df['PM10'].fillna(33.31629834254144)
df.isna().sum()

new_df['PM2.5'].mean()
df['PM2.5'] = df['PM2.5'].fillna(21.78038674033149)

day = df['날짜'].astype(str)
post = df['PM10']
mini_post = df['PM2.5']

import matplotlib.pyplot as plt

plt.figure(figsize =(15,5))
df.index = df.index.astype(datetime)
plt.fill_between(x= df.index, y1= 0, y2= df['PM10'], color = '#003399', alpha = 1, label = 'PM10')

plt.fill_between(x=df.index, y1=0, y2= mini_post, color = '#001169', alpha = 0.6, label = 'PM2.5')
plt.xticks( ['21-01-01', '21-01-04', '21-01-07', '21-01-10', '21-01-13', '21-01-16', '21-01-19','21-01-22', '21-01-25', '21-01-28',  '21-01-31'])

plt.legend()
plt.xlabel('date')
plt.ylabel('dust')
plt.suptitle('PM10 / PM2.5')
plt.title('')
plt.show()


pd.DataFrame(data = post, index = df['일시'], columns = 'PM10')


df.index = weather2['일시']

weather2 = pd.read_excel('./weather.xlsx')
