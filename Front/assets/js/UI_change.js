function showSelectedUI() {
    var optionSelect = document.getElementById("optionSelect");
    var selectedOption = optionSelect.value;
        
    var option1UI = document.getElementById("option1UI");
    var option2UI = document.getElementById("option2UI");
        
    // 모든 UI 요소를 숨김
    option1UI.style.display = "none";
    option2UI.style.display = "none";
        
    // 선택한 옵션에 해당하는 UI 요소만 보여줌
    if (selectedOption === "js_sc") {
        option1UI.style.display = "block";
    } else if (selectedOption === "js_fl") {
        option2UI.style.display = "block";
    }
}

//class method add function
function addToTextarea() {
    var inputValue = document.getElementById("inputValue").value;
    var textareaValue = document.getElementById("textareaValue");

    // textarea의 value가 비어있으면 inputValue만 추가하고, 그렇지 않으면 ', '와 inputValue를 추가
    textareaValue.value += (textareaValue.value === "" ? "" : ", ") + inputValue;

    // 입력칸 초기화
    document.getElementById("inputValue").value = "";
}

// 페이지 로딩 시 기본 UI 설정
showSelectedUI();