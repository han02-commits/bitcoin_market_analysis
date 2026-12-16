# 데이터 컬럼 정의서 (Data Dictionary)

## 1. 데이터셋 구성

| 파일명 | 행 수 | 컬럼 수 | 기준 키 |
|---|---:|---:|---|
| btc_market_daily.csv | 5,714 | 32 | date |
| btc_halving_cycles.csv | 5,130 | 13 | date |
| btc_event_impact.csv | 2,239 | 14 | event_id, date |
| btc_institutional_holdings.csv | 977 | 14 | holding_type, date |
| btc_government_country_clean.csv | 14 | 7 | country, date |

- 통합 데이터 저장 경로: data/integrated/
- 국가별 정제 데이터 저장 경로: data/processed/


## 2. 비트코인 일별 시장 데이터

### btc_market_daily.csv

- 관측 주기: 일별
- 분석 기간: 2011-04-24 ~ 2026-12-14
- 활용 목적: 시장 가격, 온체인 활동, 주소 수 및 시장 심리 분석

| 컬럼명 | 설명 | 단위 |
|---|---|---|
| date | 관측 날짜 | YYYY-MM-DD |
| active_addresses | 활성 비트코인 주소 수 | 개 |
| mvrv | 실현가치 대비 시장가치 비율(시장가치 / 실현가치) | 배 |
| market_cap_usd | 비트코인 시가총액 | USD |
| exchange_inflow_btc | 거래소 유입량 | BTC |
| exchange_outflow_btc | 거래소 유출량 | BTC |
| hash_rate | 비트코인 네트워크 해시레이트 | 제공처 원자료 단위 |
| issuance_btc | 일일 신규 비트코인 발행량 | BTC |
| price_usd | 일별 비트코인 가격 | USD |
| current_supply_btc | 현재 비트코인 공급량 | BTC |
| exchange_supply_btc | 거래소 보유 비트코인 수량 | BTC |
| transaction_count | 일별 온체인 거래 건수 | 건 |
| reported_spot_volume_usd | 집계된 현물 거래량 | USD |
| address_total | 전체 잔액 보유 주소 수 | 개 |
| address_001 | 0.01 BTC 이상 보유 주소 수 | 개 |
| address_01 | 0.1 BTC 이상 보유 주소 수 | 개 |
| address_1 | 1 BTC 이상 보유 주소 수 | 개 |
| address_10 | 10 BTC 이상 보유 주소 수 | 개 |
| address_100 | 100 BTC 이상 보유 주소 수 | 개 |
| fear_greed_index | 공포·탐욕 지수 | 0~100 |
| fear_greed_classification | 시장 심리 분류 | 범주 |
| year | 관측 연도 | 연도 |
| daily_return_pct | 일별 가격 수익률 | % |
| daily_abs_return_pct | 일별 절대 수익률 | % |
| avg_abs_return_30d_pct | 최근 30일 평균 절대 수익률 | % |
| running_high_usd | 분석 시작일부터의 누적 최고 가격 | USD |
| drawdown_pct | 누적 최고 가격 대비 하락률 | % |
| address_001_share_pct | 전체 잔액 보유 주소 중 0.01 BTC 이상 비중 | % |
| address_01_share_pct | 전체 잔액 보유 주소 중 0.1 BTC 이상 비중 | % |
| address_1_share_pct | 전체 잔액 보유 주소 중 1 BTC 이상 비중 | % |
| address_10_share_pct | 전체 잔액 보유 주소 중 10 BTC 이상 비중 | % |
| address_100_share_pct | 전체 잔액 보유 주소 중 100 BTC 이상 비중 | % |

### 주요 파생변수 계산 기준

- 일별 수익률 = (당일 가격 / 전일 가격 - 1) × 100
- 일별 절대 수익률 = 일별 수익률의 절댓값
- 30일 평균 절대 수익률 = 최근 30개 일별 절대 수익률의 평균
- 누적 최고 가격 = 분석 시작일부터 해당일까지의 최고 가격
- 고점 대비 하락률 = (현재 가격 / 누적 최고 가격 - 1) × 100
- 보유 주소 비중 = 해당 기준 이상 보유 주소 수 / 전체 잔액 보유 주소 수 × 100

### 유의사항

- 보유 수량 기준별 주소 수는 누적 개수이므로 중복될 수 있다.
- 주소 수는 실제 개인 지갑 수 또는 투자자 수와 동일하지 않다.
- 데이터 수집 시작일의 차이에 따른 결측치는 유지한다.
- 이동평균 계산에 필요한 초기 관측값이 부족한 구간은 결측치로 유지한다.
- 평균 절대 수익률은 표준편차 기반 변동성과 구분한다.
- 해시레이트는 원자료 값을 유지하며 시각화에서는 지수화하여 사용한다.


