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
					<h1>Secure Coding</h1>
						<a href="obfuscator.php">&lt; Obfuscate Page &gt;</a>
					</header>

				<!-- Main -->
					<div id="main">

						<!-- Content -->
							<section id="content" class="main">
							<form method="post" action="CodeCheck.php" enctype="multipart/form-data">
									<select id="optionSelect" onchange="showSelectedUI();">
										<option value="js_sc">JS Source Code</option>
										<option value="js_fl">JS File</option>
									</select>
									
										<div id="option1UI" style="display: none;">
											<textarea id="code-editor" name="js_code">
// CodeMirror 편집기에 코드를 입력하세요.
function greet(name) {
	return "Hello, " + name + "!";
}</textarea>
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
                                                <input type="checkbox" id="https" name="https" checked>
                                                <label for="https">Adapt https</label>
                                            </div>
                                            <div class="col-6 col-12-small">
                                                <input type="checkbox" id="xss" name="xss" checked>
                                                <label for="xss">Protect from XSS</label>
                                            </div>
                                            <div class="col-6 col-12-small">
                                                <input type="checkbox" id="ldap" name="ldap" checked>
                                                <label for="ldap">LDAP Pattern Adpat</label>
                                            </div>
                                        </div>
										<br>
                                    <input type="submit" value="Checking" onclick="uploadFile()">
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
							<h2>Information</h2>
							<dl class="alt">
								<dt>Address</dt>
								<dd>8, Baumoe-ro 20-gil, Seocho-gu, Seoul, Republic of Korea</dd>
								<dt>Phone</dt>
								<dd>(+850)02-381-4937</dd>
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