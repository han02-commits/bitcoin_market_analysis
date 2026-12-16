# 데이터 출처 및 수집 방법 (Data Sources)

## 1. 데이터 수집 개요

- 분석 대상: 비트코인(BTC)
- 분석 기준일: 2026-12-14
- 가격 기준: USD
- 시계열 시간 기준: UTC
- 데이터 저장 형식: CSV
- 원본 데이터 저장 경로: data/raw/
- 원본 데이터셋 수: 12개

## 2. 데이터 출처 요약

| 데이터 | 제공처 | 수집 방법 | 행 수 |
|---|---|---|---:|
| 시간별 가격 | Bitstamp | REST API | 60,960 |
| 일별 시장 및 온체인 | Coin Metrics | Community API | 5,714 |
| 보유 주소 | Algoros, Coin Metrics | JSON, API | 5,714 |
| 공포·탐욕 지수 | Alternative.me | API | 3,235 |
| 반감기 | Mempool.space | 직접 조사 | 4 |
| 주요 시장 사건 | 공식 기관 및 공개 자료 | 직접 조사 | 37 |
| 현물 ETF | Secret Satoshis | 공개 CSV | 8,123 |
| Strategy | Satoshi Gazette, SEC 공시 | 공개 CSV | 219 |
| 상장기업 | BitcoinTreasuries.net | 보고서 조사 | 24 |
| 비상장기업 | Parallax Ventures, BitcoinTreasuries.net | 보고서 조사 | 18 |
| 정부 보유량 | Crypto.com Research, BitcoinTreasuries.net, BitcoinHub | 직접 조사 | 8 |
| 국가별 보유량 | BitcoinHub | 직접 조사 | 14 |


## 3. 데이터별 상세 출처

### 3-1. Bitstamp 시간별 가격 데이터

- 제공처: Bitstamp
- 사이트: https://www.bitstamp.net/
- 수집 방식: REST API
- 수집 대상: BTC/USD
- 수집 기간: 2020-01-01 ~ 2026-12-14
- 수집 주기: 1시간
- 수집 지표: 시가, 고가, 저가, 종가, 거래량
- 저장 파일: btc_bitstamp_hourly_raw.csv

유의사항:
- Bitstamp 개별 거래소의 가격 및 거래량 데이터이다.
- 전체 거래소의 가격과 거래량을 의미하지 않는다.


### 3-2. Coin Metrics 일별 시장 및 온체인 데이터

- 제공처: Coin Metrics
- 사이트: https://coinmetrics.io/
- API: https://community-api.coinmetrics.io/v4/timeseries/asset-metrics
- 수집 방식: Community REST API
- 수집 기간: 2011-04-24 ~ 2026-12-14
- 수집 주기: 일별
- 저장 파일: btc_coinmetrics_daily_raw.csv

주요 수집 지표:

- 비트코인 가격 및 시가총액
- 현물 거래량
- MVRV 비율
- 현재 공급량 및 신규 발행량
- 거래소 유입량 및 유출량
- 거래소 보유량
- 활성 주소 수
- 트랜잭션 수
- 해시레이트

유의사항:
- 거래소 관련 지표는 제공처의 주소 식별 및 집계 기준에 의존한다.
- 활성 주소 수는 실제 이용자 수와 동일하지 않다.


### 3-3. 비트코인 보유 주소 데이터

#### Algoros

- 사이트: https://algoros.ai/
- 데이터 예시: https://algoros.ai/data/addresses-0-01-btc.json
- 수집 방식: 공개 JSON 데이터 요청
- 수집 기간: 2011-08-18 ~ 2026-12-14
- 수집 주기: 일별
- 수집 지표: 0.01, 0.1, 1, 10, 100 BTC 이상 보유 주소 수

#### Coin Metrics

- 사이트: https://coinmetrics.io/
- 수집 방식: Community API
- 수집 기간: 2011-04-24 ~ 2026-12-14
- 수집 지표: 전체 잔액 보유 주소 수(AdrBalCnt)

- 통합 저장 파일: btc_address_daily_raw.csv