## 3. 반감기 사이클 데이터

### btc_halving_cycles.csv

- 관측 주기: 일별
- 분석 대상: 1~4차 반감기
- 활용 목적: 반감기별 가격 변화 및 시장 심리 비교

| 컬럼명 | 설명 | 단위 |
|---|---|---|
| date | 관측 날짜 | YYYY-MM-DD |
| price_usd | 비트코인 가격 | USD |
| fear_greed_index | 공포·탐욕 지수 | 0~100 |
| fear_greed_classification | 시장 심리 분류 | 범주 |
| halving_number | 반감기 차수 | 1~4 |
| halving_date | 해당 반감기 발생일 | YYYY-MM-DD |
| cycle_complete | 반감기 사이클 종료 여부 | Boolean |
| days_since_halving | 반감기 이후 경과일 | 일 |
| base_price_usd | 해당 반감기 당일 가격 | USD |
| indexed_price | 반감기 당일 가격을 100으로 설정한 가격 지수 | 지수 |
| return_from_halving_pct | 반감기 당일 대비 누적 수익률 | % |
| cycle_running_high_usd | 해당 사이클 내 누적 최고 가격 | USD |
| cycle_drawdown_pct | 해당 사이클 내 고점 대비 하락률 | % |

### 주요 파생변수 계산 기준

- 경과일 = 관측 날짜 - 반감기 발생일
- 가격 지수 = 현재 가격 / 반감기 당일 가격 × 100
- 누적 수익률 = 가격 지수 - 100
- 사이클 내 고점 대비 하락률 = (현재 가격 / 사이클 내 누적 최고 가격 - 1) × 100

### 유의사항

- 반감기 당일은 경과일 0으로 설정한다.
- 현재 사이클은 다음 반감기 발생 전일까지로 구분한다.
- 4차 반감기는 수집 종료일 기준 미완료 상태이다.
- 사이클 간 동일 기간 비교 시 경과일 0~968일 구간을 사용한다.


## 4. 주요 시장 사건 전후 데이터

### btc_event_impact.csv

- 관측 주기: 일별
- 분석 대상: 주요 시장 사건 37개
- 분석 범위: 사건 발생 전후 30일
- 활용 목적: 사건별 가격 및 가격 변동 폭 비교

| 컬럼명 | 설명 | 단위 |
|---|---|---|
| date | 가격 관측 날짜 | YYYY-MM-DD |
| price_usd | 비트코인 가격 | USD |
| daily_return_pct | 일별 가격 수익률 | % |
| daily_abs_return_pct | 일별 절대 수익률 | % |
| event_id | 사건 고유 식별자 | 문자열 |
| event_name | 사건명 | 문자열 |
| event_category | 사건 유형 | 범주 |
| analysis_date | 일별 분석 기준일 | YYYY-MM-DD |
| analysis_date_basis | 분석 기준일 산출 방식 | 범주 |
| date_type | 사건 날짜의 성격 | 범주 |
| days_from_event | 사건 기준일 대비 경과일 | 일 |
| base_price_usd | 사건 기준일 전일 가격 | USD |
| indexed_price | 사건 전일 가격을 100으로 설정한 가격 지수 | 지수 |
| return_from_event_pct | 사건 전일 대비 누적 수익률 | % |

### 사건 유형

| 값 | 의미 |
|---|---|
| market_crisis | 시장 위기 |
| regulation | 규제 |
| financial_adoption | 금융권 편입 |
| corporate_adoption | 기업 도입 |
| government_adoption | 국가 도입 |

### 분석 기준일 산출 방식

| 값 | 의미 |
|---|---|
| utc_datetime | 확인된 UTC 발생 일시를 날짜로 변환 |
| reported_date | 정확한 발생 시각이 없어 보고된 날짜 사용 |

### 주요 파생변수 계산 기준

- 사건 경과일 = 관측 날짜 - 사건 분석 기준일
- 가격 지수 = 현재 가격 / 사건 전일 가격 × 100
- 사건 전일 대비 누적 수익률 = 가격 지수 - 100

### 유의사항

- 사건 기준일은 경과일 0으로 설정한다.
- 사건 전일의 누적 수익률은 0%이다.
- 사건의 분석 구간은 서로 중복될 수 있다.
- 전후 30일 비교 시 전체 관측 기간을 확보한 사건만 사용한다.
- 사건 전후 가격 변화가 해당 사건에 의해 발생했다고 단정하지 않는다.


