//const textToCopy = document.getElementById('textToCopy');
const downButton = document.getElementById('down_button');
const textToCopy = document.getElementById("textToCopy");
downButton.href = "download.php?dat="+textToCopy.textContent; // 텍스트를 가져와서 .php 확장자 추가



        const copyButton = document.getElementById("copyButton");

        copyButton.addEventListener("click", () => {
            // 텍스트 선택
            const range = document.createRange();
            range.selectNode(textToCopy);
            window.getSelection().removeAllRanges();
            window.getSelection().addRange(range);

            // 복사
            try {
                document.execCommand("copy");
                console.log("텍스트가 복사되었습니다.");
            } catch (err) {
                console.error("텍스트 복사에 실패하였습니다.", err);
            }

            // 선택 해제
            window.getSelection().removeAllRanges();
        });


