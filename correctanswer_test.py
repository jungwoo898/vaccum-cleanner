# -*- coding: utf-8 -*-
"""
Created on Thu Feb 20 15:01:19 2025

@author: Admin
"""

import numpy as np
#### 데이터 수집####
#### 미세먼지 데이터 #####
dust = pd.read_excel('./dust.xlsx')
dust.shape####

dust.info()

#컬럼의 이름을 영문으로 변경 # 미세먼지 다루는 사람은 전문 기호가 있잖아 그러니까 변경
dust.rename(columns={
    '날짜': 'date',
    '아황산가스': 'so2',
    '일산화탄소': 'co',
    '오존': 'o3',
    '이산화질소': 'no2'
}, inplace=True)

# 날씨 데이터에서 년도-월-일만 추출
# '2021-01-01 01' => '2021-01-01'
dust['date']=dust['date'].str[:11]

# 날짜 칼럼의 자료형을 날짜형으로 변환.
# date   744 non-null     object => datetime64[ns]
dust['date'] = pd.to_datetime(dust['date'])

# 날짜 컬럼에서 년도, 월, 일을 추출하여 각각 새로운 컬럼으로 추가
# 후, 여러 년도로 분석 시 필요할 수도 있기 때문에
dust['year'] = dust['date'].dt.year
dust['month'] = dust['date'].dt.month
dust['day'] = dust['date'].dt.day

# 새롭게 추가된 컬럼 순서 재정렬
dust = dust[['date', 'year', 'month', 'day', 'so2', 'co', 'o3', 'no2', 'PM10', 'PM2.5']]


## 데이터 전처리 ###
# 각 컬럼별(변수) 결측치(null) 수 확인
dust.isnull().sum()

# 시계열 분석이므로 null값을 이전 시간의 값으로 바꿔줌
# 결측값을 앞 방향 혹은 뒷 방향으로 변경
dust = dust.fillna(method='pad')

# 이전 값이 없는 경우 혼자 nan은 20으로 채워줌
dust.fillna(20,inplace=True)

dust['month'] = dust['month'].astype(int)

####### 날씨 데이터 ####
file_path = './weather.xlsx'
weather = pd.read_excel(file_path)
weather.info()

### 데이터 가공 ###
# 분석에 필요 없는 칼람 제거 drop #nan 없애는건 dropna고 그냥 없애는 건 drop이고
weather.drop('지점', axis=1, inplace=True)
weather.drop('지점명', axis=1, inplace=True)

# 특수 기호가 포함된 컬럼명을 변경
weather.columns = ['date', 'temp', 'wind', 'rain', 'humid'] # 한꺼번에 모두다 바꿀 때 쓰는 컬럼, 특정 컬럼명만 변경할 때는 이렇게 쓰면 안됨

#미세먼지데이터와 동일한 타입을 위해
# 컬럼 일부 데이터(시간) 제거한 후,
weather['date'] = pd.to_datetime(weather['date']).dt.date
# 데이터 타입 변경
weather['date'] = weather['date'].astype('datetime64[ns]')
#결측값 확인 # 결합하고 나면 항상 확인하렴
weather.isnull().sum()
"""
기상청에서는 0.1 단위로 강수량을 측정
0.1 이하로 비가 내리면 0으로 표시
따라서 좀 더 세부적인 값을 측정하기 위해
"""

weather['rain'] = weather['rain'].replace([0], 0.01)
weather['rain'].value_counts()

## 데이터 병합###

"""
미세먼지 데이터와 날씨 데이터를 병합하기 위해 두 데이터 프레임의 차원을 파악
"""
dust.shape # (744, 10)

weather.shape # (743, 5)
"""
미세먼지 데이터와 날씨 데이터의
공통적인 내용이 아닌 행을 제거
"""
dust.drop(index=743, inplace=True)



df=pd.merge(dust, weather, on='date') #그래서 공통기반을 만들어야하는거야 알간?
          
# 데이터 분석 및 시각화 ###
# 미세먼지 데이터와 날씨 데이터의 모든 요소별 상관관계 확인
df.corr()
"""

상관계수

양의 상관관계
0.7 ~ 1.0 : 강한 양의 상관관계
0.3 ~ 0.7 : 뚜렷한 양의 상관관계
0.1 ~ 0.3 : 약한 양의 상관관계

관련 없음 : -0.1 ~ 0.1

음의 상관관계
-0.7 ~ -1.0 : 강한 음의 상관관계
-0.3 ~ -0.7 : 뚜렷한 음의 상관관계
-0.1 ~ -0.3 : 약한 음의 상관관계
"""

corr = df.corr()
corr['PM10'].sort_values(ascending=False)

# 히스토그램으로 시각화
df.hist(bins=50, figsize = (20,15))
plt.show()
# but 서로 간의 관계를 보기 힘들다

# 막대 그래프로 시각화 : 일별 미세먼지 평균 현황
import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize = (15,10))
sns.barplot(x ='day', y='PM10', data = df, palette = 'Set1')
plt.xticks()
plt.show()

# 히트맵 그래프로 시각화: 각 변수간의 상관관계
plt.figure(figsize=(15,12))
sns. heatmap(data=corr, annot=True, fmt ='.2f', cmap='hot')
plt.show()

'''
분석 쪽의 시각화는 무슨 결론이 항상 나와줘야한다 아래처럼
pm10, pm2.5, no2, co : 이들은 모두 대기 오염물질로써 관련성을 지니고 있다.
오존과 바람 간의 관계에 있어 약한 관련성
'''

# 산점도 그래프로 시각화: 온도와 미세먼지의 상관관계
plt.figure(figsize=(15,10))
x=df['temp']
y=df['PM10']

plt.plot(x, y, marker = 'o', linestyle = 'none', alpha =0.5)

plt.title('temp - pm10')
plt.xlabel('temp')
plt.ylabel('pm10')
plt.show()
"""
상관관계 계수도 0.18로 작았고 산점도에서 기온이 높으면 특이값이 더 튀어오르긴 했지만 오히려 온도가 엄청 높았을 때는 그런 뚜렷한 경향을 보이지 않았다
"""

# 산점도 그래프로 시각화2: #미세먼지와 초미세먼지의 상관관계
plt.figure(figsize = (15,10))
x = df['PM10']
y = df['PM2.5']
plt.plot(x,y, marker = 'o', linestyle = 'none', color = 'brown', alpha = 0.5)
plt.title('p,2.5 - pm10')
plt.xlabel('pm10')
plt.ylabel('pm2.5')
plt.show()

'''
미세먼지와 초미세먼지는 강한 관계성
미세먼지 중 대기오염과 관련된 변수들은 서로 관련성이 있다
일산화 탄소와 이산화 질소 또한 강한 관계성을 보였다
오존과 바람은 약한 관계성
기온과 미세먼지는 무관하다
'''