유의사항:
- 두 제공처의 수집 시작일이 서로 다르다.
- 보유 주소 수는 개인 지갑 수 및 실제 투자자 수와 동일하지 않다.
- 보유 수량 기준별 주소 수는 누적 개수이다.


### 3-4. 공포·탐욕 지수 데이터

- 제공처: Alternative.me
- 사이트: https://alternative.me/crypto/fear-and-greed-index/
- API: https://api.alternative.me/fng/
- 수집 방식: REST API
- 수집 기간: 2018-02-01 ~ 2026-12-14
- 수집 주기: 일별
- 수집 지표: 공포·탐욕 지수 및 시장 심리 분류
- 저장 파일: btc_fear_greed_daily_raw.csv

유의사항:
- 지수는 0~100 범위의 시장 심리 지표이다.
- 수집 기간 중 누락된 날짜가 존재한다.
- 누락된 관측값을 임의로 보간하지 않는다.


### 3-5. 비트코인 반감기 데이터

- 제공처: Mempool.space
- 사이트: https://mempool.space/
- 수집 방식: 블록체인 기록 직접 조사
- 수집 대상: 1~4차 반감기
- 저장 파일: btc_halving_events.csv

수집 지표:

- 반감기 차수
- 반감기 발생일 및 발생 일시
- 블록 높이
- 이전 보상 시대 이후 경과 일수
- 반감기 이전 및 이후 채굴 보상

유의사항:
- 반감기 발생 일시는 UTC 기준으로 기록한다.
- 블록별 출처 URL을 데이터에 별도로 기록한다.
- 아직 발생하지 않은 5차 반감기는 제외한다.


### 3-6. 주요 시장 사건 데이터

- 제공처: 공식 기관 발표, 기업 공시 및 공개 자료
- 수집 방식: 직접 조사
- 수집 기간: 2013-12-05 ~ 2026-12-02
- 저장 파일: btc_market_events_raw.csv

수집 대상:

- 시장 위기
- 규제
- 금융권 편입
- 기업 도입
- 국가 도입

유의사항:
- 사건별 원본 출처는 source_name 및 source_url 컬럼에 기록한다.
- 사건 발생일, 발표일 및 시행일을 구분한다.
- 정확한 발생 시각을 확인할 수 없는 경우 임의로 입력하지 않는다.
- 사건의 선정 과정에는 연구자의 판단이 반영된다.


### 3-7. 미국 현물 ETF 보유량 데이터

- 제공처: Secret Satoshis
- 사이트: https://charts.secretsatoshis.com/
- 데이터: https://secretsatoshis.github.io/Bitcoin-Report-Library/csv/etf_daily.csv
- 수집 방식: 공개 CSV 요청
- 수집 기간: 2024-01-11 ~ 2026-12-14
- 수집 대상: 미국 현물 ETF 12종
- 수집 지표: ETF별 BTC 보유량, 순자산, 자금 유출입
- 저장 파일: btc_etf_holdings_daily_raw.csv

유의사항:
- 운용사 제공 데이터와 재구성된 데이터가 혼합되어 있다.
- 보유량 산출 방식은 btc_source 컬럼에 기록되어 있다.
- ETF 거래일과 비트코인 거래일은 서로 다르다.
- 관측값이 존재하지 않는 날짜를 보유량 0으로 해석하지 않는다.


### 3-8. Strategy 비트코인 보유량 데이터

- 제공처: Satoshi Gazette
- 사이트: https://satoshigazette.org/data/downloads
- 데이터: https://satoshigazette.org/data/downloads/sg-strategy-filings.csv
- 원본 출처: 미국 SEC 기업 공시
- 수집 방식: 공개 CSV 요청
- 보유량 기준 기간: 2020-09-30 ~ 2026-12-13
- 최종 공시 기준일: 2026-12-14
- 수집 주기: 기업 공시 발생 시
- 저장 파일: btc_strategy_holdings_raw.csv

유의사항:
- 보유량 기준일과 공시일을 구분한다.
- 정정 공시 및 동일 기준일의 복수 공시가 존재할 수 있다.
- 공시 원문 URL을 데이터에 보존한다.
- Strategy 보유량은 상장기업 전체 보유량에 포함되므로 중복 합산하지 않는다.


