<?php
    session_start();
	header('Access-Control-Allow-Origin: *');
	header('Access-Control-Max-Age: 86400');
	header('Access-Control-Allow-Headers: x-requested-with');
	header('Access-Control-Allow-Methods: GET, POST, PUT, DELETE, OPTIONS');
	//error_reporting(E_ALL);
    //ini_set("display_errors", 1);

	$deadcode = $_POST["deadcode"];
	$instance = $_POST["instance"];
	$string = $_POST["string"];
	$control  = $_POST["control"];
	$simplify  = $_POST["simplify"];
	$js_code = $_POST["js_code"];
	$class_method = $_POST["class_method"];



	if(isset($_SESSION['mem_id'])==False){
		echo"<script>alert('go to login');
		location.href='login.php'
		</script>
		";
	}
    else{
        if(isset($_FILES['upfile']) && $_FILES['upfile']['name'] != "") {
            $file = $_FILES['upfile'];
            $upload_directory = 'pds/';
            $ext_str = "js,txt";
            $allowed_extensions = explode(',', $ext_str);
            
            $max_file_size = 5242880;
            $ext = substr($file['name'], strrpos($file['name'], '.') + 1);
            
            // 확장자 체크
            if(!in_array($ext, $allowed_extensions)) {
                echo "업로드할 수 없는 확장자 입니다.";
            }
			// 파일 크기 체크
			else if($file['size'] >= $max_file_size) {
                echo "5MB 까지만 업로드 가능합니다.";
            }
			else{
				$path = md5(microtime()) . '.' . $ext;
				if(move_uploaded_file($file['tmp_name'], $upload_directory.$path.".txt")) {
					//$file_id = md5(uniqid(rand(), true));
					$name_orig = $file['name'];
					$name_save = $path;
					$full_path = $upload_directory.$path.".txt";
					$py_path ="main.py";
					$js_code = 0;				                
				}
			}      
        }
		else{
			$full_path = 0;
			$py_path ="main.py";
		}
		//$pysend_data = json_encode(array($full_path,$instance,$class,$object,$string,$control,$simplify,$js_code,$secure,$class_method));
		$pysend_data = json_encode(array(
			"deadcode" => $deadcode,
			"file_path" => $full_path,
			"instance" => $instance,
			"string" => $string,
			"control" => $control,
			"simplify" => $simplify,
			"js_code" => $js_code,		
			"class_method" => $class_method
		),JSON_UNESCAPED_SLASHES);
		#$output = shell_exec("cd /var/www/html/python/ && python3 $py_path '$pysend_data'");//obfuscation.py에서 파일 데이터 가져오기 및 처리
		try {
			$output = shell_exec("cd /var/www/html/python/ && python3 $py_path '$pysend_data'");
		
			if ($output === null) {
				throw new Exception("shell_exec command failed");
			}
		} catch (Exception $e) {
			$output= "An error occurred: " . $e->getMessage();
		}
    }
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
						<h1>Result</h1>
						<a href="test_page.html">Go to Test_Page</a>
					</header>

				<!-- Main -->
					<div id="main">

						<!-- Content -->
						<section id="content" class="main">

									<p>
										<input type="button" onclick="location.href='obfuscator.php';" value="Return Obfuscator" class="button primary"><br>
										<input type="button" id="copyButton" value="Copy Result"><br>
										<div>
											Result : <a href="download.php" id="down_button">download_js</a>
											
											<pre><code id="textToCopy"><?php echo $output; ?></code></pre>
										</div>	
							</section>

					</div>

				<!-- Footer -->
				<footer id="footer">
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
			<script src="assets/js/copy_text.js"></script>

	</body>
</html>