# Bitcoin Market Analysis

## 비트코인 시장 구조 및 장기 변화 분석

비트코인의 반감기 사이클, 가격 변동 폭, 제도권 편입,
보유 구조 및 주요 시장 사건을 중심으로 장기적인 시장 변화를 분석한 프로젝트입니다.

![비트코인 장기 가격 변화](figures/01_bitcoin_price_history.png)


## 웹 대시보드 (Live Dashboard)

[Bitcoin Market Analysis Dashboard](https://bitcoin-market-analysis-han02.streamlit.app)


## 1. 프로젝트 개요

| 항목 | 내용 |
|---|---|
| 개발자 | 최한영 |
| 분석 대상 | Bitcoin (BTC) |
| 분석 기간 | 2011-04-24 ~ 2026-12-14 |
| 가격 기준 | USD |
| 원본 데이터셋 | 12개 |
| 원본 데이터 행 수 | 84,070행 |
| 통합 데이터셋 | 4개 |
| 시각화 결과 | 15개 |
| 프로젝트 유형 | 개인 데이터 분석 프로젝트 |

## 2. 프로젝트 목적

- 반감기 사이클별 가격 변화 패턴 비교
- 시장 성장에 따른 가격 변동 폭 및 최대 낙폭 변화 확인
- 금융기관, 기업 및 국가의 비트코인 보유 구조 분석
- 보유 주소 분포 및 온체인 거래 활동 변화 확인
- 주요 시장 사건 전후 가격 변화 비교
- 향후 시장 이상 징후 탐지 및 예측을 위한 데이터 기반 구축

## 3. 사용 기술 (Tech Stack)

| 구분 | 사용 기술 |
|---|---|
| 프로그래밍 언어 | Python |
| 데이터 수집 | Requests, REST API, JSON, CSV |
| 데이터 처리 | Pandas, NumPy |
| 데이터 시각화 | Matplotlib |
| 개발 환경 | Jupyter Notebook |
| 버전 관리 | Git, GitHub |
| 웹 대시보드 | Streamlit |
| 서비스 배포 | Streamlit Community Cloud |

## 4. 프로젝트 진행 과정

1. 프로젝트 기획 및 가설 설정
2. API 및 공개 자료 기반 데이터 수집
3. 데이터 품질 검증 및 전처리
4. 시각화 목적별 데이터 통합
5. 파생변수 생성
6. 데이터 시각화
7. 결과 해석 및 문서 작성

## 5. 주요 분석 결과

### 5-1. 반감기별 최대 상승률 및 최대 낙폭

![반감기별 상승률 및 낙폭](figures/05_halving_return_drawdown.png)

동일한 경과일을 기준으로 비교했을 때,
반감기가 반복될수록 최대 상승률과 최대 낙폭의 절대 크기가
감소하는 경향이 관찰되었습니다.

### 5-2. 제도권 편입과 보유 구조 변화

![보유 주체별 보유 비중](figures/07_institutional_holdings.png)

미국 현물 ETF 및 상장기업의 비트코인 보유 비중은
장기적으로 증가하는 모습을 보였습니다.

### 5-3. ETF 출시 전후 가격 변동 폭

| 구분 | 평균 절대 수익률 |
|---|---:|
| ETF 출시 이전 365일 | 1.59% |
| ETF 출시 이후 365일 | 2.00% |

초기 가설과 달리 ETF 출시 이후 비교 기간의 가격 변동 폭은
증가하였습니다.

### 5-4. 비트코인 보유 주소 변화

![비트코인 보유 주소 변화](figures/10_bitcoin_address_distribution.png)

잔액을 보유한 주소 수가 장기적으로 증가하였으며,
보유 수량 구간별 구성에도 변화가 나타났습니다.

### 5-5. 주요 시장 사건별 가격 변화

![사건 유형별 누적 수익률](figures/15_event_cumulative_return.png)

시장 위기, 규제, 금융권 편입, 기업 및 국가 도입 사건별로
서로 다른 가격 변화 양상이 관찰되었습니다.

자세한 분석 결과는 [결과 보고서](docs/analysis_report.md)에서
확인할 수 있습니다.

## 6. 프로젝트 폴더 구조

```text
bitcoin_market_analysis/
├── README.md
├── app.py                 # Streamlit 대시보드 실행
├── requirements.txt       # 라이브러리 및 버전 관리
├── .gitignore             # Git 관리 제외 설정
├── .streamlit/
│   └── config.toml        # 대시보드 테마 설정
├── data/
│   ├── raw/               # 원본 데이터
│   ├── processed/         # 정제 데이터
│   └── integrated/        # 통합 데이터
├── notebooks/             # 데이터 수집, 전처리, 통합 및 시각화
├── figures/               # 시각화 이미지
└── docs/
    ├── analysis_report.md
    ├── data_sources.md
    └── data_dictionary.md
```

※ data/ 폴더는 데이터 제공처의 이용 및 재배포 조건을 고려하여 GitHub 업로드 대상에서 제외하였습니다.
## 7. 노트북 구성

| 번호 | 노트북 | 주요 내용 |
|---|---|---|
| 01 | bitstamp_collection | 시간별 가격 데이터 수집 |
| 02 | coinmetrics_collection | 일별 시장 및 온체인 데이터 수집 |
| 03 | address_collection | 보유 주소 데이터 수집 |
| 04 | sentiment_collection | 공포·탐욕 지수 수집 |
| 05 | event_collection | 반감기 및 주요 시장 사건 수집 |
| 06 | institutional_holdings_collection | ETF, 기업 및 국가 보유량 수집 |
| 07 | data_preprocessing | 데이터 전처리 및 품질 검증 |
| 08 | data_integration | 시각화용 데이터 통합 및 파생변수 생성 |
| 09 | data_visualization | 데이터 시각화 및 결과 비교 |

## 8. 프로젝트 문서

- [결과 보고서 (Analysis Report)](docs/analysis_report.md)
- [데이터 출처 (Data Sources)](docs/data_sources.md)
- [데이터 정의서 (Data Dictionary)](docs/data_dictionary.md)

## 9. 분석 한계

- 반감기 사이클의 관측 횟수가 제한적입니다.
- 데이터 제공처별 수집 기간 및 집계 기준에 차이가 있습니다.
- 일부 보유량 데이터에는 추정치가 포함되어 있습니다.
- 주소 수는 실제 개인 지갑 및 투자자 수와 동일하지 않습니다.
- 시각화 결과만으로 인과관계를 검증할 수 없습니다.

## 10. 프로젝트 진행 현황 및 향후 계획

### Mini Project 1–2 (통합) — Python 기반 데이터 분석 및 시각화 대시보드 구현

미니프로젝트 1과 2의 학습 내용을 하나의 프로젝트로 통합하여,
데이터 수집부터 웹 대시보드 배포까지 전체 과정을 구현하였습니다.

- [x] 프로젝트 기획 및 가설 설정
- [x] API 및 공개 자료 기반 데이터 수집
- [x] 데이터 전처리 및 품질 검증
- [x] 데이터 통합 및 파생변수 생성
- [x] 데이터 시각화
- [x] 분석 보고서 및 데이터 문서 작성
- [x] GitHub 기반 버전 관리
- [x] 시각화 대시보드 제작 및 웹 배포

### Mini Project 3 — 통계 분석 및 AI 모델링 (예정)

- [ ] 탐색적 데이터 분석 (EDA)
- [ ] 통계적 가설 검정
- [ ] 시장 이상 징후 탐지
- [ ] 머신러닝 및 딥러닝 기반 예측
- [ ] 모델 성능 평가 및 검증
- [ ] 문서형 데이터 RAG 활용
- [ ] 기존 대시보드 고도화

## 11. 데이터 이용 안내

본 프로젝트는 교육 및 데이터 분석 포트폴리오 제작을 목적으로
진행하였습니다.

데이터의 이용 및 재배포 조건은 각 데이터 제공처의 정책에 따릅니다.
본 프로젝트의 분석 결과는 투자 권유를 목적으로 하지 않습니다.