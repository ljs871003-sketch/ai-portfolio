MemorySong AI v0.1 — Windows용 개발판
====================================
1. ZIP 압축을 풀고 Python 3.11 또는 3.12를 설치합니다.
   https://www.python.org/downloads/windows/
   설치 시 Add Python to PATH를 체크합니다.
2. start.bat을 더블클릭합니다. 첫 실행은 인터넷으로 필요한 패키지를 설치합니다.
3. 브라우저에서 http://127.0.0.1:8765 를 엽니다. 자동으로 열린 창에서 오류가 나면 새로 고침하세요.
4. 사연을 입력하고 가사 초안을 만든 뒤 직접 편집할 수 있습니다.
5. 종료하려면 실행 중인 검은 콘솔 창에서 Ctrl+C를 누릅니다.

음악 엔진 연결 (별도 설치 필요)
--------------------------------
ACE-Step 1.5 공식 프로젝트:
https://github.com/ACE-Step/ACE-Step-1.5
공식 설치 설명:
https://github.com/ACE-Step/ACE-Step-1.5/blob/main/docs/en/INSTALL.md
공식 Windows 배포판을 설치하고 제공되는 start_api_server.bat을 실행합니다.
기본 API 주소는 http://127.0.0.1:8001 입니다.
첫 실행 시 모델 가중치 다운로드 및 GPU 설정이 필요할 수 있습니다.
MemorySong의 새로 고침 버튼으로 연결 상태를 확인하세요.
처음에는 30초 음원을 시험한 뒤 길이를 늘리는 것을 권장합니다.
API 명세: https://github.com/ACE-Step/ACE-Step-1.5/blob/main/docs/en/API.md

가사 AI 연결 (선택, 로컬 실행)
------------------------------
https://ollama.com/download/windows 에서 Ollama 설치 후 PowerShell에서:
  ollama pull qwen3:4b
Ollama를 실행한 상태에서 MemorySong의 새로 고침 버튼을 누릅니다.
모델이 없거나 가사 생성이 실패하면 템플릿 초안을 표시합니다.
템플릿은 AI 생성 결과가 아닙니다. 직접 편집하거나 외부에서 작성한 가사를 붙여 넣으세요.
두 모델을 동시에 실행하면 GPU 메모리가 부족할 수 있습니다. 필요하면 가사를 먼저 만들고 Ollama 모델을 종료한 다음 음악을 생성하세요.

환경 설정 (필요한 경우에만)
---------------------------
PowerShell에서 프로그램 폴더로 이동한 뒤:
  $env:ACE_URL = 'http://127.0.0.1:8001'
  $env:OLLAMA_URL = 'http://127.0.0.1:11434'
  $env:OLLAMA_MODEL = 'qwen3:4b'
  .\start.bat
ACE_API_KEY 환경변수는 ACE 서버 인증을 설정한 경우에만 사용합니다.
기본 연결은 로컬 주소입니다. 외부 서버 주소로 변경하면 입력 정보가 해당 서버로 전송됩니다.

파일 저장 위치
--------------
프로그램 폴더의 data\songs.db : 생성 요청, 제목, 가사, 상태
프로그램 폴더의 data\audio\ : 완성된 MP3
보관함은 생성 요청을 접수한 곡만 보관합니다. 사연 자체는 별도로 저장하지 않습니다.
진행 상태는 브라우저에서 보관함을 열었을 때 자동 확인합니다.
가사와 보관함은 개인 정보일 수 있습니다. 공유 PC에서는 주의하세요.

현재 한계
---------
이 버전은 실제 API 요청을 구현한 초기 개발판입니다. ACE-Step과 Ollama 모델 자체는 포함되지 않습니다.
GPU, Windows 실제 구동, 실제 노래 음질/발음, 모델과 API의 실시간 호환성은 미검증입니다.
보컬 유형 및 길이는 요청값이며 정확하게 보장되지 않습니다.
결제, 회원가입, 음원 일부 편집, 가사 자동 발음 검증은 포함하지 않았습니다.