### 3-9. 상장기업 비트코인 보유량 데이터

- 제공처: BitcoinTreasuries.net
- 사이트: https://bitcointreasuries.net/
- 수집 방식: 공개 보고서 직접 조사
- 수집 기간: 2020-09-30 ~ 2026-06-30
- 수집 주기: 분기별
- 수집 지표: 상장기업 전체 BTC 보유량
- 저장 파일: btc_corporate_holdings_quarterly_raw.csv

유의사항:
- 보고서별 반올림된 수치 및 추정치가 포함될 수 있다.
- 관측치별 원본 출처 URL을 기록한다.


### 3-10. 비상장기업 비트코인 보유량 데이터

- 제공처:
  - Parallax Ventures
  - BitcoinTreasuries.net
- 주요 자료: BTC and Crypto Market Outlook 2025 및 보유량 관련 보고서
- 수집 방식: 공개 보고서 직접 조사
- 수집 기간: 2022-03-31 ~ 2026-09-21
- 수집 주기: 분기별 및 비정기
- 수집 지표: 비상장기업 BTC 보유량
- 저장 파일: btc_private_holdings_raw.csv

유의사항:
- 2025년 4월 집계 기준 변경 전후 데이터를 구분한다.
- 서로 다른 집계 기준을 하나의 연속된 시계열로 해석하지 않는다.
- 관측치별 출처 및 집계 유형을 데이터에 기록한다.


### 3-11. 정부 비트코인 보유량 데이터

- 제공처:
  - Crypto.com Research
  - BitcoinTreasuries.net
  - BitcoinHub
- 수집 방식: 공개 보고서 및 보유량 자료 직접 조사
- 수집 기간: 2024-12-17 ~ 2026-12-14
- 수집 주기: 비정기
- 수집 지표: 정부 비트코인 보유량
- 저장 파일: btc_government_holdings_raw.csv

유의사항:
- 압수, 매입 및 채굴 등 다양한 취득 방식이 포함된다.
- 공식 국가 준비자산과 동일한 개념이 아니다.
- 관측 시점과 집계 범위의 차이가 존재한다.


### 3-12. 국가별 비트코인 보유량 데이터

- 제공처: BitcoinHub
- 사이트: https://bitcoinhub.asia/holders/countries
- 원본 집계: BitcoinTreasuries.net
- 수집 방식: 공개 자료 직접 조사
- 관측 기준일: 2026-12-14
- 수집 대상: 국가 및 국가 관련 보유량 집계 대상 14개
- 저장 파일: btc_government_country_raw.csv

수집 지표:

- 국가명
- BTC 보유량
- 비트코인 취득 방식
- 정부 보유량 집계 포함 여부
- 관측 기준일
- 출처

유의사항:
- 공개 자료 및 추정치를 기반으로 작성된 데이터이다.
- 개인 보유 자산은 정부 보유량 집계에서 제외한다.
- 보유량이 0인 관측 대상은 국가별 보유량 시각화에서 제외한다.


## 4. 데이터 관리 원칙

- 수집한 원본 데이터는 별도로 보존한다.
- 원본, 정제 및 통합 데이터를 구분하여 관리한다.
- 데이터별 수집 기간과 관측 주기의 차이를 기록한다.
- 확인할 수 없는 관측값을 임의로 생성하지 않는다.
- 주요 시장 사건 및 보유량 자료의 원본 출처를 기록한다.
- 분석 기준일 이후의 데이터는 이번 프로젝트에서 제외한다.


## 5. 데이터 이용 및 라이선스

본 프로젝트는 교육 및 포트폴리오 제작을 목적으로 진행하였다.

각 데이터의 저작권 및 이용 조건은 해당 데이터 제공처의
정책에 따른다.

공개적으로 열람 가능한 데이터가 반드시 자유롭게
재배포할 수 있는 데이터를 의미하지는 않는다.

GitHub 공개 전 데이터 제공처별 이용약관 및 재배포
허용 범위를 확인하며, 재배포가 제한되는 경우 원본
데이터 대신 수집 코드 및 출처를 제공한다.