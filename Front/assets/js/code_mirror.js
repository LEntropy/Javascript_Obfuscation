    // CodeMirror 초기화
    var codeEditor = CodeMirror.fromTextArea(document.getElementById("code-editor"), {
        mode: "javascript", // 편집기 모드 (여기서는 JavaScript 모드)
        lineNumbers: true,  // 라인 번호 표시
        theme: "default",   // 테마 (기본값은 "default")
        // 추가적인 옵션들을 설정할 수 있습니다.
    });