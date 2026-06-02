<?php
    session_start();
	header('Access-Control-Allow-Origin: *');
	header('Access-Control-Max-Age: 86400');
	header('Access-Control-Allow-Headers: x-requested-with');
	header('Access-Control-Allow-Methods: GET, POST, PUT, DELETE, OPTIONS');
	//error_reporting(E_ALL);
    //ini_set("display_errors", 1);

	$js_code = $_POST["js_code"];
	$https = $_POST["https"];
	$xss = $_POST["xss"];
	$ldap = $_POST["ldap"];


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
					$py_path ="main_secureCode.py";
					$js_code = 0;				                
				}
			}      
        }
		else{
			$full_path = 0;
			$py_path ="main_secureCode.py";
		}
		//$pysend_data = json_encode(array($full_path,$instance,$class,$object,$string,$control,$simplify,$js_code,$secure,$class_method));
		$pysend_data = json_encode(array(
			"file_path" => $full_path,
			"js_code" => $js_code,
			"https" => $https,
			"xss" => $xss,
			"ldap" => $ldap	
		),JSON_UNESCAPED_SLASHES | JSON_HEX_QUOT | JSON_HEX_TAG|JSON_UNESCAPED_UNICODE);
		$output = shell_exec("cd /opt/lampp/htdocs/python/ && sudo python3 $py_path '$pysend_data'");//obfuscation.py에서 파일 데이터 가져오기 및 처리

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
						<h1>Generic</h1>
						<p>Ipsum dolor sit amet nullam</p>
					</header>

				<!-- Main -->
					<div id="main">

						<!-- Content -->
						<section id="content" class="main">

									<p>
										<div>
											Result : <input type="button" onclick="location.href='SecureCoding.php';" value="Return SecureCoding" class="button primary"><br>
											<pre><code><?php echo $output; ?></code></pre>
										</div>	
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