## 5. 제도권 비트코인 보유량 데이터

### btc_institutional_holdings.csv

- 관측 주기: 일별, 기업 공시, 분기별 및 비정기
- 분석 기간: 2020-09-30 ~ 2026-12-14
- 활용 목적: 보유 주체별 비트코인 보유 비중 변화 비교

| 컬럼명 | 설명 | 단위 |
|---|---|---|
| date | 보유량 관측 기준일 | YYYY-MM-DD |
| btc_held | 비트코인 보유량 | BTC |
| fund_count | 해당 날짜에 집계된 ETF 종류 수 | 개 |
| holding_type | 비트코인 보유 주체 유형 | 범주 |
| filed_on | Strategy 공시일 | YYYY-MM-DD |
| approximate | 근삿값 여부 | Boolean |
| source_name | 데이터 제공처 | 문자열 |
| source_url | 원본 자료 주소 | URL |
| series_group | 비상장기업 집계 기준 구분 | 범주 |
| date_type | 보유량 관측 기준일의 유형 | 범주 |
| current_supply_btc | 해당 날짜의 전체 비트코인 공급량 | BTC |
| price_usd | 해당 날짜의 비트코인 가격 | USD |
| holding_share_pct | 전체 공급량 대비 보유 비중 | % |
| holding_value_usd | 보유 비트코인의 달러 환산 가치 | USD |

### 보유 주체 유형

| 값 | 의미 |
|---|---|
| us_spot_etf | 미국 현물 ETF |
| strategy | Strategy |
| public_companies | 전체 상장기업 |
| private_companies | 비상장기업 |
| government | 정부 관련 보유량 |

### 비상장기업 집계 기준

| 값 | 의미 |
|---|---|
| before_reclassification | 집계 기준 변경 이전 |
| after_reclassification | 집계 기준 변경 이후 |

### 주요 파생변수 계산 기준

- 보유 비중 = 비트코인 보유량 / 전체 비트코인 공급량 × 100
- 달러 환산 가치 = 비트코인 보유량 × 해당 날짜의 비트코인 가격

### 유의사항

- ETF별 보유량은 날짜별로 합산하여 사용한다.
- Strategy는 상장기업 전체 보유량에 포함된다.
- 보유 주체별 관측 주기와 집계 기준은 서로 다르다.
- 보유 주체에 해당하지 않는 컬럼의 결측치는 유지한다.
- 정부 보유량 시계열에는 일부 개인 보유 자산을 포함한 원본 집계가 사용될 수 있다.
- 서로 다른 유형의 보유량을 단순 합산하지 않는다.
- 보유량 기준일과 실제 공시일을 구분한다.


## 6. 국가별 비트코인 보유량 데이터

### btc_government_country_clean.csv

- 관측 기준일: 2026-12-14
- 활용 목적: 국가별 비트코인 보유량 비교
- 저장 경로: data/processed/

| 컬럼명 | 설명 | 단위 |
|---|---|---|
| country | 국가명 또는 집계 대상 지역명 | 문자열 |
| btc_held | 비트코인 보유량 | BTC |
| acquisition_type | 비트코인 취득 방식 | 범주 |
| include_in_government_total | 정부 보유량 집계 포함 여부 | Boolean |
| date | 보유량 관측 기준일 | YYYY-MM-DD |
| source_name | 데이터 제공처 | 문자열 |
| source_url | 원본 자료 주소 | URL |

### 주요 취득 방식

| 값 | 의미 |
|---|---|
| purchase | 직접 매입 |
| seizure | 압수 |
| seizure_forfeiture | 압수 및 몰수 |
| reported_seizure | 보고된 압수 자산 |
| mining | 채굴 |
| mining_investment | 채굴 투자 |
| personal_holdings | 개인 보유 자산 |
| unknown | 취득 방식 미확인 |

### 유의사항

- 정부 보유량 집계에 포함되지 않는 자료는 시각화에서 제외한다.
- 보유량이 0인 관측 대상은 시각화에서 제외한다.
- 추정 보유량과 압수 자산이 포함되어 있다.
- 공식 국가 준비자산과 구분한다.


## 7. 공통 데이터 처리 기준

- 가격 및 화폐 가치: USD
- 비트코인 수량: BTC
- 비율 및 수익률: %
- 시간 기준: 정확한 발생 일시는 UTC
- 날짜 기준: YYYY-MM-DD
- 결측치: 관측값 없음 또는 해당 항목 없음
- Boolean: True 또는 False

CSV는 자료형 정보를 별도로 저장하지 않으므로
데이터를 불러올 때 날짜 및 수치 자료형을
분석 목적에 맞게 변환한다.