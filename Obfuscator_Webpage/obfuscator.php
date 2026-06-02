<?php
    session_start();
    //error_reporting(E_ALL);
    //ini_set("display_errors", 1);

?>

<!DOCTYPE HTML>
<html>
	<head>
		<title>Generic - Stellar by HTML5 UP</title>
		<meta charset="utf-8" />
		<meta name="viewport" content="width=device-width, initial-scale=1, user-scalable=no" />
		<link rel="stylesheet" href="assets/css/main.css" />
		<noscript><link rel="stylesheet" href="assets/css/noscript.css" /></noscript>
		<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.63.0/codemirror.min.css">
    <script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.63.0/codemirror.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.63.0/mode/javascript/javascript.min.js"></script>
	</head>
	<body class="is-preload">

		<!-- Wrapper -->
			<div id="wrapper">

				<!-- Header -->
				<header id="header">
						<h1>Obfuscate Code</h1>
						<a href="SecureCoding.php">&lt;SecureCoding Page&gt;</a>
					</header>

				<!-- Main -->
					<div id="main">

						<!-- Content -->
							<section id="content" class="main">
							<form method="post" action="result.php" enctype="multipart/form-data">
									<select id="optionSelect" onchange="showSelectedUI();">
										<option value="js_sc">JS Source Code</option>
										<option value="js_fl">JS File</option>
									</select>
									
										<div id="option1UI" style="display: none;">
											<textarea id="code-editor" name="js_code">
// CodeMirror 편집기에 코드를 입력하세요.
function greet(name) {
	return "Hello, " + name + "!";
}
console.log(greet("Jhon"));</textarea>
										</div>
									<center>
									<div class="drag-drop-box" ondrop="dropHandler(event)" ondragover="dragOverHandler(event)" onclick="selectFileInput.click()" id="option2UI" style="display: none;" name="upfile">
										<input type="file" id="selectFileInput" style="display: none;" onchange="fileSelectedHandler(event)" name="upfile">
										<a class="button icon solid fa-upload">드래그 앤 드롭 또는 클릭하여 파일 선택 <label id="fileNameDisplay"></label></a>
									</div>
									</center>
									<p>
									<div class="row gtr-uniform">
										<div class="col-6 col-12-small">
											<input type="checkbox" id="deadcode" name="deadcode" checked>
											<label for="deadcode">Dead Cdoe</label>
										</div>
										<div class="col-6 col-12-small">
											<input type="checkbox" id="instance" name="instance" checked>
											<label for="instance">Instance Renaming</label>
										</div>
										<div class="col-6 col-12-small">
											<input type="checkbox" id="class" name="class" checked>
											<label for="class">Class Renaming</label>
										</div>
										<div class="col-6 col-12-small">
											<input type="checkbox" id="object" name="object" checked>
											<label for="object">Object Access Obfuscation</label>
										</div>
										<div class="col-6 col-12-small">
											<input type="checkbox" id="string" name="string" checked>
											<label for="string">String Encoding</label>
										</div>
										<div class="col-6 col-12-small">
											<input type="checkbox" id="control" name="control" checked>
											<label for="control">Contorl Flow Falttening</label>
										</div>
										<div class="col-6 col-12-small">
											<input type="checkbox" id="simplify" name="simplify" checked>
											<label for="simplify">Simplify</label>
										</div>
										<div class="col-6 col-12-small">
											<input type="checkbox" id="secure" name="secure" checked>
											<label for="secure">Secure Coding</label>
										</div>
									</div>
									<p>
									<div>Class Method Add
										<textarea id="textareaValue" name="class_method" cols="30" rows="5" placeholder="Method Area"></textarea>
										<input type="text" id="inputValue" placeholder="Add your Method (ex.console.log)"><br>
										<input type="button" onclick="addToTextarea()" value="Add">
										<input type="submit" value="obfuscate" onclick="uploadFile()">
									</div>
								</form>
							</section>

					</div>

				<!-- Footer -->
					<footer id="footer">
						<section>
							<h2>Aliquam sed mauris</h2>
							<p>Sed lorem ipsum dolor sit amet et nullam consequat feugiat consequat magna adipiscing tempus etiam dolore veroeros. eget dapibus mauris. Cras aliquet, nisl ut viverra sollicitudin, ligula erat egestas velit, vitae tincidunt odio.</p>
							<ul class="actions">
								<li><a href="#" class="button">Learn More</a></li>
							</ul>
						</section>
						<section>
							<h2>Etiam feugiat</h2>
							<dl class="alt">
								<dt>Address</dt>
								<dd>1234 Somewhere Road &bull; Nashville, TN 00000 &bull; USA</dd>
								<dt>Phone</dt>
								<dd>(000) 000-0000 x 0000</dd>
								<dt>Email</dt>
								<dd><a href="#">information@untitled.tld</a></dd>
							</dl>
							<ul class="icons">
								<li><a href="#" class="icon brands fa-twitter alt"><span class="label">Twitter</span></a></li>
								<li><a href="#" class="icon brands fa-facebook-f alt"><span class="label">Facebook</span></a></li>
								<li><a href="#" class="icon brands fa-instagram alt"><span class="label">Instagram</span></a></li>
								<li><a href="#" class="icon brands fa-github alt"><span class="label">GitHub</span></a></li>
								<li><a href="#" class="icon brands fa-dribbble alt"><span class="label">Dribbble</span></a></li>
							</ul>
						</section>
						<p class="copyright">&copy; Untitled. Design: <a href="https://html5up.net">HTML5 UP</a>.</p>
					</footer>

			</div>

		<!-- Scripts -->
			<script src="assets/js/jquery.min.js"></script>
			<script src="assets/js/jquery.scrollex.min.js"></script>
			<script src="assets/js/jquery.scrolly.min.js"></script>
			<script src="assets/js/browser.min.js"></script>
			<script src="assets/js/breakpoints.min.js"></script>
			<script src="assets/js/util.js"></script>
			<script src="assets/js/main.js"></script>
			<script src="assets/js/file_upload.js"></script>
			<script src="assets/js/UI_change.js"></script>
			<script src="assets/js/code_mirror.js"></script>

	</body>
</html>