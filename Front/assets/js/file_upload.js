const dragDropBox = document.querySelector(".drag-drop-box");
let selectedFile;
const selectFileInput = document.getElementById("selectFileInput");
		
			function dragOverHandler(event) {
				event.preventDefault();
				dragDropBox.classList.add("dragover");
			}
		
			function dropHandler(event) {
				event.preventDefault();
				dragDropBox.classList.remove("dragover");
				selectedFile = event.dataTransfer.files[0];
				displayFileName(selectedFile.name);
			  }
		
			  function fileSelectedHandler(event) {
				selectedFile = event.target.files[0];
				displayFileName(selectedFile.name);
			  }

			  function displayFileName(filename) {
				const fileNameDisplay = document.getElementById("fileNameDisplay");
				fileNameDisplay.innerText = filename;
			  }
			

			function uploadFile() {
				if (selectedFile) {
					const fileInputElement = document.createElement("input");
					fileInputElement.type = "file";
					fileInputElement.name = "upfile";
					fileInputElement.style.display = "none";
					fileInputElement.files = [selectedFile];
				
					const formElement = document.querySelector("form");
					formElement.appendChild(fileInputElement);
				  }
				};	
