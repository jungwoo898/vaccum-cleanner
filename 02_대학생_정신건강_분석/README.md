# 🧠 대학생 정신건강 데이터 분석

대학생들의 정신건강 상태와 관련 요인을 분석하는 프로젝트입니다.

## 📋 프로젝트 개요

- **목적**: 대학생 정신건강 상태와 관련 요인 분석
- **데이터**: Student Mental health.csv
- **분석 대상**: 대학생 101명
- **분석 항목**: 우울증, 불안증, 공황장애 유병률

## 📊 데이터 구조

| 컬럼명 | 설명 | 데이터 타입 |
|--------|------|-------------|
| Timestamp | 응답 시간 | datetime |
| Choose your gender | 성별 | categorical |
| Age | 나이 | numeric |
| What is your course? | 전공 | categorical |
| Your current year of Study | 학년 | categorical |
| What is your CGPA? | 학점 | categorical |
| Marital status | 결혼 상태 | categorical |
| Do you have Depression? | 우울증 여부 | binary |
| Do you have Anxiety? | 불안증 여부 | binary |
| Do you have Panic attack? | 공황장애 여부 | binary |
| Did you seek any specialist for a treatment? | 전문의 상담 여부 | binary |

## 🔍 분석 가능한 주제

### 1. 기본 통계 분석
- 성별별 정신건강 상태 차이
- 나이별 정신건강 상태 분포
- 전공별 정신건강 상태 비교

### 2. 심화 분석
- 학점과 정신건강 상태의 상관관계
- 결혼 상태와 정신건강의 관계
- 전문의 상담률과 정신건강 상태 분석

### 3. 시각화
- 정신건강 상태별 분포 차트
- 전공별 정신건강 상태 히트맵
- 나이별 정신건강 상태 트렌드

## 🚀 분석 예시 코드

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 데이터 로드
data = pd.read_csv('Student Mental health.csv')

# 기본 통계
print("데이터 기본 정보:")
print(data.info())
print("\n기본 통계:")
print(data.describe())

# 성별별 정신건강 상태 분석
gender_mental_health = data.groupby('Choose your gender')[['Do you have Depression?', 'Do you have Anxiety?', 'Do you have Panic attack?']].sum()
print("\n성별별 정신건강 상태:")
print(gender_mental_health)

# 전공별 정신건강 상태 분석
course_mental_health = data.groupby('What is your course?')[['Do you have Depression?', 'Do you have Anxiety?', 'Do you have Panic attack?']].sum()
print("\n전공별 정신건강 상태:")
print(course_mental_health)
```

## 📈 예상 분석 결과

1. **성별 차이**: 여학생의 정신건강 문제 유병률이 더 높을 것으로 예상
2. **전공별 차이**: 공학계열과 인문계열 간 정신건강 상태 차이
3. **학년별 차이**: 고학년일수록 정신건강 문제 증가 추세
4. **상담률**: 정신건강 문제가 있어도 전문의 상담률은 낮을 것으로 예상

## 🛠️ 사용 기술

- **데이터 처리**: pandas, numpy
- **시각화**: matplotlib, seaborn
- **통계 분석**: scipy, statsmodels
- **머신러닝**: scikit-learn (분류 모델)

## 📝 분석 방향

1. **탐색적 데이터 분석(EDA)**
2. **통계적 가설 검정**
3. **시각화 및 인사이트 도출**
4. **예측 모델 개발** (선택사항)

## 💡 활용 방안

1. **대학교**: 학생 정신건강 관리 정책 수립
2. **상담센터**: 타겟별 상담 프로그램 개발
3. **연구**: 대학생 정신건강 관련 연구 자료

---

*이 프로젝트는 교육 목적으로 제작되었습니다.* 