# 실제 결과가 준비된 뒤 OpenCode에 보낼 요청

먼저 `OPEN_CODE_START.md`의 보고서 작성 순서를 따른다. 아래 `<...>`를 실제
실행 폴더와 시도 이름으로 바꾼 뒤 OpenCode에 입력한다. 입력 전에 `/models`에서
실제로 제공되는 Solar Pro 4 항목을 선택한다.

```text
synthesis-report Skill을 호출해.
runs/<실행명>/opencode/<시도명>/prompt.md를 처음부터 끝까지 읽고 지시를 수행해.
이 파일은 검증된 입력, 전체 Skill과 보고서 규칙, 실제 모델 결과 및 원문 근거를
묶은 보고서 작성 요청이야. 같은 폴더의 handoff_manifest.json에 기록된
requested_model과 현재 선택 모델을 대조할 수 없는 경우, 모델 확인이 필요하다고
알려주고 제출용 보고서 작성은 시작하지 마.
본문은 현재 선택된 Solar Pro 4가 직접 작성하고 다른 모델에 위임하지 마.
보고서는 지정된 report.md에 저장하고, 보고서 원문을 직접 고치지 마.
```

모델의 답변만으로 작성 모델을 입증하지 않는다. 작성 후 OpenCode의 실제 세션
JSON을 보관하고 `opencode_handoff.py record`로 보고서·입력·세션 해시를 연결한다.
세션 모델 식별과 본문 작성 기록 검토는 별도로 필요하다.


최신 Experiment06 후속 증거를 우선한다. 초기 잘린 DS 캡처는 제외하고 전체 구조 그림 3개를 사용한다. 4-sulfamidophenylhydrazine은 유리 염기 시각화이며 실제 문헌 투입 hydrochloride와 구분한다. WSKOW v1.42 물 용해도 4.341 mg/L (25 °C)는 log Kow 3.47 입력, 녹는점 미입력 추정값이다.
