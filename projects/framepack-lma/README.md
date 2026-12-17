# FramePack-LMA

LiftMate Air 시연 영상 제작 과정에서 FramePack-F1을 기반으로 로컬 이미지→영상 생성 환경을 구성한 개인 AI 응용·실습 기록입니다.

## 응용 내용

- Windows·NVIDIA GPU 로컬 실행 환경 구성 시도
- 한국어 동작 설명을 영상 생성용 영어 프롬프트로 변환하는 처리
- 모델 다운로드, GPU 처리, 생성 시간 및 영상 길이 문제 확인

## 공개 코드

[한국어 프롬프트 처리 예시](examples/lma_prompt.py)는 보존된 응용 프로그램에서 발췌한 구성요소입니다. 한국어 입력 여부를 감지하고 번역 모델로 영어 프롬프트를 만드는 함수이며, 단독으로 영상을 생성하는 프로그램은 아닙니다. 한국어 입력은 별도의 PyTorch, Transformers, Hugging Face Hub 및 번역 모델이 필요합니다. API/GPU/번역 품질에 대한 실제 모델 검증은 별도입니다.

## 기반 프로젝트와 출처

- [FramePack](https://github.com/lllyasviel/FramePack), 보존 자료의 기반 커밋: `97fe5dbe06ac1f337ece08935b1076a35eefeeb9`
- [기반 프로젝트 라이선스](UPSTREAM-LICENSE.txt)
- [한국어→영어 번역 모델](https://huggingface.co/Helsinki-NLP/opus-mt-ko-en)

전체 영상 생성 엔진을 직접 구현한 프로젝트가 아닙니다. 공개본은 응용 기록과 예시 코드만 담고 있으며 업스트림 전체 소스, 모델, 생성 영상은 포함하지 않습니다. 장시간 영상 생성 결과·품질은 추가 검증이 필요합니다.

[← 전체 포트폴리오](../../README.md)
